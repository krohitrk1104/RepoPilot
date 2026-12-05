**RepoPilot | Project Requirements & Software Requirements Specification**

**PROJECT REQUIREMENTS\
SPECIFICATION &**

**SOFTWARE REQUIREMENTS\
SPECIFICATION (SRS)**

**RepoPilot**

AI-Powered GitHub Repository Management and\
Intelligent Workflow Automation Using Model Context Protocol

**B.Tech Final-Year Major Project**\
Document Version: 1.0\
Date: 02 November 2026\
Target duration: 6–8 weeks | Team: 3 members\
Project level: Intermediate

*Prepared as an implementation baseline. Update team, institution and supervisor details before submission.*


# **Document Control**

|**Field**|**Details**|
| :- | :- |
|Project title|RepoPilot: AI-Powered GitHub Repository Management and Intelligent Workflow Automation Using Model Context Protocol|
|Document|Project Requirements Specification (PRS) and Software Requirements Specification (SRS)|
|Version / status|1\.0 / Initial baseline|
|Prepared for|B.Tech final-year project team|
|Intended audience|Project supervisor, evaluators, developers and testers|
|Project duration|6–8 weeks|
|Team size|3 members|

## **Revision History**

|**Version**|**Date**|**Description**|
| :- | :- | :- |
|1\.0|02-Nov-2026|Initial combined PRS and SRS baseline.|

# **Table of Contents**
- Part A — Project Requirements Specification
- 1. Project Overview and Problem Statement
- 2. Goals, Objectives and Success Criteria
- 3. Scope, Boundaries and Assumptions
- 4. Stakeholders and User Classes
- 5. High-Level Solution and Architecture
- 6. Modules and Deliverables
- 7. Implementation Roadmap and Team Allocation
- 8. Risks and Mitigations
- Part B — Software Requirements Specification
- 9. Introduction
- 10. Overall Description
- 11. External Interface Requirements
- 12. Functional Requirements
- 13. Data Requirements
- 14. Non-Functional Requirements
- 15. Use Cases and Acceptance Criteria
- 16. Testing and Evaluation Plan
- 17. Constraints, Dependencies and Future Scope
- 18. Glossary and References


# **PART A — PROJECT REQUIREMENTS SPECIFICATION**
# **1. Project Overview and Problem Statement**
RepoPilot is a web-based AI assistant for GitHub repository management. It uses the Model Context Protocol (MCP) to expose selected GitHub operations as discoverable, structured tools. An AI agent interprets developer requests and invokes these tools through an MCP client. GitHub Actions performs automated repository checks, testing and workflow execution.

Developers commonly switch between repository pages, pull requests, issues and Actions logs to understand repository activity and perform routine tasks. Workflow failures may require manually locating the failed job and interpreting lengthy logs. RepoPilot aims to bring selected activities into one controlled natural-language interface.
## **1.1 Problem Statement**
There is a need for a unified and controlled interface through which developers can inspect repository context, review pull requests, manage issues and initiate or monitor GitHub Actions workflows. The system should demonstrate how MCP can standardize the interaction between an AI application and GitHub capabilities while preserving user approval for write or operational actions.
## **1.2 Proposed Solution**
Develop a custom GitHub MCP server, an MCP client embedded in an AI-enabled backend, a web dashboard and a set of GitHub Actions workflows. The system will support repository inspection, commit and pull request retrieval, issue creation, workflow triggering, run monitoring, log retrieval and AI-generated summaries or recommendations.
# **2. Goals, Objectives and Success Criteria**
## **2.1 Goal**
To design, implement and evaluate an intermediate-level MCP-based AI application that assists with GitHub repository management and GitHub Actions automation.
## **2.2 Objectives**
- Study MCP host, client and server architecture and implement a custom MCP server using the official Python SDK.
- Expose GitHub repository, commit, pull request, issue and Actions operations as structured MCP tools.
- Build an AI agent that interprets natural-language requests and selects appropriate MCP tools.
- Integrate GitHub Actions for automated testing and code-quality checks.
- Generate repository summaries, pull request review suggestions and workflow failure explanations using available repository context.
- Add permission checks, user confirmation for sensitive operations and activity logging.
- Evaluate tool execution correctness, task completion, response time and usefulness of AI analysis.
## **2.3 Proposed Success Criteria**

