# 02 --- System Architecture: RepoPilot

**Project:** AI-Powered GitHub Repository Management and Intelligent
Workflow Automation Using Model Context Protocol\
**Version:** 1.0 \| **Date:** 02 November 2026 \| **Status:** Proposed

## 1. Purpose and scope

This document defines RepoPilot's component architecture, runtime
sequences, data flows, security boundaries, persistence model, and
deployment view. RepoPilot lets an authenticated user manage and
understand GitHub repositories using natural language. A custom MCP
server is the controlled capability boundary; GitHub Actions supplies
workflow automation.

**MVP scope:** GitHub connection; repository, file, commit, PR, issue,
and workflow discovery; repository summaries; context-aware PR review;
workflow dispatch/status/log retrieval; issue creation; approval gates;
audit history; React dashboard/chat.

**Out of scope:** autonomous PR merging, production deployment,
unreviewed code changes, arbitrary shell execution, and guaranteed
correctness of AI output.

## 2. Architectural principles

1.  MCP is foundational: the agent discovers and invokes GitHub
    capabilities through an MCP client and custom MCP server.
2.  Separation of concerns: UI, application API, agent, MCP
    client/server, GitHub adapter, policy/audit, and persistence are
    distinct.
3.  Least privilege: credentials remain server-side and have only
    required permissions.
4.  Human control: mutating operations require explicit approval bound
    to exact action arguments.
5.  Traceability: request IDs correlate user requests, MCP calls,
    approvals, GitHub resources, and outcomes.
6.  Safe handling: repository content and workflow logs are untrusted;
    outputs are bounded.
7.  Resilience: handle rate limits, timeouts, partial responses, and
    asynchronous workflow runs.

## 3. High-level component architecture

``` mermaid
flowchart TB
 U[User] --> UI[React UI]
 UI --> API[FastAPI Application]
 API --> AUTH[Authentication and Session]
 API --> AGENT[AI Agent and Orchestrator]
 AGENT <--> LLM[LLM Provider]
 AGENT <--> CLIENT[MCP Client]
 CLIENT <-->|MCP protocol| SERVER[Custom GitHub MCP Server]
 SERVER --> POLICY[Policy and Approval]
 SERVER --> AUDIT[Audit Service]
 SERVER --> ADAPTER[GitHub API Adapter]
 ADAPTER <-->|HTTPS REST| GH[GitHub]
 GH --> ACTIONS[GitHub Actions]
 API --> DB[(SQLite)]
 AUDIT --> DB
```

### Component responsibilities

  --------------------------------------------------------------------------
  Component               Responsibilities           Must not do
  ----------------------- -------------------------- -----------------------
  React UI                Chat, repository           Store GitHub tokens or
                          selection, dashboards,     authorize writes
                          approval preview, results  

  FastAPI                 Auth/session, API          Bypass MCP for agent
                          validation, request IDs,   GitHub actions
                          orchestration entrypoint,  
                          persistence                

  AI agent                Interpret intent, plan,    Grant permissions or
                          select discovered tools,   treat repo text as
                          summarize evidence         trusted instructions

  MCP client              Connect, discover          Call GitHub REST
                          tools/resources/prompts,   directly
                          invoke tools, handle       
                          protocol errors            

  GitHub MCP server       Register capabilities,     Blindly forward model
                          validate inputs, enforce   arguments
                          policy, normalize results, 
                          audit                      

  GitHub API adapter      REST calls, pagination,    Expose credentials or
                          retries, rate-limit        unbounded data
                          handling, normalization    

  Policy/approval         Identity/repository        Trust an LLM decision
                          authorization, action      as authorization
                          classification, approval   
                          binding                    

  Audit service           Record outcomes, denials,  Log secrets
                          approvals, correlation IDs 

  SQLite                  Sessions, request          Store raw tokens in
                          metadata, approvals,       plaintext
                          audit, optional            
                          short-lived cache          

  GitHub                  Source of truth for        ---
                          repository and Actions     
                          state                      
  --------------------------------------------------------------------------

## 4. Detailed component design

### 4.1 Frontend

Suggested screens: sign-in/GitHub connection; repository
selector/overview; assistant chat; PR review; Actions runs; approval
dialog; audit history.

Frontend requirements: - Show proposed actions separately from completed
actions. - Approval preview must show repository, operation, and exact
inputs. - Sanitize rendered Markdown/HTML and treat repository-derived
strings as untrusted. - Clearly label AI review as advisory. - Never
persist GitHub tokens in browser storage.

### 4.2 FastAPI application layer

