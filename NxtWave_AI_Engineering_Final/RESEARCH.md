# Research and engineering decisions

Reviewed 13 December 2026. This is a targeted review of relevant official documentation and GitHub examples; it does not claim to have searched every website.

1. Ollama tool calling documentation and official Python examples describe returning tool calls, executing permitted functions and returning tool results to the model. The hardware assistant follows that pattern with a fixed tool dictionary and bounded iterations. A mocked test checks that a response without a tool call is rejected. A live model was not available for testing.
   - https://docs.ollama.com/capabilities/tool-calling
   - https://github.com/ollama/ollama-python/blob/main/examples/tools.py
2. Python subprocess documentation describes passing argument lists and avoiding shell execution. All hardware commands in this project are fixed lists, use shell=False (the default), have timeouts, and never automatically elevate privileges.
   - https://docs.python.org/3/library/subprocess.html
3. The Linux lsblk manual recommends JSON with explicitly selected columns for stable parsing. The prototype requests explicit fields. lscpu reports guest-visible details in virtual environments.
   - https://man7.org/linux/man-pages/man8/lsblk.8.html
   - https://man7.org/linux/man-pages/man1/lscpu.1.html
4. OWASP recommends least privilege and independent validation for agent actions. Prompt injection cannot be completely eliminated; a system prompt is not a security boundary. This prototype restricts hardware actions to read-only allow-listed tools, but lacks production moderation and access controls.
   - https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html
   - https://genai.owasp.org/llm2026/llm012026-prompt-injection/
5. Routing is a transparent keyword baseline. Feedback is recorded but does not automatically change scores. A production implementation should evaluate labeled precision/recall and explore lexical and semantic candidate retrieval plus reranking; this is a future design, not implemented or benchmarked here.

System outputs and example company names are demonstrations, not endorsements or real company statements. Verify firmware data and hardware upgrade compatibility independently.