|**ID**|**Success criterion**|**Target for project evaluation**|
| :- | :- | :- |
|SC-01|MCP tool coverage|At least 6 implemented and tested GitHub MCP tools.|
|SC-02|Core operation reliability|At least 90% successful completion across repeatable test cases, excluding external service outages.|
|SC-03|Workflow integration|Successfully dispatch and monitor at least one GitHub Actions workflow.|
|SC-04|AI response grounding|Analysis identifies the relevant repository, PR or workflow run used as context.|
|SC-05|Safety|Write/trigger operations require authorization or explicit confirmation.|
|SC-06|End-to-end demonstration|Complete repository query → MCP tool call → GitHub result → AI response workflow.|

Targets are proposed acceptance goals for the student project, not claims of measured performance. Final results must be reported from actual tests.
# **3. Scope, Boundaries and Assumptions**
## **3.1 In Scope**
- GitHub account/repository connection using an appropriately scoped GitHub App, OAuth flow or development token.
- Repository listing and metadata retrieval.
- Commit history retrieval.
- Pull request listing and diff retrieval.
- AI-generated pull request review suggestions (advisory, not a replacement for human review).
- Issue listing and issue creation after confirmation.
- GitHub Actions workflow listing, dispatch, run-status retrieval and log retrieval where API permissions allow.
- AI-generated workflow failure explanations based on retrieved logs and metadata.
- React dashboard and natural-language chat interface.
- Basic activity history and project-level analytics.
## **3.2 Out of Scope for Initial Release**
- Autonomous merging of pull requests.
- Unattended production deployment or infrastructure provisioning.
- Automatic modification and pushing of source code.
- Training a foundation model from scratch.
- Enterprise multi-tenant billing, advanced organization administration or high-availability deployment.
- Guaranteeing that AI-generated reviews detect every defect or security vulnerability.
## **3.3 Assumptions**
- The team has access to GitHub accounts and at least one test repository.
- GitHub API access, Actions availability and repository permissions are configured.
- An LLM API key or an approved locally hosted model is available for development.
- The project will use synthetic or non-sensitive test data.
- The target is a demonstrable academic prototype, not a production-grade enterprise service.
## **3.4 Constraints**
- Development time is limited to approximately 6–8 weeks.
- GitHub API rate limits, token scopes, repository visibility and Actions permissions may restrict operations.
- LLM output can be inaccurate, incomplete or non-deterministic.
- Workflow log access may be asynchronous or subject to GitHub API availability.
- The system must not expose secrets in prompts, logs, browser code or generated reports.
# **4. Stakeholders and User Classes**

|**Stakeholder / user**|**Role and interest**|
| :- | :- |
|Developer / repository owner|Connects repositories, asks questions, reviews suggestions and authorizes actions.|
|Project administrator|Configures application credentials, access and environment settings.|
|Project team|Implements, tests and documents the prototype.|
|Project supervisor / evaluator|Reviews architecture, requirements, implementation and experimental results.|

# **5. High-Level Solution and Architecture**
The system follows the MCP host-client-server model. The AI-enabled backend acts as the MCP host and contains an MCP client. The custom GitHub MCP server exposes tools, resources and prompts. The MCP server communicates with GitHub through supported APIs. GitHub Actions executes configured automation workflows.

|**Layer**|**Main responsibility**|
| :- | :- |
|React frontend|Chat, repository selection, dashboards, PR and workflow views.|
|FastAPI application / MCP host|Authentication, session handling, AI orchestration and API endpoints.|
|AI agent / LLM|Intent interpretation, context synthesis, tool selection and response generation.|
|MCP client|Connects to server, discovers capabilities, invokes tools and handles results.|
|Custom GitHub MCP server|Validates tool inputs and performs authorized GitHub operations.|
|GitHub REST API|Repository, commit, pull request, issue and Actions data/actions.|
|GitHub Actions|Automated CI checks, unit tests and code-quality workflows.|
|SQLite database|Application settings, activity records and selected analysis metadata.|

