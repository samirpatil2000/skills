---
name: feedback
description: Obtain two independent expert reviews using the most suitable models available through external CLI tools. Use when invoked through /feedback or when explicitly asked for independent expert feedback.
---

# Independent Feedback

Obtain two independent, evidence-based expert reviews of the requested work and consolidate them into actionable recommendations.

## 1. Model Selection

- Inspect available CLI tools, authenticated models and their capabilities.
- Select the two most suitable models based on the domain, task complexity and required expertise.
- Prefer different model families to reduce correlated biases.
- Use any suitable combination of Claude Code CLI, Codex CLI or other available CLIs.
- When a reviewer runs on Claude Code CLI, use Opus at medium effort: `claude -p "<reviewer prompt>" --model opus --effort medium --output-format text < /dev/null`.
- If only one model is available, launch two isolated sessions using that model.
- Never substitute your own assessment for an external review. Explicitly report any unavailable reviewer.

## 2. Expert Prompt Construction

Before launching reviewers, think about how a top 1% practitioner in the relevant discipline would commission this review.

Construct a domain-specific prompt covering:

- **Expertise:** The appropriate professional role, specialization and level of expertise.
- **Context:** Intended outcome, audience, constraints and creative or technical direction.
- **Scope:** Exact sections, files, timestamps or components to inspect.
- **Primary material:** Original assets, source files, rendered outputs, references and relevant documentation.
- **Methodology:** Professional inspection techniques, tools and testing procedures appropriate to the domain.
- **Benchmarks:** Relevant industry standards, best-in-class references and observable quality criteria.
- **Validation:** Objective methods for confirming each finding and verifying the proposed correction.

Adapt the prompt to the actual task. Avoid generic instructions such as "review this and give feedback."

## 3. Independent Parallel Reviews

Launch two fresh, isolated CLI sessions simultaneously.

Both reviewers must receive the same expert prompt, source material, scope and evaluation criteria.

Neither reviewer should have access to:

- The other reviewer's findings.
- Your preliminary assessment or preferred solutions.
- Previous implementation decisions or justifications, unless essential to the review.

Both reviewers must inspect the actual work directly, remain read-only and produce their reports independently.

### Reviewer Prompt Template

You are a senior {domain specialist} conducting an independent professional review of {artifact}.

Your responsibility is to identify everything preventing this work from meeting {target quality standard} within the specified scope.

Context: {context}
Scope: {scope}
Source material: {inputs}
References: {references}
Constraints: {constraints}
Inspection methodology: {domain-specific methods}
Evaluation criteria: {criteria}

Inspect the actual work using the appropriate professional tools and techniques. Conduct additional research where necessary, prioritizing primary sources and established professional practices.

For every finding, provide:

- Severity — Blocker, Major, Minor or Polish.
- Exact location — timestamp, frame, file, line or component.
- Observation — what is wrong.
- Evidence — how you identified or reproduced it.
- Impact — why it matters.
- Root cause — distinguish confirmed causes from hypotheses.
- Correction — specific, technically actionable recommendations.
- Validation — how to verify that the correction works.

Identify overlooked issues beyond the obvious ones while respecting the requested scope. Distinguish objective defects from subjective preferences.

Report anything you could not inspect. Avoid generic praise, speculative findings and unnecessary recommendations. Do not modify the work.

## 4. Consolidation and Verification

After both reviews are complete:

- Merge duplicate findings without losing technical nuances.
- Independently verify findings against the original work wherever possible.
- Investigate issues identified by only one reviewer.
- Resolve conflicting recommendations through evidence and professional judgment.
- Preserve valid alternative approaches where trade-offs exist.
- Prioritize recommendations by severity, impact and dependencies.

Agreement between reviewers increases confidence but does not establish correctness. Evidence takes precedence.

## 5. Final Output

Provide a concise consolidated report containing:

1. Overall assessment and the most significant quality gaps.
2. Prioritized findings with evidence and recommended corrections.
3. Important issues identified by only one reviewer.
4. Disagreements and their resolution.
5. Recommended implementation order and acceptance criteria.
6. Models used, coverage limitations and unverified findings.

## Execution Rules

- Run autonomously without unnecessary clarification or approval requests.
- Always attempt two independent external CLI reviews in parallel.
- Use fresh sessions for every invocation.
- Scale review depth to the task while maintaining professional rigor.
- Default to feedback only. Implement fixes only when explicitly requested or when invoked by a parent workflow that authorizes implementation.
- When invoked by /qa-gate, inherit its brief, frozen acceptance criteria and review scope. Return the consolidated findings to the parent workflow, which handles implementation, debate and re-testing.
- Never claim independent validation that was not actually performed.
