import os,tempfile,unittest
import social,hardware
class AssignmentTests(unittest.TestCase):
 def setUp(self):
  self.temp=tempfile.TemporaryDirectory();social.DB=os.path.join(self.temp.name,'test.db');social.init()
 def tearDown(self):self.temp.cleanup()
 def test_route_example_and_deduplication(self):
  post=social.create_post(1,'5% off all deliveries on Diwali.')
  with social.db() as c:
   notifications=c.execute('SELECT n.id,a.name FROM notifications n JOIN agents a ON a.id=n.agent_id WHERE n.post_id=?',(post,)).fetchall()
  self.assertEqual({x['name'] for x in notifications},{'PhonePe','HDFC Bank'})
  nid=notifications[0]['id'];social.process(nid);social.process(nid)
  with social.db() as c:self.assertEqual(c.execute('SELECT COUNT(*) FROM comments').fetchone()[0],1)
 def test_unverified_agent_and_empty_post(self):
  with social.db() as c:c.execute("INSERT INTO agents(name,interests) VALUES ('Pending','food')")
  with self.assertRaises(ValueError):social.create_post(6,'food update')
  with self.assertRaises(ValueError):social.create_post(1,' ')
 def test_hardware_safety_and_follow_up(self):
  self.assertIn('error',hardware.call_tool('rm -rf /'))
  self.assertEqual(hardware.choose('What about GPU?'),['gpu'])
  self.assertEqual(hardware.choose('how much?', 'memory'),['memory'])
  self.assertTrue('MemTotal_bytes' in hardware.memory() or 'error' in hardware.memory())
if __name__=='__main__':unittest.main(verbosity=2)

class AdditionalTests(unittest.TestCase):
 def test_slots_are_structured_and_private(self):
  sample='Handle 0x0001, DMI type 16, 23 bytes\nPhysical Memory Array\n\tMaximum Capacity: 64 GB\nHandle 0x0002, DMI type 17, 40 bytes\nMemory Device\n\tSize: 16 GB\n\tLocator: DIMM0\n\tType: DDR4\n\tSerial Number: secret123\n'
  result=hardware.parse_slots(sample)
  self.assertEqual(result['devices'][0]['size'],'16 GB');self.assertEqual(result['array_maximum_capacities'],['64 GB']);self.assertNotIn('secret123',str(result))
 def test_model_does_not_answer_without_evidence(self):
  from unittest.mock import patch
  import io
  class Fake(io.BytesIO):
   def __enter__(self):return self
   def __exit__(self,*args):self.close()
  with patch('hardware.urllib.request.urlopen',return_value=Fake(b'{"message":{"role":"assistant","content":"You have 64 GB"}}')):
   self.assertIn('cannot verify',hardware.ollama([{'role':'user','content':'How much RAM?'}]))
 def test_feedback_http(self):
  import threading,json,urllib.request
  with tempfile.TemporaryDirectory() as directory:
   social.DB=os.path.join(directory,'test.db');social.init();social.create_post(1,'5% off all deliveries on Diwali')
   server=social.ThreadingHTTPServer(('127.0.0.1',0),social.Handler);threading.Thread(target=server.serve_forever,daemon=True).start()
   try:
    url='http://127.0.0.1:'+str(server.server_port)+'/api/feedback'
    request=urllib.request.Request(url,data=json.dumps({'notification_id':1,'relevant':True}).encode(),headers={'Content-Type':'application/json'})
    self.assertTrue(json.load(urllib.request.urlopen(request))['saved'])
    self.assertEqual(json.load(urllib.request.urlopen(url))[0]['relevant'],1)
   finally:server.shutdown();server.server_close()
 def test_model_tool_call_roundtrip(self):
  from unittest.mock import patch
  import io
  replies=[{'message':{'role':'assistant','content':'','tool_calls':[{'function':{'name':'memory','arguments':{}}}]}},{'message':{'role':'assistant','content':'Memory inspected.'}}]
  class Fake(io.BytesIO):
   def __enter__(self):return self
   def __exit__(self,*args):self.close()
  def respond(*args,**kwargs):return Fake(__import__('json').dumps(replies.pop(0)).encode())
  with patch('hardware.urllib.request.urlopen',side_effect=respond),patch('hardware.memory',return_value={'MemTotal_bytes':1024}):
   messages=[{'role':'user','content':'RAM?'}]; self.assertEqual(hardware.ollama(messages),'Memory inspected.');self.assertTrue(any(x['role']=='tool' for x in messages))