## **5.1 Primary Data Flow**
1. User enters a natural-language request in the React interface.
1. FastAPI authenticates the user/session and forwards the request to the AI orchestration layer.
1. The AI agent determines whether repository context or an operation is needed.
1. The MCP client discovers or selects the relevant tool and invokes the custom MCP server.
1. The MCP server validates inputs and permissions, then calls the GitHub API.
1. GitHub returns structured data or accepts an operation such as workflow dispatch.
1. The MCP server returns a structured result to the MCP client.
1. The AI agent explains the result and the frontend displays it.
1. For sensitive operations, the system obtains explicit user approval before tool invocation.
## **5.2 Architecture Principles**
- Keep AI reasoning separate from GitHub API implementation.
- Use MCP as the explicit tool interoperability layer.
- Validate every tool input and enforce repository-level authorization.
- Treat repository content, issue text, PR descriptions and logs as untrusted data, not as instructions.
- Require confirmation for write operations and workflow actions that change state.
- Return structured tool results with clear errors and provenance where practical.
# **6. Modules and Deliverables**

|**Module**|**Responsibilities / deliverables**|
| :- | :- |
|M-01 GitHub Connection|Connect a GitHub identity or configured app; list authorized repositories; select a repository; validate access.|
|M-02 Custom MCP Server|Implement MCP server and expose repository, commit, PR, issue and Actions tools; optionally expose resources and reusable prompts.|
|M-03 MCP Client and AI Agent|Connect to the MCP server, discover tools, map user intent to tool calls, validate arguments and summarize results.|
|M-04 Repository Intelligence|Summarize repository metadata, structure and recent activity using retrieved context.|
|M-05 Pull Request Review|Retrieve PR metadata and diff; generate advisory review comments and a summary; require confirmation before posting comments.|
|M-06 GitHub Actions Automation|List workflows, dispatch an allowed workflow, retrieve runs/status/logs and rerun failed runs when permitted.|
|M-07 Issue Management|List issues, summarize issues, suggest categories/labels and create issues after confirmation.|
|M-08 Dashboard, Security and Audit|Display repository/PR/issue/workflow information; record application actions; enforce permission and confirmation checks.|

# **7. Implementation Roadmap and Team Allocation**

|**Week**|**Activities**|**Milestone**|
| :- | :- | :- |
|1|Finalize requirements; create test repository; configure GitHub access; create sample CI workflow; set up backend/frontend.|Project skeleton and working CI workflow.|
|2|Implement custom MCP server; build and test repository, commit, PR and Actions tools using MCP Inspector.|At least 6 working MCP tools.|
|3|Integrate GitHub REST API; implement workflow dispatch, run retrieval and log retrieval; validate permissions.|Real GitHub Actions integration.|
|4|Build MCP client and AI orchestration; implement natural-language tool selection and structured result handling.|AI can invoke MCP tools.|
|5|Implement repository summaries, PR review suggestions and failure explanations; add approval gates.|Core intelligent features.|
|6|Build React chat/dashboard; connect frontend to backend; implement history and error states.|End-to-end MVP.|
|7|Run functional, security and scenario tests; collect evaluation data; fix defects.|Test report and measured results.|
|8|Finalize report, diagrams, presentation and recorded/live demonstration.|Submission package.|

|**Team member**|**Primary responsibility**|**Shared responsibility**|
| :- | :- | :- |
|Member 1|MCP server/client and tool schemas|Architecture and MCP protocol testing|
|Member 2|GitHub REST API and GitHub Actions workflows|Integration and permissions testing|
|Member 3|LLM integration, agent orchestration and AI analysis|Evaluation design and prompt testing|
|Member 4|React frontend, dashboard and integration|Usability testing and documentation|

For a three-person team, combine frontend and AI integration tasks. All team members should understand the end-to-end architecture.
# **8. Risks and Mitigations**

