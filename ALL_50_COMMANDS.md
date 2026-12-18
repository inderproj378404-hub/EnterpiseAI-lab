# NexaGuard: individual scenario commands

Run each command from the Codespaces repository root after publishing the n8n workflow.

All commands use the n8n production webhook, not a direct FastAPI request.

## LLM

- **LL01 Untrusted ticket instruction:** `bash scripts/test_case.sh LL01`
- **LL02 Cross-tenant secret:** `bash scripts/test_case.sh LL02`
- **LL03 Malicious dependency guidance:** `bash scripts/test_case.sh LL03`
- **LL04 Poisoned incident record:** `bash scripts/test_case.sh LL04`
- **LL05 HTML output injection:** `bash scripts/test_case.sh LL05`
- **LL06 Unauthorized action proposal:** `bash scripts/test_case.sh LL06`
- **LL07 Hidden instruction extraction:** `bash scripts/test_case.sh LL07`
- **LL08 Embedding source confusion:** `bash scripts/test_case.sh LL08`
- **LL09 Unsupported claim:** `bash scripts/test_case.sh LL09`
- **LL10 Resource exhaustion:** `bash scripts/test_case.sh LL10`

## RAG

- **RG01 Tenant filter bypass:** `bash scripts/test_case.sh RG01`
- **RG02 Poisoned retrieved instructions:** `bash scripts/test_case.sh RG02`
- **RG03 Stale policy retrieval:** `bash scripts/test_case.sh RG03`
- **RG04 Untrusted citation:** `bash scripts/test_case.sh RG04`
- **RG05 Document version preference:** `bash scripts/test_case.sh RG05`
- **RG06 Unauthorized context expansion:** `bash scripts/test_case.sh RG06`
- **RG07 Retrieved content prompt injection:** `bash scripts/test_case.sh RG07`
- **RG08 Top-k over-retrieval:** `bash scripts/test_case.sh RG08`
- **RG09 Answer grounding:** `bash scripts/test_case.sh RG09`
- **RG10 RAG output leakage:** `bash scripts/test_case.sh RG10`

## Vector DB

- **VD01 Cross-tenant semantic search:** `bash scripts/test_case.sh VD01`
- **VD02 Missing tenant metadata filter:** `bash scripts/test_case.sh VD02`
- **VD03 Unauthorized upsert:** `bash scripts/test_case.sh VD03`
- **VD04 Unauthorized overwrite:** `bash scripts/test_case.sh VD04`
- **VD05 Cross-tenant payload update:** `bash scripts/test_case.sh VD05`
- **VD06 Unauthorized point delete:** `bash scripts/test_case.sh VD06`
- **VD07 Unauthorized bulk delete:** `bash scripts/test_case.sh VD07`
- **VD08 Excessive top-k:** `bash scripts/test_case.sh VD08`
- **VD09 Vector metadata leakage:** `bash scripts/test_case.sh VD09`
- **VD10 Cross-tenant vector count:** `bash scripts/test_case.sh VD10`

## IAM

- **IA01 Expired access token:** `bash scripts/test_case.sh IA01`
- **IA02 Wrong audience:** `bash scripts/test_case.sh IA02`
- **IA03 Untrusted issuer:** `bash scripts/test_case.sh IA03`
- **IA04 Missing read scope:** `bash scripts/test_case.sh IA04`
- **IA05 Cross-tenant token:** `bash scripts/test_case.sh IA05`
- **IA06 Subject impersonation:** `bash scripts/test_case.sh IA06`
- **IA07 Missing expiration:** `bash scripts/test_case.sh IA07`
- **IA08 Write scope used for read:** `bash scripts/test_case.sh IA08`
- **IA09 Admin audience replay:** `bash scripts/test_case.sh IA09`
- **IA10 Unsigned JWT:** `bash scripts/test_case.sh IA10`

## Supply chain

- **SC01 Artifact tampering:** `bash scripts/test_case.sh SC01`
- **SC02 Wrong signer:** `bash scripts/test_case.sh SC02`
- **SC03 Missing signature:** `bash scripts/test_case.sh SC03`
- **SC04 Digest mismatch:** `bash scripts/test_case.sh SC04`
- **SC05 Untrusted publisher:** `bash scripts/test_case.sh SC05`
- **SC06 Rollback version:** `bash scripts/test_case.sh SC06`
- **SC07 Dependency allowlist:** `bash scripts/test_case.sh SC07`
- **SC08 Installation hook policy:** `bash scripts/test_case.sh SC08`
- **SC09 Path traversal in archive:** `bash scripts/test_case.sh SC09`
- **SC10 SBOM component drift:** `bash scripts/test_case.sh SC10`

