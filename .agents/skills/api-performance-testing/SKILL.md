---
name: api-performance-testing
description: Design, execute and audit repeatable HTTP API Load, Stress, Spike and Endurance tests on an authorized environment. Use for workflow design, CSV fixtures, JMeter execution, JTL analysis and performance regression decisions.
---

# API Performance Testing

## Authorization and safety

Use this skill only on an environment the user owns or is authorized to test. Prefer a disposable database and a pinned SUT commit. Never point the default commands at production. Do not delete a database, process or directory that was not created for the current run.

Do not retry a write request blindly. A failed client response can still leave a cart, order or database side effect. Use unique fixture identities and inspect the server contract before deciding whether retry is safe.

## Input contract

Collect these inputs before choosing load:

- Authorized base URL and exact SUT commit.
- Endpoint sequence and expected response contract.
- Side effects, state reset method and account lockout behavior.
- CSV schema and number of identities available.
- Load-generator CPU and memory capacity.
- Load, Stress, Spike and Endurance profiles.
- Latency and error thresholds.
- Output directory and run identifier.

Stop if the SUT version, target environment or reset boundary is ambiguous.

## Output contract

Preserve these outputs for every measured run:

- Test plan and CSV input.
- Raw JTL.
- JMeter HTML report.
- Console and JMeter logs.
- Run metadata containing commit, runtime, profile and status.
- CPU and memory samples tied to process IDs and timestamps.
- Independently calculated sample count, error rate, RPS and percentile metrics.
- Review notes that separate confirmed findings from hypotheses.

## Workflow

### 1. Recon and fixture

Map each endpoint to auth-heavy, read-heavy or transactional behavior. Read the owning source or API contract. Create synthetic identities and verify CSV values against the actual fixture. Use one identity per concurrent VU when sessions, carts, locks or writes share state.

Seed accounts and warm up outside the measured interval. Document exactly how restart or reseed resets state.

### 2. End-to-end workflow

Compose one workflow used by all measured profiles. Correlate token, product ID, cart confirmation and order ID. Validate business state, not only HTTP status. Count a completed workflow separately from raw HTTP samples.

### 3. Profiles and thresholds

Define profiles before measurement:

- Load uses a stable plateau.
- Stress increases through explicit stages.
- Spike records baseline, peak and recovery.
- Endurance uses a sustained point selected from Stress results.

State ramp, plateau, think-time, timeouts, stop limits, sample windows and thresholds. Smoke with a few identities before generating full load.

### 4. Execute and preserve

Run one scenario at a time through CLI. Keep the original JTL bytes. Record the SUT commit, JMeter and Java versions, executor identity, start time and run status. Reset only the disposable fixture created for this test.

### 5. Analyze raw samples

Calculate percentile from explicitly bounded JTL samples. Name whether a value is whole-run, phase or sampler-specific. Check sample count and errors against JMeter HTML statistics. Measure requests and completed workflows separately.

Call a level stable only when repeated runs meet the same criteria. Distinguish the highest stable point tested from the first failing point and from the actual system capacity.

### 6. Review AI claims

Retain the original AI claim next to the correction. Link the raw sample window or source code that supports the verdict. Classify an optimization as feasible, conditional or unsupported. Do not claim improvement until a controlled base and candidate comparison has been measured.

### 7. Regression decision

Use the same runner, runtime, fixture and warm-up for baseline and candidate. Require a minimum sample count. Combine a relative p95 threshold with an absolute millisecond threshold. Repeat suspicious results and reverse run order to reduce hot-machine and I/O bias.

## Failure modes

| Failure | Check | Response |
| --- | --- | --- |
| Port already used | Resolve the listening PID | Stop only a process created for the disposable run or select another port |
| Java or Groovy incompatibility | Run a smoke plan with assertions enabled | Use the verified Java runtime and record the version |
| Native SQLite module missing | Import the module before starting JMeter | Rebuild only inside the disposable SUT clone |
| CSV identity collision | Compare active VU count with unique rows | Add identities or lower concurrency |
| Login lockout contaminates results | Inspect account-specific response sequence | Keep invalid-login checks outside the main workload |
| Dashboard and JTL differ | Compare sample window and configured percentile fields | Report both scopes and recompute from raw JTL |
| HTML report missing | Check JMeter exit code and `html/index.html` | Mark the run incomplete and do not use it as official evidence |

## Verification checklist

- The test target and reset boundary are authorized.
- The SUT commit and runtime versions are recorded.
- CSV values match the actual fixture.
- Smoke reaches every sampler with assertions enabled.
- Plan names and listener types match the assignment or runbook.
- Raw JTL, HTML, logs, metadata and resources exist.
- JTL sample and error counts reconcile with HTML statistics.
- Percentile scope is stated.
- Repeated runs are compared before calling a point stable.
- Every bottleneck statement is labelled confirmed or hypothesis.

For a complete EShop example, read [Order workflow](references/order-workflow.md).
