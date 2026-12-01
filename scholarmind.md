# ScholarMind V2.0

**Team software project · April–June 2026 · Workflow designer and DeepResearch developer**

ScholarMind supports a research run from literature review through experiments and manuscript review. Desktop and mobile clients share the state and outputs of the run. I designed the nine-stage workflow and built DeepResearch, which retrieves literature, compares the evidence, and turns open questions into candidate research ideas.

## Design decisions

**Screen ideas before execution.** I traced repeated model calls to underspecified ideas advancing directly into experiments. I moved the comparison and scoring of competing proposals ahead of code generation so researchers could review the question and rationale before committing resources to execution.

**Keep intermediate work attached to the run.** I built a shared record of sources, task state, generated code, logs, and results. Those artifacts provide context for reviewing past decisions and a starting point for resuming the run after an interruption.

The diagram shows the decision I redesigned and its downstream dependencies.

```mermaid
flowchart TD
    Literature[Retrieve and compare papers] --> Gaps[Identify research gaps]
    Gaps --> Ideas[Generate and score proposals]
    Ideas --> Review{Proceed with an idea?}
    Review -->|Revise| Gaps
    Review -->|Proceed| Plan[Generate code and design experiment]
    Plan --> Run[Run experiment and inspect results]
    Run --> Paper[Draft and review manuscript]
```

## Example scenario

A researcher selects a proposal after reviewing the literature and starts an experiment. If the run is interrupted, the saved proposal, code, and logs show what was planned and which intermediate outputs are already available. The researcher can resume from those artifacts and review the sources that informed the proposal.

[Read the worked workflow walkthrough](scholarmind-demo.md) to see proposal screening, experiment planning, and how a pending step can resume after interruption.