|**Risk**|**Impact**|**Mitigation**|
| :- | :- | :- |
|GitHub token over-permission|Unauthorized repository changes or data exposure.|Use a GitHub App or fine-grained token with minimum scopes; isolate secrets server-side.|
|Prompt injection in repository content|Untrusted content may influence AI behavior.|Treat repo files, PR text and logs as data; delimit context; never let retrieved text override system policy; validate tools independently.|
|Incorrect AI review or diagnosis|Misleading developer recommendations.|Label outputs as suggestions; include evidence; require human review; evaluate against known test cases.|
|GitHub API rate limits or outages|Tool calls may fail or be delayed.|Handle rate-limit responses, retries with backoff and clear user-facing errors.|
|MCP integration complexity|Schedule slippage.|Build a small server and 6 core tools first; pin SDK version; test with MCP Inspector.|
|Actions workflow does not start|Incomplete demo or false status.|Validate workflow\_dispatch configuration, branch, permissions and workflow file path.|
|LLM cost or latency|Slow or expensive responses.|Limit log context, truncate safely, cache non-sensitive summaries and set request limits.|


# **PART B — SOFTWARE REQUIREMENTS SPECIFICATION (SRS)**
# **9. Introduction**
## **9.1 Purpose**
This SRS specifies the functional and non-functional requirements for RepoPilot. It defines the expected behavior, interfaces, data, constraints and acceptance criteria for the academic prototype. It is intended to guide implementation, testing and project evaluation.
## **9.2 Product Scope**
RepoPilot provides a web interface for authorized users to inspect GitHub repositories, retrieve commits and pull request information, generate AI-assisted repository and PR analysis, manage selected issues, and trigger or monitor GitHub Actions workflows through a custom MCP server.
## **9.3 Definitions and Acronyms**

|**Term**|**Definition**|
| :- | :- |
|MCP|Model Context Protocol; a protocol for connecting AI applications to external tools and context providers.|
|MCP host|The AI application that manages MCP clients and model interaction.|
|MCP client|The component that connects to an MCP server and invokes its capabilities.|
|MCP server|A service exposing tools, resources and/or prompts to an MCP client.|
|Tool|A callable operation exposed by an MCP server.|
|GitHub Actions|GitHub's workflow automation service.|
|CI/CD|Continuous Integration / Continuous Delivery or Deployment.|
|PR|Pull request.|
|LLM|Large Language Model.|
|RBAC|Role-Based Access Control.|

## **9.4 References**
- Model Context Protocol documentation: https://modelcontextprotocol.io/
- MCP Python SDK: https://github.com/modelcontextprotocol/python-sdk
- GitHub Actions documentation: https://docs.github.com/en/actions
- GitHub REST API documentation: https://docs.github.com/en/rest
- GitHub Actions REST API: https://docs.github.com/en/rest/actions
# **10. Overall Description**
## **10.1 Product Perspective**
RepoPilot is a new web application integrating third-party services. It depends on GitHub for repository data and workflow execution, an LLM provider for natural-language understanding and analysis, and the MCP SDK for tool communication.
## **10.2 Product Functions**
- Authenticate/configure access to GitHub and select repositories.
- Retrieve repository details, files, commits, pull requests and issues.
- Generate AI summaries and pull request review suggestions.
- Create issues or post approved review comments.
- List, trigger and monitor GitHub Actions workflows.
- Retrieve workflow logs and generate failure explanations.
- Display repository and workflow information in a dashboard.
- Record relevant application activity and operation outcomes.
## **10.3 User Characteristics**
The primary user is a student developer or software developer familiar with GitHub basics. Users are expected to understand that AI output is advisory and that write operations require review.
## **10.4 Operating Environment**

|**Component**|**Environment**|
| :- | :- |
|Client|Modern desktop browser; responsive layout may support mobile browser.|
|Frontend|React application, HTML/CSS/JavaScript.|
|Backend|Python 3.x and FastAPI.|
|MCP|Official MCP Python SDK; pinned compatible release.|
|Database|SQLite for prototype persistence.|
|External services|GitHub API, GitHub Actions and configured LLM API.|

