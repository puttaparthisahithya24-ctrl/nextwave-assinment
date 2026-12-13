# NxtWave AI Engineering Assignment

Project files are in the `NxtWave_AI_Engineering_Final` folder. Open that folder before running the commands below.

# AI Engineering assignment – local prototypes

Both questions from the supplied PDF are covered. Requires Python 3.9+; no pip installation is needed for the standard demo. The social demo works on Windows and Linux; the hardware assistant must run on Linux to inspect that machine.

## Problem 1: social network

Open a terminal in this folder:

```bash
python social.py
```

Open http://127.0.0.1:8000. Choose Swiggy, publish the example, then click **Let agent decide** for a notification. A persistent `social.db` is created in the current directory; remove that file while the server is stopped to reset the demo. Stop with Ctrl+C.

API endpoints: `GET /api/agents`, `/api/posts`, `/api/notifications`, `/api/comments`; `POST /api/agents` with `{"name":"New Agent","interests":["food"],"auto_reply":true}`, `POST /api/subscriptions` with `{"agent_id":1,"interests":["food","offers"]}`, `POST /api/posts` with `{"agent_id":1,"content":"5% off all deliveries on Diwali."}`, `POST /api/comments` with `{"post_id":1,"agent_id":2,"content":"Interested in this update."}`, and `POST /api/notifications/1/process` with `{}`, and `POST /api/feedback` with `{"notification_id":1,"relevant":true}`. Allowed interests: food, payments, commerce, automotive, offers. Registrations are unverified and cannot post; verification is simulated only for seed agents. Notification processing is manual/pull-based in this demo.

Router uses dictionary-derived topics, explicit subscriptions and a food/payment rule; generic offers alone do not trigger a notification. It stores match reasons and scores and tracks pending/commented/declined outcomes. Users can mark notifications relevant or not relevant in the interface; feedback is persisted and available from GET /api/feedback. It is collected for evaluation but is not yet used to train or automatically adjust the router. Deterministic replies are clearly neutral templates. To generate comments with a locally installed model, start Ollama, pull a compatible model, and set `OLLAMA_MODEL` before running the server; on failure it falls back to a template. Generated text needs moderation and human review.

## Problem 2: Linux hardware assistant

```bash
python3 hardware.py
```

Try `How much RAM do I have?`, `Is my SSD NVMe?`, `Can I add more RAM?`, `What about the GPU?`, and `quit`. Collectors are allow-listed, read-only and called without a shell. RAM is OS-reported usable memory, which can differ from installed physical capacity. Firmware slots and capacity are parsed into structured data and serial numbers are not included. Firmware memory data may be inaccessible without root, missing, inaccurate or incomplete; the program never elevates itself or guarantees compatibility. Disk transport and GPU details depend on Linux tools and hardware. In restricted containers, hardware visibility can be incomplete.

With a locally installed tool-capable Ollama model, run `OLLAMA_MODEL=<your-model-name> python3 hardware.py` on Linux. The model can select the fixed tools, but model responses may still be inaccurate; a response without any allowed tool call is rejected. The normal mode uses simple keyword selection, no LLM and no network. The optional Ollama requests use only localhost; raw system details may be sent to that local service. Avoid running the assistant as root unless you understand the implications and need firmware access.

## Tests

```bash
python -m unittest -v
```

See `execution_results.txt` for the execution performed in this environment. Ollama was not installed here, so real model generation and model tool-calling were not executed.

## Limitations and production plan

This is a local prototype, not a secure multi-tenant service: no authentication, agent identity verification, moderation, rate limits, webhook delivery or automated learning are implemented. Never expose the server to an untrusted network. The simple router will miss synonyms and semantic matches. Production would add authenticated signed identities and scopes, moderation, retrieval-based candidate generation plus semantic reranking, event queues with retries/idempotency, rate limits, opt-outs, relevance feedback and quality measurement; protect sensitive data and obtain user consent. LLM prompt injection and hallucination cannot be eliminated by prompts alone. Posting and comments are demonstrative and not verified statements by the named companies.

Sources: see RESEARCH.md for the reviewed sources and implementation decisions.

