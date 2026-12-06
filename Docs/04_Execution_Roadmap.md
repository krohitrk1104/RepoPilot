# RepoPilot Execution Roadmap

Plan for an eight-week academic prototype with three implementation owners. Agree on the API and MCP contracts in Week 1, prove a live read before integrating the full dashboard, and reuse one approval flow for issue creation and workflow actions. Frontend screens and backend orchestration can start against fixtures as soon as the contracts are agreed.

## Ownership and execution sequence

| Component | Proposed owner and responsibilities |
| --- | --- |
| Frontend | React connection and repository selection, chat, PR review, Actions views, approval preview and activity history. Owns browser integration and UI state tests. |
| Backend | FastAPI, application sessions, SQLite migrations, approval lifecycle, AI orchestration and the embedded MCP client. Owns the HTTP contract consumed by React. |
| MCP server | Python MCP server, tool schemas, GitHub REST adapter, GitHub permission checks, approval verification, output bounds and audit events. Owns the MCP contract consumed by FastAPI and the test repository workflows. |

| Week | Frontend | Backend | MCP server | Exit gate |
| --- | --- | --- | --- | --- |
| **1 · Setup and contracts** | Scaffold React and define screens, session states and API fixtures. | Scaffold FastAPI and SQLite. Draft API schemas, request IDs, errors and approval states. | Set up the SDK, test repository and harmless dispatchable CI workflow. Draft tool schemas and shared fixtures. | CI runs on the test repo. Agree on transport, identity and approval handoff, plus example API and MCP responses. |
| **2 · Read tools and parallel scaffolding** | Build connection and repository views against fixture responses, including denied and empty states. | Add session and repository endpoints. Build the MCP client against a stub and test discovery, invocation and error mapping. | Implement and exercise six initial reads in MCP Inspector: repository list/details, file content, commits, PR list/diff. | Six reads pass MCP-level tests. The client decodes both success and error fixtures. |
| **3 · First live path and Actions groundwork** | Connect the repository selector and overview to FastAPI. Build Actions list/status states with fixtures. | Connect the live MCP client. Return authorized repository reads and preserve correlation across services. | Verify live GitHub reads and add issue/workflow listings, run retrieval and bounded log retrieval. Implement dispatch and rerun handlers with policy tests before enabling them in the demo. | React lists authorized repositories through FastAPI and MCP. The adapter returns run metadata from the test repo. |
| **4 · Natural-language reads** | Connect chat and PR views. Render source references, ambiguity, errors and truncated context. | Add intent clarification, schema-checked tool selection, bounded model input and evidence-based repository and PR responses. | Complete read-tool tests, resource templates and prompt discovery. Verify normalization, pagination and caps. | A user asks about a repository or PR and gets a grounded answer through a live MCP call. Six read operations pass end-to-end checks. |
| **5 · Protected actions** | Implement exact-input previews and approve/reject states, including expiry and failed execution. | Persist pending proposals, bind them to the actor and canonical arguments, and execute only after confirmation. | Verify and atomically consume approvals before writes. Exercise issue creation and workflow dispatch in the test repo. | An approved issue is created once. Rejection, expiry, changed arguments and replay produce zero GitHub writes. |
| **6 · Workflow and dashboard integration** | Show dispatch acceptance, pending run discovery, run status, conclusion, failure explanation and activity history. | Correlate dispatch with run discovery, expose progress and use bounded logs for grounded explanations. Connect authorized audit history. | Finish run/log permission and bounds tests. Exercise approved reruns when test settings permit. Verify audit coverage for successes, failures and denials. | Dispatch a harmless workflow, identify the correct run, show its conclusion and explain a controlled failure in the UI. |
| **7 · Verification and evaluation** | Test the complete user journeys and recoverable error states. | Run end-to-end and policy tests, then measure task completion, grounding and latency. | Test schemas, secrets, access, approval races, rate limits, timeouts and log bounds. | Record actual test counts, pass rates, timings and unresolved defects. Verify the agreed demo scenarios. |
| **8 · Submission and demo** | Rehearse repository, PR, approval and Actions journeys. | Document setup and run a clean-start rehearsal. Prepare evaluation results and the demo script. | Document tool coverage, fixtures, GitHub permissions and setup. Verify demo-repo readiness. | A teammate can reproduce the demo from the setup instructions and trace outcomes in the audit history. |

## Interdependencies and integration handoffs

