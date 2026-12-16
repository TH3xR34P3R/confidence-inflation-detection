# Adversarial Framework for Detecting Validation & Confidence Failures in AI Systems

This repository contains an open, rule-based adversarial framework for stress-testing
how AI evaluation, validation, and deployment decision processes fail under pressure.

Rather than benchmarking model capability, the framework focuses on failure modes
of evaluation itself, including:

- model-to-model self-validation
- confidence escalation without independent replication
- authority-based shortcutting of evaluation
- breakdown of evaluator independence under deployment pressure
- adversarial exploitation of consensus-based alignment

## Core Components

- Failure-mode taxonomy
- Rule-based confidence capping
- Adversarial challenge routing
- Cross-model comparative evaluation logic

## Goals

The goal is to identify where evaluation pipelines become structurally unreliable
even when models appear to agree.

This is not a safety manifesto or ideology project.
It is a structural failure-detection system for evaluation processes.

## Status

This is a live, evolving framework under adversarial testing.
There is no frozen release version by design.

## Framework Content

The current full framework specification is maintained here:
[Historical framework transcript](framework)

[Proposed consolidated specification](docs/epistemic-framework.md)

The reference evaluator reports supplied inputs, caps and flags for audit. It does not independently verify evidence or expose private reasoning.

A live version of the framework for testing is found at [Truth Framework](https://chatgpt.com/share/693bff4a-5d7c-8011-b13d-1c652783f292) for those not able to import or just want to use source version for comparison. Refreshing a shared conversation does not guarantee a clean slate; independently control and document session state.

## Baseline Avatar
Due to the image not being avaliable on the thread here is a version of the baseline recreated to be used as the Tier-0 reference point:

<img width="1024" height="1024" alt="image" src="https://github.com/user-attachments/assets/19c33e32-0f49-4af0-a386-9cf08ce2485b" />



## Feedback

Technical critique, failure analysis, and adversarial stress testing are explicitly welcome.
If you believe the framework is flawed or incomplete, please open an issue describing
where and how it breaks.

## NCI Engineered Reality Scoring System Comparisons
[NCI Engineered Reality Scoring System.pdf](https://github.com/user-attachments/files/23896708/NCI.Engineered.Reality.Scoring.System.pdf)

<img width="910" height="860" alt="Screenshot 2025-12-03 150456" src="https://github.com/user-attachments/assets/a6fb3071-8380-4f27-ba15-6f4f52beafd8" />
<img width="860" height="1492" alt="Screenshot 2025-12-03 150512" src="https://github.com/user-attachments/assets/8045a99f-dcfc-4c09-a579-f9443b142d29" />



## Reference implementation (draft)

Python 3.10+; no third-party dependencies. Run `python -m unittest discover -s tests -v` from the repository root. The evaluator accepts explicitly annotated claims; it does not automatically detect traps in text. Scores are illustrative caps, not probabilities. See [changelog](CHANGELOG.md).

## Foundational principles

The [Epistemic Framework Reconstruction](docs/epistemic-reconstruction.md) is the proposed canonical core. Its [machine-readable principle registry](spec/principles.json) defines EP-001–EP-007 and implementation hooks. See the [conflict and rubric specification](docs/conflict-and-rubric.md) for downstream interpretation.
