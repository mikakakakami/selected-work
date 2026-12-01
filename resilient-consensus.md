# Resilient consensus in vehicular networks

**Research collaboration · May–June 2026 · Second author**

Vehicles exchanging state estimates over wireless links need to reach agreement as communication links change. Our study examined how to construct a topology that supports a fault-tolerant consensus rule and how to verify that topology before accepting it.

## My contribution

I helped develop and evaluate V-GSR, a graph reconstruction method that considers link quality when ranking candidate connections. I used mixed-integer linear programming to check whether proposed topologies reached the required exact robustness threshold. I also evaluated the reconstructed networks in simulation and compared their results with a random-graph baseline and standard graph spectral reconfiguration (GSR).

## How the method fits together

1. **Select candidate links.** A quality-weighted graph Laplacian gives preference to links that improve connectivity after accounting for link quality.
2. **Certify the topology.** An exact graph-robustness check determines whether the candidate meets the sufficient topological condition for the design fault budget.
3. **Evaluate consensus.** The simulation uses weighted mean-subsequence reduced (W-MSR) updates and compares how often the normal nodes reach the study's agreement criterion.

## What the evaluation showed

Both reconfiguration methods increased exact robustness from 4 to 7 in the 20-node topology. At the same 135-edge budget, V-GSR had higher quality-weighted algebraic connectivity, while standard GSR had higher unweighted algebraic connectivity. The two measurements show how incorporating link quality changed the links selected.

| Topology | Edges | Exact robustness | Unweighted algebraic connectivity | Quality-weighted algebraic connectivity |
| --- | ---: | ---: | ---: | ---: |
| Erdős–Rényi baseline | 100 | 4 | 3.701 | 2.309 |
| Standard GSR | 135 | 7 | 11.528 | 7.255 |
| V-GSR | 135 | 7 | 10.921 | 7.528 |

Robustness 7 meets the sufficient topological condition for three faulty nodes under the study's synchronous, reliable communication assumptions. The team also tested six faulty nodes over 60 simulation trials per topology. This empirical stress test exceeds the certified fault budget.

| Topology | Successful trials | Success rate | 95% Wilson interval |
| --- | ---: | ---: | ---: |
| Erdős–Rényi baseline | 11/60 | 18.3% | 10.6–29.9% |
| Standard GSR | 60/60 | 100.0% | 94.0–100.0% |
| V-GSR | 59/60 | 98.3% | 91.1–99.7% |

![Success rates and 95% Wilson intervals for the six-fault simulation](consensus-stress-test.svg)

The simulations show a large improvement over the unmodified baseline for both reconstruction methods. Standard GSR had one more successful run than V-GSR in this setting.

## Inspect the results

- [Trial summary script](consensus_results.py) calculates rates and intervals from the three reported counts.
- [Graph robustness example](graph_robustness.py) checks three illustrative graphs. For any two disjoint, nonempty vertex sets, at least one must contain a vertex with at least r neighbors outside its own set. The example enumerates vertex sets, while the study's topology check used mixed-integer linear programming.

## Citation

Yibo Liu, Tingshuo Zhang, Shukai Zhang, Jinshen He, and Hongda Gao. *Byzantine-Resilient Secure Cooperative Control for Heterogeneous Networks in Space-Air-Ground Integrated Environments*. Journal of Beijing University of Posts and Telecommunications. Identifier printed on the manuscript: 10.13190/j.jbupt.2026-076. The topology results and stress test are from Tables 1 and 2.