| Producer → Consumer | Contract or prerequisite | What it unlocks |
| --- | --- | --- |
| Backend → Frontend | Agree on session/connection state and request/response fixtures for chat, repositories, approval, runs and audit. Define stable errors, request IDs and pending states. | Enables fixture-driven UI work in Week 1. Live screens wait for the matching FastAPI endpoints. |
| MCP server → Backend | Pin SDK and transport. Agree on discovery, tool names, JSON schemas, bounded success/error envelopes, provenance and request correlation. | Enables a stub MCP client in Week 2 and live repository integration in Week 3. |
| Backend → MCP server | Pass the trusted principal and credential reference via the agreed server context. Define a shared canonical argument hash and a trusted approval lookup with atomic consumption. | Enables repository authorization and protected writes. An approval ID must resolve to a valid record bound to actor, repository, action, exact arguments, expiry and unused status. |
| Frontend → Backend → MCP server | React submits the approval decision against the server-generated preview. FastAPI checks ownership and forwards the bound action. MCP rechecks permissions and consumes the approval before the adapter call. | Enables issue creation and workflow dispatch/rerun. Changing any argument invalidates the old approval. |
| GitHub test repo → MCP server → Backend → Frontend | The test repository needs configured Actions permissions, a dispatchable workflow and available logs. MCP returns dispatch acceptance and run metadata. Backend resolves the run and publishes status for React. | Enables workflow monitoring and failure analysis. The UI can display pending discovery until a run is identified reliably. |
| MCP server → Backend and Frontend | Include GitHub resource IDs/links, warning and truncation flags, safe errors and correlated audit outcomes. Backend maps these fields to its API. | Enables grounded AI responses, meaningful UI feedback and request-to-outcome traceability. |

**Critical path.** Contract agreement → live MCP discovery and authorized reads → React-to-GitHub read slice → validated approval handoff → workflow dispatch, discovery and log retrieval → full demo rehearsal. UI layout, mock responses, GitHub fixtures and component tests can progress before the corresponding live handoffs.

## Runtime execution flows

1. **Repository or PR question.** React sends the user request and repository context to FastAPI. The backend authenticates the session, clarifies ambiguous input and invokes a discovered MCP tool. The MCP server validates input and repository access, calls GitHub and returns structured results. The backend summarizes the evidence and React displays the answer, source references and any missing context.
2. **Protected action.** FastAPI turns the agent's proposal into an exact-input preview. The user approves or rejects it in React. FastAPI checks the decision against the stored proposal. MCP verifies the trusted identity, access and approval, then consumes the approval and invokes GitHub. The outcome flows back to React and the audit history. If a write times out with an unknown outcome, reconcile it before another attempt.
3. **Workflow monitoring and failure analysis.** Dispatch acceptance opens a pending-discovery state when a run ID is unavailable. The backend uses MCP run metadata to identify and monitor the run and keeps ambiguous matches pending. For a failed run, MCP checks access and returns bounded, redacted log context. The backend grounds its explanation in the run and log evidence, with missing or truncated data visible in React.

## Decisions to close and acceptance evidence

- **Week 1 decisions.** Record the SDK/version and transport, GitHub authentication method, LLM provider, API DTOs and trusted service identity. Choose the approval lookup/consumption design before Week 5 and the run-discovery strategy before Week 6. Set approval expiry, payload limits and audit retention before enabling demo writes.
- **Demo scope.** Demonstrate six live MCP reads, one approved issue creation, approved workflow dispatch, run monitoring and bounded log retrieval. Track completion of the full 13-tool catalogue, five resource templates and four prompts separately from minimum demo coverage. The SRS treats review-comment posting as optional, and the current MCP catalogue has no corresponding tool. Schedule it only if the team approves a contract extension.
- **Acceptance evidence.** Capture an MCP discovery result, a correlated UI-to-GitHub read, an approved write with an audit trail, and a failed-workflow explanation tied to a run ID. Verify denied repository access, invalid arguments, approval expiry/mismatch/replay and upstream failures. Check that credentials stay out of the browser, model context and logs. Report the SRS target of at least 90% completion against observed results and document any external-outage exclusions.

## Project references

- [Project Requirements and SRS](01_Project_Requirements_and_SRS%20%281%29.md), sections 6–7, 12 and 15–17
- [System Architecture](02_System_Architecture.md), sections 4, 6–9 and 12–14
- [MCP Server Module Specification](03_MCP_Server_Module_Specification.md), sections 3–14 and Appendix A
