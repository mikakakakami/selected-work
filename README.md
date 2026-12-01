# Selected research and projects

**Tingshuo Zhang** · Information and Computing Science · Beijing University of Posts and Telecommunications and Queen Mary University of London joint programme

I work on reliable distributed systems, applied machine learning, and research tooling. Each project page describes the problem, my contribution, and the evidence available for the work.

| Project | What I worked on | Evidence |
| --- | --- | --- |
| [Resilient consensus in vehicular networks](resilient-consensus.md) | Topology reconfiguration, exact graph certification, and simulation analysis as second author | Experiment tables, a results figure, and runnable Python examples |
| [ScholarMind V2.0](scholarmind.md) | Nine-stage research workflow and DeepResearch development | [Workflow walkthrough](scholarmind-demo.md) · [Source code](https://github.com/mikakakakami/ScholarMind-V2.0) |
| [Fashion-MNIST transfer learning](fashion-mnist.md) | Team benchmark of a custom residual CNN and pretrained classifiers | Final notebook results, validation protocol, and confusion matrix |
| [Bayesian modeling of CO₂ emissions](bayesian-co2.md) | MCMC diagnostics and posterior interpretation | Original results and a runnable Python companion |
| [Multimodal fraud prevention](fraud-prevention.md) | Warning-to-action flow, user guidance, and multimodal evaluation | 54-case evaluation design · [Source code](https://github.com/mikakakakami/anti-fraud-mobile-app) |

## Run the consensus examples

From the repository root, use Python 3.9 or later. Both examples use the standard library.

```bash
python3 consensus_results.py
python3 graph_robustness.py
```

The first script calculates success rates and Wilson intervals from the study's reported trial counts. The second checks the graph-robustness criterion on small synthetic graphs by enumeration.