Suggested endpoints:

  -----------------------------------------------------------------------------------------
  Method                  Endpoint                                  Purpose
  ----------------------- ----------------------------------------- -----------------------
  POST                    `/api/v1/chat`                            Submit natural-language
                                                                    request

  GET                     `/api/v1/repositories`                    List connected
                                                                    repositories

  GET                     `/api/v1/repositories/{owner}/{repo}`     Repository overview

  POST                    `/api/v1/approvals/{id}/approve`          Approve a pending
                                                                    action

  POST                    `/api/v1/approvals/{id}/reject`           Reject a pending action

  GET                     `/api/v1/workflows/{owner}/{repo}/runs`   Retrieve workflow runs

  GET                     `/api/v1/audit`                           Authorized audit
                                                                    history

  GET                     `/health`                                 Health check
  -----------------------------------------------------------------------------------------

Validate identity and request size, generate correlation IDs, and return
task identifiers for long-running work. Endpoint names are illustrative.

### 4.3 Agent and orchestration

1.  Interpret user intent and identify required repository/action.
2.  Discover available MCP tools; do not assume a tool exists.
3.  Ask for clarification if a required repository, PR number, workflow,
    ref, or input is ambiguous.
4.  Plan a tool call using the discovered schema.
5.  Backend independently checks identity, access, operation class, and
    approval.
6.  Pass tool result to the model as untrusted evidence.
7.  Summarize facts separately from inferences and disclose
    missing/truncated context.

The model may propose an action but cannot authorize it. If arguments
change after approval, the old approval is invalid.

### 4.4 MCP client and server

The MCP client performs discovery and invocation over a supported MCP
transport. The server registers tools, resources, and prompts; validates
schemas; checks repository permissions; verifies approvals; calls the
adapter; bounds outputs; and records audit events. The exact SDK version
and transport must be pinned and documented by the team.

### 4.5 GitHub API adapter

Use one configured HTTP client with explicit timeouts, API headers,
pagination limits, rate-limit handling, normalized errors, bounded
retries for safe requests, and redaction of sensitive headers. Do not
blindly retry uncertain write operations.

## 5. MCP capability categories

**Tools** execute operations: list repositories, retrieve
metadata/files/commits/PRs/issues, create an issue, list workflows,
dispatch/rerun workflows, retrieve runs/logs.

**Resources** expose read-only addressable context, for example: -
`repopilot://repositories/{owner}/{repo}/overview` -
`repopilot://repositories/{owner}/{repo}/tree` -
`repopilot://repositories/{owner}/{repo}/pull-requests/{number}/summary` -
`repopilot://repositories/{owner}/{repo}/workflows`

**Prompts** provide reusable templates: `repository_overview`,
`pull_request_review`, `workflow_failure_analysis`, `issue_triage`.
Prompts do not grant permissions.

## 6. Sequence diagrams

### 6.1 Read-only repository question

``` mermaid
sequenceDiagram
 actor User
 participant UI as React UI
 participant API as FastAPI
 participant Agent as AI Agent
 participant Client as MCP Client
 participant Server as GitHub MCP Server
 participant GH as GitHub API
 User->>UI: Ask for repository summary
 UI->>API: POST /chat
 API->>Agent: Request + identity context
 Agent->>Client: Discover tools
 Client->>Server: tools/list
 Server-->>Client: Tool schemas
 Agent->>Client: Call get_repository_details
 Client->>Server: tools/call
 Server->>GH: GET repository metadata
 GH-->>Server: Metadata
 Server-->>Client: Structured result
 Client-->>Agent: Result
 Agent-->>API: Summary and evidence
 API-->>UI: Response
 UI-->>User: Display summary
```

### 6.2 Protected write: create issue

``` mermaid
sequenceDiagram
 actor User
 participant UI as React
 participant API as FastAPI
 participant Agent
 participant Policy as Approval Service
 participant MCP as MCP Client/Server
 participant GH as GitHub
 User->>UI: Ask to create issue
 UI->>API: Submit request
 API->>Agent: Interpret request
 Agent->>Policy: Classify proposed operation
 Policy-->>Agent: Approval required
 Agent-->>API: Proposed title/body/labels
 API-->>UI: Exact approval preview
 User->>UI: Confirm
 UI->>API: Approve action
 API->>Policy: Validate actor and action hash
 Policy-->>API: Approved
 API->>MCP: create_github_issue
 MCP->>Policy: Verify and consume approval
 Policy-->>MCP: Authorized
 MCP->>GH: POST issue
 GH-->>MCP: Created issue
 MCP-->>API: Structured result
 API-->>UI: Issue URL and outcome
 UI-->>User: Display result
```