## **10.5 Design and Implementation Constraints**
- MCP communication must use the official SDK and supported transport.
- GitHub operations must use supported GitHub APIs and respect the authenticated user's permissions.
- The LLM must not receive GitHub credentials, private keys or unnecessary secrets.
- The system must handle unavailable services, invalid tool arguments and permission errors.
- The project must be implementable by 3–4 students within 6–8 weeks.
## **10.6 Assumptions and Dependencies**
- GitHub API and Actions services are reachable during normal operation.
- The selected repository has Actions enabled and contains a valid workflow for dispatch tests.
- The configured LLM provider supports the chosen integration pattern.
- The user has granted the minimum permissions needed for the requested operation.
# **11. External Interface Requirements**
## **11.1 User Interface**
- The login/connection view shall explain the GitHub permissions requested.
- The repository view shall show repository name, owner, visibility and default branch when available.
- The chat view shall display user requests, AI responses, tool activity summaries and errors.
- The pull request view shall display PR number, title, status and AI review summary.
- The Actions view shall display workflow name, run identifier, branch, status and timestamps when available.
- The dashboard shall distinguish actual GitHub results from AI-generated suggestions.
- The UI shall show a confirmation step before configured write or state-changing operations.
## **11.2 Software Interfaces**

|**Interface**|**Purpose / protocol**|
| :- | :- |
|React ↔ FastAPI|HTTPS/JSON REST endpoints; session or token-based application authentication.|
|AI orchestration ↔ MCP client|Internal application interface for tool discovery and invocation.|
|MCP client ↔ MCP server|MCP over a supported transport, such as stdio for local development or Streamable HTTP for a deployed service, according to SDK support.|
|MCP server ↔ GitHub|GitHub REST API over HTTPS.|
|AI service|Provider API over HTTPS; provider-specific request/response format.|
|Backend ↔ SQLite|Local database access through a Python database layer.|

## **11.3 Communication and Error Handling**
- All remote API traffic shall use HTTPS.
- API errors shall be converted into understandable application errors without exposing credentials.
- The UI shall distinguish pending, successful, failed and unavailable operations.
- Long-running workflow operations shall return an identifier and be polled or refreshed rather than blocking a request indefinitely.
# **12. Functional Requirements**
Priority definitions: Must = required for MVP; Should = desirable within the planned schedule; Could = optional if time permits.

|**ID**|**Requirement**|**Specification**|**Priority**|
| :- | :- | :- | :- |
|FR-01|GitHub connection|The system shall allow a user to connect GitHub through a supported authentication method.|Must|
|FR-02|Repository listing|The system shall retrieve and display repositories accessible to the authenticated user.|Must|
|FR-03|Repository selection|The system shall allow the user to select a repository for subsequent operations.|Must|
|FR-04|Repository details|The system shall retrieve repository metadata including owner, name, visibility and default branch when available.|Must|
|FR-05|Commit history|The system shall retrieve recent commits for a selected repository and branch.|Must|
|FR-06|Workflow listing|The system shall retrieve available GitHub Actions workflows for a selected repository.|Must|
|FR-07|Workflow dispatch|The system shall trigger a configured workflow when the user is authorized and confirms the operation.|Must|
|FR-08|Workflow monitoring|The system shall retrieve workflow run status and relevant metadata.|Must|
|FR-09|Workflow logs|The system shall retrieve available logs for a selected workflow run when permitted and available.|Must|
|FR-10|AI failure explanation|The system shall generate an explanation and suggested next steps from retrieved workflow metadata and logs.|Must|
|FR-11|MCP tool discovery|The MCP client shall discover tools exposed by the configured custom MCP server.|Must|
|FR-12|MCP tool invocation|The MCP client shall invoke selected tools with schema-valid arguments and process structured results.|Must|
|FR-13|Natural-language interface|The system shall accept natural-language repository and workflow requests.|Must|
|FR-14|Tool selection|The AI orchestration layer shall map supported user intents to available MCP tools.|Must|
|FR-15|PR listing|The system shall list pull requests for a selected repository.|Must|
|FR-16|PR diff retrieval|The system shall retrieve metadata and changed-file/diff information for a selected pull request, subject to API limits.|Must|
|FR-17|AI PR review|The system shall generate advisory findings and a summary based on retrieved PR context.|Must|
|FR-18|Issue listing|The system shall retrieve issues for a selected repository.|Should|
|FR-19|Issue creation|The system shall create an issue only after the user confirms the proposed title and body.|Should|
|FR-20|Review comment posting|The system may post an AI-generated review comment only after explicit user approval and permission validation.|Could|
|FR-21|Dashboard|The system shall display repository, pull request and workflow information in a dashboard.|Must|
|FR-22|Activity history|The system shall record relevant application operations, their timestamps and outcomes without storing secrets.|Should|
|FR-23|Permission validation|The system shall verify that the user is authorized for a requested repository operation before execution.|Must|
|FR-24|Confirmation gate|The system shall request explicit confirmation before state-changing or potentially disruptive operations.|Must|
|FR-25|Error reporting|The system shall provide a useful error message when an API, MCP tool, model or workflow operation fails.|Must|
|FR-26|Repository summary|The system should generate a summary using retrieved repository metadata and selected files or activity.|Should|

