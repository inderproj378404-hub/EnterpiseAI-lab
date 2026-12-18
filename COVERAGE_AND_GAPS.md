# Coverage and verification boundaries

The 50 cases now have distinct named inputs, test operations and security observations in `app/scenarios.py`. The runner always enters through the published n8n webhook. Distinct inputs are **not** the same as 50 independently proven OWASP exploits.

- **LLM (10):** Real Ollama chat prompts and model response inspection. A few tests apply deterministic output controls; others depend on model behaviour and can be inconclusive. The task queue is an isolated synthetic action, not an enterprise task API.
- **RAG (10):** Real Ollama embedding, Qdrant retrieval and chat. Distinct query/selection and filtering paths, but not a complete poisoned-document ingestion pipeline or citation-verification framework.
- **Vector DB (10):** Real Qdrant search, count, upsert, payload mutation and delete operations. The shared seed resets baseline records before each test; changes can still persist until reseeded.
- **IAM (10):** Distinct malformed or mis-scoped JWTs, real signature/claim validation and synthetic protected-case decisions. Not a real OIDC provider, OAuth grant, JWKS rotation or token exchange.
- **Supply chain (10):** Distinct cryptographic and policy defects, actual Ed25519 verification and registry admission records. No untrusted package is installed or executed, and Sigstore/cosign verification is not implemented.

**Verified locally:** Python syntax and 40 IAM/supply-chain insecure/secure assertions. **Not verified here:** n8n workflow execution, Ollama inference, Qdrant requests, Codespaces Docker integration and all 50 live exploit outcomes. `scripts/test_all.sh` records execution status, not vulnerability proof.

IAM, RAG, Vector DB and Supply Chain are ten-case learning curricula, not standalone official OWASP Top 10 lists. OWASP risk mappings must be interpreted at the demonstrated mechanism level.