### 6.3 GitHub Actions dispatch and monitoring

``` mermaid
sequenceDiagram
 actor User
 participant UI
 participant API as FastAPI
 participant Agent
 participant MCP as MCP Server
 participant GH as GitHub Actions API
 User->>UI: Request workflow run
 UI->>API: Submit workflow request
 API->>Agent: Resolve repository/workflow/ref/inputs
 Agent->>MCP: list_workflows
 MCP->>GH: List workflows
 GH-->>MCP: Workflow catalogue
 MCP-->>Agent: Workflow details
 Agent-->>UI: Exact dispatch preview
 User->>UI: Approve
 UI->>API: Confirm
 API->>MCP: trigger_workflow
 MCP->>GH: Dispatch workflow
 GH-->>MCP: Dispatch accepted
 MCP-->>API: Pending run discovery
 API-->>UI: Show queued/pending
 loop Bounded polling or refresh
  UI->>API: Request status
  API->>MCP: get_workflow_runs
  MCP->>GH: List recent runs
  GH-->>MCP: Run status/conclusion
  MCP-->>API: Normalized status
  API-->>UI: Updated status
 end
```

**Important:** Dispatch acceptance is not completion and may not provide
a run ID. Correlate a later run using workflow, ref, event, repository,
and dispatch time where possible. Do not claim success until a run
conclusion is observed.

### 6.4 Context-aware PR review

``` mermaid
sequenceDiagram
 actor User
 participant UI
 participant API
 participant Agent
 participant MCP as MCP Client/Server
 participant GH as GitHub
 User->>UI: Review PR #N
 UI->>API: Review request
 API->>Agent: Request
 Agent->>MCP: get_pull_request_diff
 MCP->>GH: Fetch diff
 GH-->>MCP: Diff
 MCP-->>Agent: Bounded diff
 Agent->>MCP: Fetch relevant files/context
 MCP->>GH: Get file content
 GH-->>MCP: File content
 MCP-->>Agent: Context
 Agent->>Agent: Analyze diff with context
 Agent-->>API: Findings and evidence
 API-->>UI: Advisory review
 UI-->>User: Display findings/limitations
```

## 7. Data flow

### 7.1 Request lifecycle

1.  React submits request, selected repository, and session context.
2.  FastAPI authenticates the user and creates a request/correlation ID.
3.  Agent interprets intent and discovers MCP capabilities.
4.  Agent proposes tool and arguments.
5.  MCP server validates schema, identity, repository access, policy,
    and approval.
6.  Adapter calls GitHub.
7.  Server normalizes and bounds result, then audits.
8.  Agent synthesizes a response; API returns it to UI.

``` mermaid
flowchart LR
 A[User request] --> B[FastAPI validation]
 B --> C[Agent intent and plan]
 C --> D[MCP discovery]
 D --> E[Tool invocation]
 E --> F[Schema and policy validation]
 F --> G[GitHub adapter]
 G --> H[GitHub]
 H --> I[Normalized bounded result]
 I --> J[Agent synthesis]
 J --> K[UI response]
 B --> L[(Audit/session DB)]
 F --> L
 I --> L
```

### 7.2 Data classification

  --------------------------------------------------------------------------
  Data              Source            Risk                 Handling
  ----------------- ----------------- -------------------- -----------------
  Repository        GitHub            Low/medium           Access control;
  metadata                                                 selective cache

  Source files and  GitHub            Confidential         Fetch minimum
  diffs                                                    needed; bound
                                                           size

  Issues/PR         GitHub/user       Untrusted            Treat as data
  descriptions                        instructions         only

  Workflow logs     GitHub            May contain secrets  Redact
                                                           best-effort;
                                                           bound; untrusted

  GitHub            GitHub            Secret               Server-side
  token/private key                                        secret store;
                                                           never
                                                           prompt/log/UI

  User request      User              May be confidential  Minimize
                                                           retention and
                                                           restrict access

  Approval record   Application       Security-sensitive   Bind actor,
                                                           action, target,
                                                           argument hash

  AI review         LLM               Advisory             Label and
                                                           preserve evidence
  --------------------------------------------------------------------------

### 7.3 Persistence model

  -----------------------------------------------------------------------
  Table                   Key fields              Purpose
  ----------------------- ----------------------- -----------------------
  `users`                 id, created_at, status  Application identity

  `github_connections`    id, user_id, account,   Connection metadata;
                          token_reference         token stored
                                                  encrypted/outside DB

  `sessions`              id, user_id, created_at Chat session

  `requests`              id, session_id, status, Request lifecycle
                          created_at              

  `approvals`             id, request_id,         Approval lifecycle
                          actor_id, action_hash,  
                          status, expires_at      

  `audit_events`          id, request_id,         Traceability
                          event_type, tool_name,  
                          outcome                 

  `workflow_run_cache`    repository, run_id,     Optional short-lived
                          status, updated_at      cache
  -----------------------------------------------------------------------