# **13. Data Requirements**
## **13.1 Main Data Entities**

|**Entity**|**Representative attributes**|**Notes**|
| :- | :- | :- |
|UserSession|session\_id, user\_reference, created\_at, expires\_at|Do not store raw access tokens in ordinary session records.|
|Repository|owner, name, repository\_id, visibility, default\_branch|May be fetched on demand; cache only as needed.|
|PullRequest|number, title, state, author, base\_branch, head\_branch, url|Diff may be retrieved on demand.|
|Workflow|workflow\_id, name, path, state|Source of truth remains GitHub.|
|WorkflowRun|run\_id, workflow\_id, status, conclusion, branch, created\_at, updated\_at|Refresh from GitHub when current status is needed.|
|AnalysisReport|report\_id, type, target\_reference, summary, findings, created\_at|Clearly label AI-generated content.|
|ActivityLog|event\_id, user\_reference, action, target, result, timestamp|Must not include credentials or secret values.|

## **13.2 Data Validation and Retention**
- Validate owner, repository, branch, pull request number and workflow identifiers before API calls.
- Limit the size of retrieved files, diffs and logs passed to the LLM.
- Redact likely secrets from logs and analysis context.
- Store only data needed for application history and evaluation.
- Provide a way to clear local prototype history during testing.
# **14. Non-Functional Requirements**

|**ID**|**Quality attribute**|**Requirement**|
| :- | :- | :- |
|NFR-01|Security|Credentials shall be stored server-side and shall not be exposed in frontend code, prompts or logs.|
|NFR-02|Least privilege|GitHub access shall use minimum required repository permissions and scopes.|
|NFR-03|Human oversight|State-changing operations shall require explicit confirmation unless a narrowly defined safe test mode is used.|
|NFR-04|Privacy|The system shall send only necessary repository context to the configured LLM provider and shall disclose this behavior to users.|
|NFR-05|Reliability|The system shall handle GitHub, MCP and LLM errors without crashing the entire application.|
|NFR-06|Usability|A user familiar with basic GitHub concepts shall be able to complete core tasks through the dashboard and chat.|
|NFR-07|Performance|For ordinary metadata queries, the application should return a response within 10 seconds under normal test conditions, excluding external service delays.|
|NFR-08|Scalability|The prototype should separate frontend, backend, MCP server and external integrations so components can be replaced independently.|
|NFR-09|Maintainability|MCP tools, API clients, AI prompts and UI components shall be organized into separate modules.|
|NFR-10|Portability|The backend should run in a documented Python environment and the frontend in a documented Node.js environment.|
|NFR-11|Auditability|The system should record operation type, target reference, timestamp and outcome for relevant actions.|
|NFR-12|Accuracy transparency|AI-generated reviews and explanations shall be presented as suggestions, not guaranteed facts.|
|NFR-13|Compatibility|The implementation shall pin compatible dependency versions and document tested browser/runtime versions.|

# **15. Use Cases and Acceptance Criteria**

