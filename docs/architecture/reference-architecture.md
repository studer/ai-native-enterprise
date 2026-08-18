# Reference Architecture

## Purpose

The reference architecture turns enterprise work into governed capabilities usable by both humans and AI agents.

The central architectural split is between:

- **knowledge**: how work should be done;
- **authority**: who or what may do it;
- **orchestration**: when and in what sequence it runs;
- **tools**: how systems are accessed;
- **data**: the authoritative organisational state;
- **artefacts**: generated views of that state.

## Logical layers

```mermaid
flowchart TB
    subgraph L1["1. Interaction and triggers"]
      Human[Human]
      Event[Enterprise event]
      Schedule[Schedule]
      API[API request]
    end

    subgraph L2["2. Agent runtime"]
      Agent[Interactive / background agent]
      Context[Context assembly]
      Planner[Reasoning / planning]
    end

    subgraph L3["3. Skills"]
      Registry[Skill registry]
      Skill[SKILL.md]
      Refs[Policies / examples / schemas]
      Eval[Tests / evaluations]
    end

    subgraph L4["4. Policy and identity"]
      IAM[Identity provider]
      AuthZ[Authorisation / policy engine]
      Approval[Human approval]
    end

    subgraph L5["5. Orchestration"]
      Workflow[Deterministic workflow]
      Queue[Queue / durable execution]
      State[Process state]
    end

    subgraph L6["6. Tool layer"]
      API2[APIs]
      MCP[MCP]
      Connector[Connectors]
      Function[Functions]
    end

    subgraph L7["7. Enterprise systems and data"]
      Apps[Business systems]
      Data[Structured data]
      Docs[Document stores]
      Telemetry[Logs / events]
    end

    Human --> Agent
    Event --> Workflow
    Schedule --> Workflow
    API --> Agent

    Agent --> Context
    Context --> Registry
    Registry --> Skill
    Skill --> Refs
    Skill --> Eval
    Context --> Planner

    Agent --> IAM
    Agent --> AuthZ
    Workflow --> AuthZ
    AuthZ --> Approval

    Planner --> Workflow
    Workflow --> Queue
    Queue --> State
    Workflow --> API2
    Workflow --> MCP
    Workflow --> Connector
    Workflow --> Function

    API2 --> Apps
    MCP --> Apps
    Connector --> Apps
    Function --> Data
    Apps --> Data
    Apps --> Docs
    Apps --> Telemetry
```

## Interactive agents

Interactive agents normally act for a present user.

Preferred access model:

```text
User
  -> authenticates to agent
  -> agent receives delegated user context
  -> tool invocation requests access
  -> target system evaluates user + agent + action + context
```

The agent should not silently replace the user's identity with a more privileged service identity.

## Background agents

Background agents act without a human being present at execution time.

They require:

- a distinct non-human identity;
- a named owner or sponsor;
- an explicit purpose;
- least-privilege entitlements;
- bounded tool access;
- lifecycle controls;
- monitoring;
- revocation;
- clear rules for when human approval is required.

A background agent is not a shared administrator account with an LLM attached.

## Skill registry

The skill registry stores reusable organisational knowledge.

A skill SHOULD contain:

- stable ID;
- version;
- owner;
- purpose;
- input contract;
- output contract;
- instructions;
- constraints;
- tool permissions or expectations;
- side-effect classification;
- examples;
- failure modes;
- evaluation cases;
- change history through version control.

The registry MAY be Git, an artefact registry, a database, or another controlled store. Git is attractive because it provides review, history, branching, CODEOWNERS, and CI.

## Policy and authorisation

Policy decisions sit outside the model.

The model may provide context useful to a policy decision, but the model should not grant itself authority.

Examples:

- user may read records they own;
- background BCP reviewer may read approved BCP tables but not HR case notes;
- reminder workflow may send only to assigned SMEs;
- generated recovery plan requires BC owner approval before publication;
- agent may draft a privilege change but may not approve its own request.

## Orchestration

Durable workflows should handle:

- retries;
- idempotency;
- scheduling;
- deadlines;
- approvals;
- state transitions;
- side-effect confirmation;
- error queues;
- notification delivery;
- compensation or rollback where applicable.

The agent can decide *what should happen*. The workflow engine proves *what did happen*.

## Tool layer

Tools translate agent intent into bounded capabilities.

A good tool:

- has a narrow purpose;
- uses typed inputs and outputs;
- performs its own authorisation checks;
- avoids exposing unnecessary raw system access;
- distinguishes read from write;
- is idempotent where possible;
- returns explicit error states;
- emits audit telemetry.

Prefer business-level tools such as `assign_bcp()` over arbitrary `execute_sql()` when the narrower capability is sufficient.

## Authoritative data

Operational data should have an explicit owner and source of truth.

Typical categories:

- master data;
- transactional data;
- process state;
- evidence;
- findings;
- approvals;
- generated artefact metadata;
- telemetry.

AI-produced interpretations should be stored separately from source facts when that distinction matters.

## Artefact generation

Generated documents should include enough metadata to identify:

- source record;
- data version;
- skill version;
- generation timestamp;
- approval state;
- artefact version.

This makes the document a traceable projection rather than a disconnected file.