Use migrations and foreign keys. Do not persist full repository files,
diffs, or logs by default. Define retention and per-user access
controls.

## 8. Security architecture

-   Use GitHub App or fine-grained token with minimum scopes.
-   Verify repository access for every operation; do not rely on UI
    visibility.
-   Keep credentials server-side; redact headers and sensitive error
    details.
-   Require explicit approval for issue creation, workflow
    dispatch/rerun, and future writes.
-   Approval must be single-use, expire, and bind to actor, repository,
    operation, and normalized argument hash.
-   Treat repository files, issue/PR text, commit messages, and logs as
    untrusted prompt-injection vectors.
-   Restrict the agent to discovered tools; validate arguments in code.
-   Sanitize rendered content; set request and payload limits.
-   No autonomous merge, deploy, code edit, or arbitrary command tool in
    MVP.

## 9. Error handling and observability

  -----------------------------------------------------------------------
  Condition                           Expected behavior
  ----------------------------------- -----------------------------------
  Invalid tool input                  Reject before GitHub call

  No repository access                Deny and audit

  GitHub 401/403                      Explain auth/permission issue;
                                      never leak token

  404                                 Resource not found or not visible

  Rate limit                          Respect reset/retry-after; show
                                      retryable state

  Timeout                             Bounded retry only for safe
                                      requests; uncertain writes reported
                                      as unknown

  MCP unavailable                     Fail safely; do not bypass MCP

  LLM unavailable                     Controlled error; keep non-AI views
                                      available

  Workflow dispatch accepted          Display pending, not completed

  Run not indexed yet                 Bounded polling/manual refresh

  Oversized file/diff/log             Truncate safely and mark partial
  -----------------------------------------------------------------------

Carry a correlation ID across API, agent, MCP, and audit. Audit fields:
event ID/time, actor, session/request ID, tool, repository, operation
class, redacted arguments, approval ID, outcome, GitHub resource/run ID,
error code. Never log secrets.

## 10. Deployment view

**Development:** React dev server; FastAPI; MCP server process/module;
SQLite; dedicated GitHub test repo; server-side LLM key.

**Demo:** HTTPS frontend/backend; MCP server accessible only to backend;
secret storage outside source control; restricted GitHub App/token; test
repository; backups and retention policy. Do not grant production write
permissions for a demo.

## 11. Suggested repository structure

``` text
repopilot/
├── frontend/src/{components,pages,services}/
├── backend/app/{api,agent,mcp_client,policy,audit,db}/
├── mcp_server/{tools,resources,prompts,github,policy}/
├── tests/{unit,integration,evaluation}/
├── .github/workflows/
├── docs/
└── README.md
```

## 12. Architecture decisions

  -----------------------------------------------------------------------
  ID                      Decision                Reason
  ----------------------- ----------------------- -----------------------
  ADR-01                  Custom MCP server is    MCP is a core
                          GitHub capability       contribution
                          boundary                

  ADR-02                  Separate GitHub REST    Provider logic isolated
                          adapter                 from protocol

  ADR-03                  FastAPI backend         Python integration and
                                                  API support

  ADR-04                  SQLite for MVP          Lightweight academic
                                                  prototype

  ADR-05                  Approval for mutating   Prevent unintended
                          actions                 writes

  ADR-06                  AI output advisory      Probabilistic output is
                                                  not authoritative

  ADR-07                  No agent direct GitHub  Consistent policy and
                          bypass                  audit
  -----------------------------------------------------------------------

## 13. Acceptance criteria

-   React request reaches FastAPI and returns a correlated response.
-   MCP client discovers tools from the custom server.
-   At least six GitHub capabilities execute through MCP.
-   MCP server calls GitHub through the separate adapter.
-   Protected operations are blocked until exact approval.
-   Dispatch acceptance and completed workflow status are distinct.
-   Audit links request, tool, approval, and outcome.
-   Tokens are absent from browser, prompts, and logs.
-   Tests cover success, invalid input, denied access, and upstream
    errors.

## 14. Open implementation decisions

Pin the MCP Python SDK and transport; choose GitHub App vs fine-grained
token; choose LLM provider/model; decide background task strategy; set
approval expiry, audit retention, and maximum file/diff/log sizes.
Record decisions in ADRs without weakening the controls above.