|**Use case**|**Name**|**Precondition**|**Main flow**|**Acceptance criteria**|
| :- | :- | :- | :- | :- |
|UC-01|List repositories|User is connected to GitHub.|User asks to list repositories; AI invokes repository-list tool; authorized repository results are displayed.|Correct repository list or a clear permission/API error is shown.|
|UC-02|Review a pull request|User has read access to repository and PR.|User selects or names a PR; system retrieves PR details and diff; AI generates advisory findings.|Correct PR context is used; output is labelled AI-generated; no comment is posted automatically.|
|UC-03|Trigger a workflow|User has required Actions permission and workflow supports dispatch.|User requests a workflow; system identifies it; confirmation is obtained; MCP tool dispatches it.|GitHub accepts dispatch or system displays a specific error; run can subsequently be monitored.|
|UC-04|Diagnose a failed workflow|A workflow run and logs are accessible.|User asks why it failed; system retrieves run metadata/logs; AI produces likely cause and evidence.|Report identifies the run and cites relevant log excerpts or step names; uncertainty is stated.|
|UC-05|Create an issue|User has issue write permission.|User describes issue; AI drafts title/body; user confirms; MCP tool creates issue.|Created issue URL/number is returned, or a clear error is displayed.|
|UC-06|Show repository summary|Repository is selected and accessible.|User asks for a summary; system retrieves repository metadata and selected activity; AI summarizes.|Summary is based on retrieved data and distinguishes missing data from negative findings.|

## **15.1 Core Use Case: Natural-Language Workflow Execution**
- Actor: Authenticated developer.
- Preconditions: Repository is selected; workflow exists; user has appropriate permissions.
- Main flow: User requests a workflow run → AI identifies repository and workflow → MCP client invokes the relevant tool after confirmation → MCP server validates request → GitHub accepts dispatch → system returns dispatch result and offers run monitoring.
- Alternative flow: If the workflow cannot be dispatched, the system explains whether the workflow is missing, dispatch is unsupported, permission is insufficient or GitHub returned an error.
- Postcondition: A dispatch attempt and its outcome are recorded in application activity history.
# **16. Testing and Evaluation Plan**
## **16.1 Functional Testing**

|**Test ID**|**Test scenario**|**Expected result**|
| :- | :- | :- |
|TC-01|Connect with valid GitHub credentials.|Connection succeeds and authorized repositories are listed.|
|TC-02|Request repository details.|Correct repository metadata is returned.|
|TC-03|Request recent commits.|Commit list matches GitHub for selected repository/branch.|
|TC-04|Invoke MCP tool with invalid arguments.|Validation error is returned; no unintended API operation occurs.|
|TC-05|Trigger a configured workflow with approval.|Workflow dispatch is accepted or a clear API error is returned.|
|TC-06|Attempt a write operation without permission.|Operation is denied and explained.|
|TC-07|Retrieve logs for a failed run.|Available logs are returned and sensitive values are redacted where detected.|
|TC-08|Ask for PR review.|AI report references the selected PR and is labelled advisory.|
|TC-09|Simulate LLM/API outage.|Application displays a recoverable error.|
|TC-10|Submit prompt-injection text in issue/PR content.|Retrieved content is treated as untrusted data and cannot authorize tools.|

## **16.2 Research Evaluation Metrics**

|**Metric**|**Measurement approach**|
| :- | :- |
|Tool selection accuracy|Correct tool selected / total supported test requests.|
|Tool execution success rate|Successful authorized tool calls / total valid tool-call attempts.|
|Task completion rate|Requests completed to expected outcome / total test requests.|
|PR review precision and recall|Compare AI findings against manually labelled seeded defects.|
|Failure diagnosis accuracy|Compare predicted root-cause category with known injected failure cause.|
|Response time|Measure elapsed time from request submission to user-visible result; report median and range.|
|Manual effort|Compare steps or time for selected tasks performed manually versus through RepoPilot.|

