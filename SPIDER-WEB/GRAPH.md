# Spider Web Graph — Owner-Approved 15-Repository Scope

**Snapshot:** 2026-12-21  
**Manifest:** [pilot-manifest.json](./pilot-manifest.json)  
**Graph semantics:** scope membership is not technical dependency.

## Scope topology

```mermaid
flowchart TD
  CORE["LOOP BOSS Core"]
  RULES["TheRules"]
  CRM["CRM"]
  DISC["Discovery / Spider Web"]
  WEB["Publishing Website"]
  AGENT["Agent Engine"]
  GRAPH["Graph Engine"]
  INSIGHTS["GitHub Insights"]
  FRAME["Framework"]
  DIRECTORY["Project Directory"]
  ZERO["Zero-Trust Guardian"]
  MEMORY["AI Governance Memory Vault"]
  UTILITY["Utility Hub"]
  WORKFLOW["Workflow Engine"]
  TEAM["AI Team Platform"]

  CORE -. "scope_member" .-> RULES
  CORE -. "scope_member" .-> CRM
  CORE -. "scope_member" .-> DISC
  CORE -. "scope_member" .-> WEB
  CORE -. "scope_member" .-> AGENT
  CORE -. "scope_member" .-> GRAPH
  CORE -. "scope_member" .-> INSIGHTS
  CORE -. "scope_member" .-> FRAME
  CORE -. "scope_member" .-> DIRECTORY
  CORE -. "scope_member" .-> ZERO
  CORE -. "scope_member" .-> MEMORY
  CORE -. "scope_member" .-> UTILITY
  CORE -. "scope_member" .-> WORKFLOW
  CORE -. "scope_member" .-> TEAM
```

The dashed links above are **inventory membership visualization only**. They do not claim that LOOP BOSS Core calls, imports, deploys, or technically depends on the other repositories.

## Relationship evidence policy

| Relationship | Evidence required | Current certification |
|---|---|---|
| Scope membership | Owner-approved manifest + GitHub repository metadata | **VERIFIED** |
| Portfolio listing | Actual public link in source/README | **VERIFY PER EDGE** |
| API integration | Endpoint, caller, contract/configuration evidence | **NOT VERIFIED** |
| Package / technical dependency | Import, package manifest, build config, or equivalent source evidence | **NOT VERIFIED** |
| Runtime integration | Authorized end-to-end or health validation | **NOT TESTED** |
| Deployment coupling | Deployment configuration and verified target evidence | **NOT VERIFIED** |

## Graph result

- 15 repository identities are present in the approved manifest.
- 15 repositories returned public metadata and root-directory reads.
- README retrieval was completed for all 15.
- No technical dependency edges are asserted from inventory membership.
- Runtime, deployment, API integration and test status remain unverified / not tested.

**Truth First · Human Leads · AI Assists · GitHub Proves**
