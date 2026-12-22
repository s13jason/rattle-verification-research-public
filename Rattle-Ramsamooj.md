# Rattle research checkpoint

Local bootstrap reproducibility and fixed-contract repair verification (R001–R026)

Jason Ramsamooj   /   Independent Researcher

[ORCID iD 0009-0002-1046-6501](https://orcid.org/0009-0002-1046-6501)

AI DEBUGGING project   /   Technical report 1.0   /   22 December 2026   /   CC BY 4.0

## Abstract

A correct program can fail verification before the prover examines its behavior. We studied that distinction on one Windows workstation running Linux under WSL2. Two successive optimized builds of Rattle agreed on all 837 compiler outputs. We then evaluated four implementations of a function required to return 7.

The reference program initially lacked a proof. A later configuration could not import its chosen tactic. Once a shared proof registration was available, Rattle accepted 7 and 8 − 1 and rejected 8 and 8 − 2 at the return obligation. Both accepted programs passed a separate verdict check, returned 7 and produced identical executable bytes.

> A failed verification command is ambiguous. To classify a contract violation, we required a diagnostic tied to the return goal and a separate calculation showing why the result was wrong.

## Contribution and scope

Anthropic supplied Rattle, AnTT, the tactics, proof dispatch and bootstrap design [1–7]. Local engineering addressed supervision, recovery, evidence capture and diagnosis. No upstream compiler edit was reported. The operator authorized candidates in stages. No autonomous model selected or generated repairs during execution.

## Evidence status

A second offline check compared the paper with a sanitized export of the project records. The checker matched the stage inventories, case inputs, phase exits and displayed timings. Independent live replication remains open.


# 2   Study design and decision rules

## Why separate proof failure from program failure?

Work on automated repair has documented how a change can pass a test suite yet fail to generalize [8]. A fixed postcondition offers another way to evaluate a candidate, provided it captures the intended behavior. Here the entire functional requirement fits on one line. Even in this small example, a failed verification command has several possible meanings.

## Questions and controls

Q1. Do successive optimized builds agree on this machine? The project required recursive equality of the complete Stage 4 and Stage 5 trees, then separately compared paths, types, sizes, hashes and permissions. Stage 5 used a fresh output directory. Both builds shared a machine and ancestry. Third-party replication remains open [9].

Q2. Can the verifier distinguish two valid implementations from two invalid ones? The invariant was the UTF-8 postcondition below, including its indentation and trailing line feed. We changed only the function body across the four primary cases. The compiler, 42 logic mappings, policy and generic proof registration were held fixed according to the run reports.

```text
fn main() -> u8
    ensures { result ≡ 7 }
{
    7
}
```

## Decision rules applied to the recorded evidence

|Outcome|Required observations|
|---|---|
|Accepted|Theorem and verdict succeed. The verified executable exits 7.|
|Contract violation|The diagnostic reaches the return goal. Independent evaluation contradicts it.|
|Inconclusive|Proof search stops without evidence that the proposition is false.|
|Setup failure|A missing module, missing proof, launcher failure or unavailable service blocks evaluation.|

An exit code alone cannot establish a contract violation. We excluded setup failures from the four program outcomes and kept them in the engineering history. Negative cases stopped at theorem generation. A missing verdict in these rows means the procedure stopped as designed.

The executable exit is a runtime observation. The verdict is a separate check inside the same toolchain. They do not provide two independent implementations of the proof checker.


# 3   Building and recovering the toolchain

## Environment and intervention

The reported host ran Windows 10 with an Intel Core i7-6700, 28 GB installed RAM and Ubuntu 24.04 under WSL2. The project used a temporary 22 GiB WSL limit, four logical CPUs, a 400% quota, a 19 GiB build ceiling, a 15 GiB adaptive maximum and zero build swap. One job ran per compilation phase. The supervisor monitored Windows available RAM and commit headroom, plus Linux available RAM, against respective reserves of 5, 6 and 2.5 GiB.

|Stage|Output or check|Reported time|Peak GiB|
|---|---|---|---|
|0|AnTT and generated inputs|20m 51s|8.95|
|1|Bootstrap compiler|11h 20m|10.24|
|2|Candidate build completed|1h 11m|10.58|
|3|Development compiler|24m 57s|1.85|
|4|First profiled O3 build|13m 30s|2.01|
|5|Second profiled O3 build|9m 38s|2.11|

Table 1. Stage 0 covers compilation. Stage 1 covers the bootstrap run. Stage 2 covers the candidate build (native exit 0, wrapper exit 3 pending separate archive verification, which later passed). Stages 3 and 4 include recovery. Stage 5 records wrapper time through recovery. Peaks are observed build-group values. Timing boundaries differ.

## What changed during the build

An extra 8 GiB rule stopped Stage 0 attempt four during memory release. Attempt five succeeded at the same 8.95 GiB peak. The exact patch is missing. Restoring file modes fixed a separate recovery mismatch. Stage 2 needed separate limits on object jobs and Cargo. A Rustup settings probe triggered two unintended downloads. The operator then used pinned binaries and checked ten target archives offline.

Stage 3 separated harmless rehearsal workloads from live compiler admission. The reported live budget was 9,984 MiB against a 9,728 MiB minimum. Stage 4 corrected recovery paths that still pointed to Stage 3. Stage 5 used Stage 4 to rebuild with the same optimization profile [1].

## Recovery evidence

The audit matched all 837 outputs (836 intermediates and the compiler). Stage 4 had 850 payload files plus its manifest (851 tar members). Stage 5 had 851 plus its manifest (852 members). Each protected baseline restored from 190 packaged files totaling 3,129,213,291 bytes. Both drives share one host. Full OS recovery is untested.


# 4   Finding the missing proof

## Preliminary controls

Batch 1 passed five checks. Batch 2 passed seven compiler checks. Its standalone AnTT matrix retained eight outcomes and added two in R7, totaling five accepts, four contract rejections and one syntax rejection. Classification work addressed an inaccessible import, an unused import warning and a tactic refusal. These controls did not verify the later source contract.

## A controlled sequence of changes

|Record|What the harness supplied|Observed outcome|
|---|---|---|
|R020|Explicit postcondition, no proof module|Unanswered return goal|
|R021|Registered, goal-specific proof|Theorem and verdict passed|
|R022|Generic rules imported from core|Module lookup failed|
|R023|Generic rules from available native.List|Theorem and verdict passed|

R020. The preliminary control returned 7 without an explicit postcondition. Adding the requirement created an obligation. The generator copied app.rt into a fresh directory but supplied no matching proof declaration. The diagnostic showed the required equality and the actual value 7. The native theorem exit code was not captured.

R021. The operator added the suggested proof to proofs/Lib.antt and registered it with --antt. The declaration invoked grind_qf for the specific return goal. Both source and postcondition hashes stayed fixed. The theorem took 56.92 s and the verdict 33.90 s. This isolated application proof registration as the missing input for that run.

R022. The exported diagnostic identifies an unresolved Rattle.core import before proof search (exit 1, 60.70 s). The command loaded no core contracts. The dependency review also identified a missing dependency theorem for verdict [4, 5]. Full core automation remains untested.

## R023–R026 registration

```text
pub from native.List use lengths as default_tactic
```

This upstream example [6] made a resolvable ruleset available. The pinned dispatcher constructs a call that first tries grind_qf, then grind with the registered ruleset [3]. With no resolvable default it cannot build that call. The reports do not identify the successful branch in R023. No evidence establishes that list lemmas solved an integer equality. The one-line registration was reused unchanged across all four cases.


# 5   Results under the frozen contract

## Four outcomes from the same proof configuration

|Case|Body|Value|Theorem|Verdict|Exit|
|---|---|---|---|---|---|
|R023 A|7|7|Passed|Passed|7|
|R024 B|8|8|Return rejected|Skipped|—|
|R025 C|8 − 2|6|Return rejected|Skipped|—|
|R026 D|8 − 1|7|Passed|Passed|7|

Table 2. Each row represents one completed theorem invocation. Earlier cases were carried forward from saved receipts. Staging holds did not count as mathematical outcomes.

The original C and D fixtures returned 0 and 7. After A and B, the operator authorized arithmetic variants and recorded predictions before each run. The final C and D differ at byte 55 (counting from zero). Both fit u8. C failed only its return goal. B reported satisfied hypotheses and a false goal.

D passed the theorem and verdict (--fuel 0 --no-fallback) and exited 7. A and D have distinct theorem artifacts (109,206 and 109,543 bytes) but matching executable digests and sizes (78,968 bytes). The exporter compared the executable bytes directly. Equality was optional.

## Cost of an individual check

|Case|Theorem (s)|Verdict (s)|Peak group MiB|
|---|---|---|---|
|A|61.33|35.05|629.9|
|B|62.92|—|629.5|
|C|54.16|—|736.8|
|D|56.22|33.70|629.68|

Table 3. Theorem time totaled 234.63 s (mean 58.66 s, range 54.16–62.92 s). Theorem plus verdict took 96.38 s for A and 89.92 s for D. Each case ran once, excluding setup holds. Uncached refers to proof workflow only. OS page caching was uncontrolled.

> The one-byte change from 8 − 2 to 8 − 1 changed the result from 6 to 7. The contract and proof registration stayed fixed. This comparison concerns two constant expressions. It cannot establish how well verification generalizes.


# 6   Changes to the local runner

The BILLY runner supervised the experiments and collected evidence. The chronology below distinguishes changes to that runner from the proof configuration in Section 4. The counts refer to reported checks of different scope. Some tests reuse earlier paths, so the counts should not be summed as independent trials.

## Six infrastructure corrections

|Record|Failure mechanism|Correction and reported checks|
|---|---|---|
|R024-INFRA-01|A WSL session warning interrupted startup.|Wait up to 60 s for the user bus and original duplicate check. Live readiness took 14.43 s. Five checks passed.|
|R024-INFRA-02|Launcher still referenced the R023 workspace.|Bind both launchers to one staging receipt. Eight checks covered stale or conflicting references and other cases.|
|R025-INFRA-01|An old viewer blocked a new monitor pair.|Check run identity, terminal evidence, worker exit and process identity before graceful closure. Seven helper checks passed.|
|R026-INFRA-01|Completion record lacked the requested fixture field.|Read workspace identity from staging, component hashes from preflight and outcome from completion. Nine checks passed.|
|R026-INFRA-02|The CLI resolved the parent of the Logs directory.|Correct root selection. Test the actual entry point from different working directories. Eight CLI and seven helper checks passed.|
|R026-INFRA-03|A monitor ran before its output files were reserved.|Reserve both streams before launch and take an exclusive run claim. Six CLI scenarios passed. All 38 prior files retained their hashes.|

## What the failed attempts taught us

The viewer helper passed when tests supplied a correct directory. The installed command still selected the wrong one. This prompted a requirement to test the entry point used in the live workflow. Later, a reused output name left the effect of a monitor invocation uncertain. Both old viewers were subsequently absent. Their disappearance cannot establish which action closed them.

The project retained prior failures, stopped for review on unexpected outcomes and linked corrections to their preceding runs. The WSL warning’s underlying cause remains unknown. The readiness check establishes service availability at launch. It does not diagnose the original startup warning.


# 7   Interpretation and replication

## Limits on the claim

The evidence supports a local bootstrap fixed point and a four-case application experiment. A compiler can reproduce its own errors. The upstream project identifies trusted components, including the front end and AnTT, and explicitly limits what the bootstrap establishes [1, 2]. The project did not independently recheck the complete backend proof, qualify all standard-library contracts or test production integration.

All programs return constants. These cases test neither autonomous repair generation nor correctness across variable inputs. A useful follow-up would freeze one input-dependent specification and compare the verifier with exhaustive evaluation over a small integer domain.

## What a reviewer can reproduce today

1. Run `python3 check.py` from the extracted package. It verifies manifest coverage, the fixed contract, the one-byte edit, arithmetic, reported exit codes and timing summaries. It does not invoke Rattle.

2. The project compared 12 phase receipts, two rejection diagnostics, six infrastructure summaries and the Stage 4/5 inventories using compare_evidence.py. The 42 logic mappings and 1,759 file-hash records are in a restricted evidence archive. This check requires access to that archive.

3. For live replication, inspect the pinned upstream scripts in a disposable Linux workspace. The bootstrap clears stage directories. Obtain the compiler, image and dependency inputs separately. Resolve path aliases, isolate caches and preserve native streams. Require a return diagnostic for negatives. Only execute accepted programs after a successful verdict.

## Evidence still needed for full replication

The private export includes normalized commands, diagnostics and recorded hashes. It omits full dependencies, binaries, recovery archives and private telemetry. The offline check compares records without regenerating artifacts. The Stage 0 diff, R020 native exit and successful R023 tactic branch remain unknown.

## Identifiers • SHA-256 except the Git commit

```text
Git commit     3237c1496bb7566637d2bacf51c67d8c984d4e56
Compiler 4/5   f33002fbf311d44a0c1d4df229dbcbed5bdb06e401a992fb12f615fdc35747e0
Program A/D    068fe3199ed8306394534f03b8c4a6f3912d869410aabfbd876e09ec6679cbbf
```


# 8   Sources and review notes

## Primary sources at the pinned revision

The following links point to the inspected files at the pinned Git commit in Section 7. They document upstream design. Local results come from the project records below.

[1. Bootstrap schedule and trust boundary — bootstrap/README.md and bootstrap.sh](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/bootstrap/README.md) • [bootstrap.sh](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/bootstrap.sh)

[2. Trusted components and known limitations — docs/THREAT_MODEL.md](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/docs/THREAT_MODEL.md)

[3. Default tactic dispatch — compiler/proving/prover/src/generated/tactics.rt, lines 15–29](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/compiler/proving/prover/src/generated/tactics.rt#L15-L29)

[4. Dependency inputs and theorem construction — bazel/proofs.bzl, lines 208–291](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/bazel/proofs.bzl#L208-L291)

[5. Native contract reader — compiler/cli/rattle/src/proofs.rt, lines 231–284](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/compiler/cli/rattle/src/proofs.rt#L231-L284)

[6. Example ruleset registration — tests/prover/files/bounds.sh, lines 22–33](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/tests/prover/files/bounds.sh#L22-L33)

[7. Language and proof guide — docs/GUIDE.md](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/docs/GUIDE.md)

## Related work and terminology

[8. E. K. Smith, E. T. Barr, C. Le Goues and Y. Brun. Is the Cure Worse than the Disease? Overfitting in Automated Program Repair. ESEC/FSE 2015, pp. 532–543. DOI 10.1145/2786805.2786825.](https://doi.org/10.1145/2786805.2786825)

[9. Reproducible Builds project. Definitions. The stronger third-party criterion motivates our distinction between local agreement and independent replication.](https://reproducible-builds.org/docs/definition/)

## Project evidence

Project records R001–R026 supplied the chronology. The public package contains reconstructed fixtures and transcribed measurements. Native records remain private. See AUDIT.md for scope and limitations. The report has not undergone external peer review or independent live replication.



## License and attribution

© 2026 Jason Ramsamooj. Original text and data are licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Upstream examples retain their terms. Rattle excerpts © 2026 Anthropic PBC, Apache License 2.0. See the package notices.