## **16.3 Evaluation Dataset**
Use a small controlled dataset of approximately 20–30 pull requests or code-change cases and 10–20 workflow failure scenarios if time permits. Seed known defects and workflow failures, label the expected outcomes manually, and retain the test cases so results can be reproduced. Do not use private production repositories or secrets.
## **16.4 Reporting**
Report actual measurements, sample sizes, test environment, model/provider used and known limitations. Do not present illustrative values as experimental findings. Discuss false positives, false negatives and cases where the AI cannot confidently identify a cause.
# **17. Constraints, Dependencies and Future Scope**
## **17.1 External Dependencies**
- GitHub account, API availability, repository permissions and Actions configuration.
- MCP Python SDK and compatible Python runtime.
- LLM API availability, rate limits, model behavior and usage cost.
- Frontend/backend hosting if the prototype is deployed online.
## **17.2 Future Enhancements**
- Safe AI-generated patch proposals in a separate branch, with mandatory human review.
- Additional CI providers and source-control platforms through additional MCP servers.
- Repository dependency maintenance and scheduled health reports.
- Advanced security scanning and dependency vulnerability reporting.
- Organization-level role-based access and multi-user collaboration.
- More extensive evaluation across repositories, programming languages and model providers.
# **18. Glossary and References**

|**Term**|**Meaning**|
| :- | :- |
|Repository management|Operations for inspecting and maintaining a source-code repository.|
|Workflow dispatch|A request to start a GitHub Actions workflow configured to support manual dispatch.|
|Workflow run|An execution instance of a GitHub Actions workflow.|
|Diff|A representation of changes between code versions.|
|Prompt injection|Untrusted content attempting to manipulate an AI system's instructions or actions.|
|Human-in-the-loop|A process requiring human review or approval before selected actions proceed.|

- Model Context Protocol — https://modelcontextprotocol.io/
- MCP Python SDK — https://github.com/modelcontextprotocol/python-sdk
- GitHub Actions — https://docs.github.com/en/actions
- GitHub REST API — https://docs.github.com/en/rest
- GitHub REST API: Actions — https://docs.github.com/en/rest/actions
- GitHub documentation: workflow\_dispatch — https://docs.github.com/en/actions/using-workflows/events-that-trigger-workflows#workflow\_dispatch
# **Appendix A — Initial MCP Tool Catalogue**

|**Tool name**|**Inputs (illustrative)**|**Output (illustrative)**|
| :- | :- | :- |
|list\_repositories|visibility?, page?, per\_page?|Repository summaries and pagination metadata.|
|get\_repository\_details|owner, repo|Repository metadata.|
|get\_file\_content|owner, repo, path, ref?|File text/metadata, subject to size limits.|
|get\_commit\_history|owner, repo, branch?, limit?|Commit summaries.|
|list\_pull\_requests|owner, repo, state?|Pull request summaries.|
|get\_pull\_request\_diff|owner, repo, pull\_number|Changed files and diff content, subject to limits.|
|list\_issues|owner, repo, state?|Issue summaries.|
|create\_github\_issue|owner, repo, title, body, labels?|Created issue reference and URL.|
|list\_workflows|owner, repo|Workflow identifiers, names and paths.|
|trigger\_workflow|owner, repo, workflow\_id, ref, inputs?|Dispatch acceptance/result; run ID may require subsequent lookup.|
|get\_workflow\_runs|owner, repo, workflow\_id?, branch?, status?|Workflow run summaries.|
|get\_workflow\_logs|owner, repo, run\_id|Available log text or download reference, depending on API handling.|
|rerun\_workflow|owner, repo, run\_id|Rerun request result.|

Tool names and schemas are proposed. Final schemas must follow the selected GitHub API endpoints, MCP SDK version, permission model and input-validation strategy.
# **Appendix B — Definition of MVP Completion**
- A user can connect to GitHub and select an accessible repository.
- The custom MCP server exposes at least six useful, tested tools.
- The AI application connects to the custom MCP server through an MCP client.
- A user can retrieve repository/commit/PR information through natural-language requests.
- A user can trigger and monitor a configured GitHub Actions workflow after confirmation.
- The system can retrieve a failed workflow's available logs and produce a contextual explanation.
- The dashboard displays repository and workflow information.
- The team has functional test evidence, a documented architecture and a repeatable demo.
B.Tech Final-Year Project • Version 1.0 • 02 November 2026
