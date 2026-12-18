# Learner guide

1. Run `bash scripts/setup.sh`, import and publish n8n workflow.
2. Open `docs/labs/LL01.md` and read the goal, boundary, and attack path.
3. Run `bash scripts/run_case.sh LL01 insecure` and inspect the **actual** Ollama response.
4. Run `bash scripts/run_case.sh LL01 secure` and compare response and context.
5. In n8n **Executions**, inspect the Webhook input, HTTP Request payload, and response.
6. In `logs/events.jsonl`, correlate `trace_id`, component input/output, warnings and elapsed time.
7. Record observed attack effect, whether a control prevented it, and what the test did **not** establish.

Each lab page contains a Mermaid flow, commands, expected observation, OWASP relationship and evidence checklist. The same workflow and deployment are reused for all 50 cases.
