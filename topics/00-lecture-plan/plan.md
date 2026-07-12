# Mathematics for the Modern World
## Full Lecture Plan

---

## Course Philosophy

A nine-lecture course for general audiences with a high school mathematics background.
Each lecture is a self-contained chapter built around a real-world policy or social
problem. The goal is not mathematical fluency but mathematical literacy — the ability
to recognize these ideas in the world, ask the right questions, and use AI tools
intelligently to analyze real problems.

Every lecture follows the same arc:
1. Open with a motivating real-world question
2. Build intuition through examples and stories
3. Introduce the formal mathematical structure
4. Apply to real data via a Python demo notebook
5. Close with key takeaways and connections to other lectures

---

## Lecture 1 — Probability and Statistics
**Motivating Question:** When a poll says 35% of Germans will vote for the AfD,
what does that actually mean — and can we trust it?

**Application:** German Federal Election 2025 — vote share by district, polling
accuracy, and the relationship between education level and voting behavior.

**Secondary Application:** P-hacking demo using the same dataset — testing 20+
variables to show false positives emerge by chance.

**Topics:**
- Probability as a measure of uncertainty; ground truth vs. estimation
- Frequentist interpretation and the Law of Large Numbers
- Sampling bias and the danger of small samples
- Conditional probability: how information updates probability
- Bayes' Theorem in plain language
- Calibration: are our probability estimates actually right?
- Maximum likelihood estimation
- Maximum a posteriori estimation and the role of priors
- Hypothesis testing: p-values and statistical significance
- AB testing and experimental design
- Type I and Type II errors
- P-hacking and the multiple comparisons problem

**Data Sources:**
- Bundeswahlleiter 2025 district-level results
- Destatis socioeconomic data by district
- Pre-election polling data (Wahlrecht.de)

---

## Lecture 2 — Decision Theory
**Motivating Question:** You have 10 million vaccine doses and 80 million citizens.
Who gets vaccinated first — and how do you justify that choice mathematically?

**Application:** COVID-19 vaccination rollout — prioritizing age groups, comparing
strategies under uncertainty, and evaluating the AstraZeneca pause decision.

**Topics:**

*Distributions and Summary Statistics*
- Expected value and its limits
- Variance, standard deviation, and spread
- Cumulative distribution functions
- Box plots and visualization tools
- Jensen's Inequality: the mean of a function is not the function of the mean

*Optimization Framing*
- Objective functions: what are we maximizing or minimizing?
- Decision variables: what can we control?
- Constraints and the feasible set
- Framing a decision as: maximize f(x) subject to x in C

*Utility Theory*
- Preference representation
- Von Neumann-Morgenstern axioms
- Utility functions and marginal utility

*Expected Utility*
- Expected utility maximization
- Decision trees

*Risk*
- Risk aversion, risk neutrality, and risk seeking
- Concavity and convexity of utility functions
- Arrow-Pratt measure of risk aversion

*Value of Information*
- Expected value of perfect information (EVPI)
- Expected value of sample information (EVSI)
- Bayesian decision theory

*Trade-offs and Costs*
- Opportunity cost
- Pareto efficiency

*Robust Decision Making*
- Regret minimization
- Minimax decisions

*Sensitivity Analysis*
- One-way and multi-way sensitivity analysis
- Threshold analysis
- Tornado diagrams

**Data Sources:**
- Our World in Data COVID mortality by age
- Our World in Data vaccination rates by country
- Oxford COVID-19 Government Response Tracker
- WHO and EMA vaccine efficacy reports

---

## Lecture 3 — Game Theory
**Motivating Question:** Every country knows climate change will be catastrophic
if no one acts. Every country also knows cutting emissions is expensive.
So every country waits. Why — and is there a way out?

**Applications:**
- Climate negotiations as a multiplayer prisoner's dilemma
- Voting systems and strategic behavior
- Platform competition and winner-take-all markets

**Topics:**

*Game Setup*
- Players, strategies, and payoff matrices
- Simultaneous vs. sequential games
- Perfect vs. imperfect information

*Equilibrium*
- Nash equilibrium and best-response analysis
- Dominant strategies
- Multiple equilibria
- Pareto efficiency vs. Nash equilibrium

*The Prisoner's Dilemma*
- Prisoner's dilemma structure and the tragedy of the commons
- Collective action failures: arms races, overfishing, antibiotic resistance

*Repeated Games*
- Finite vs. infinite horizon games
- The Folk Theorem
- Tit-for-tat and reputation mechanisms
- Discount factors and the value of the future

*Mixed Strategies*
- Pure vs. mixed strategies
- Mixed strategy Nash equilibria
- Zero-sum games and the minimax theorem
- Inspection games

*Voting Systems*
- Sincere vs. strategic voting
- Plurality, Borda count, and Condorcet winner
- Arrow's Impossibility Theorem
- Duverger's Law

*Platform Competition*
- Network effects and coordination games
- Tipping points and winner-take-all dynamics
- Switching costs and lock-in

*Bridge to Mechanism Design*
- The limits of game theory: it describes what will happen
- The mechanism design question: can we design better games?

**Data Sources:**
- Our World in Data CO2 emissions by country
- Climate Action Tracker compliance data
- Bundeswahlleiter 2025 and post-election preference surveys
- Our World in Data social media platform user data

---

## Lecture 4 — Mechanism Design
**Motivating Question:** How do you design a tax system, a voting rule, or a carbon
market so that when everyone acts in their own self-interest, the collective outcome
is good?

**Applications:**
- Auctions: carbon permit markets (EU ETS) and the Vickrey auction
- Voting system design: approval voting and quadratic voting
- Tax system design: optimal income taxation and the Laffer curve

**Topics:**

*The Mechanism Design Problem*
- Social choice and private information
- The revelation problem: getting agents to report truthfully
- Mechanisms as rules mapping reports to outcomes

*Incentive Compatibility*
- Dominant strategy incentive compatibility (DSIC)
- Bayesian incentive compatibility
- Why incentive compatibility is the core design requirement

*The Revelation Principle*
- Direct vs. indirect mechanisms
- The Revelation Principle: no loss of generality from direct mechanisms

*Truthful Mechanisms — Auctions*
- The four classic auction formats: English, Dutch, first-price, second-price
- Why the Vickrey auction is truthful: the dominance argument
- Revenue equivalence theorem
- The winner's curse in common-value auctions
- VCG mechanism for multiple goods

*Budget Balance*
- Weak vs. strong budget balance
- Myerson-Satterthwaite impossibility: efficiency, IC, and budget balance
  cannot all be achieved simultaneously
- Information rents: the cost of truthful revelation

*Optimal Mechanism Design*
- Myerson's optimal auction and virtual valuations
- Reserve prices and deliberate inefficiency
- Social welfare maximization vs. revenue maximization

*Voting Mechanism Design*
- Gibbard-Satterthwaite theorem: no non-trivial voting rule is
  strategy-proof with three or more candidates
- Approval voting and quadratic voting as partial solutions

*Tax System Design*
- Optimal income taxation (Mirrlees framework)
- The Laffer curve: revenue as a function of tax rate
- Deadweight loss and efficiency cost of taxation
- Carbon tax vs. cap-and-trade as competing mechanisms

**Data Sources:**
- EU ETS carbon permit auction prices (EEX)
- OECD marginal tax rate data by country
- German election preference data (reused from Lecture 3)

---

## Lecture 5 — Networks
**Motivating Question:** Why did COVID spread explosively in northern Italy in
February 2020 while barely moving elsewhere in Europe at the same moment?

**Applications:**
- Social networks: community structure, polarization, and misinformation spread
- Financial networks: interbank contagion and systemic risk
- COVID contact networks and mobility-based policy
- Brief: air transport and infrastructure network resilience

**Topics:**

*Network Basics*
- Nodes, edges, directed and weighted networks
- Adjacency matrix representation
- Network density

*Network Metrics*
- Degree and degree distribution
- Average path length and diameter
- Clustering coefficient
- Centrality: degree, betweenness, eigenvector, closeness

*Network Structures*
- Random networks (Erdős-Rényi)
- Small-world networks (Watts-Strogatz): high clustering, short paths
- Scale-free networks (Barabási-Albert): power-law degree distribution,
  preferential attachment
- Core-periphery structure
- Community structure and modularity

*Spreading Processes*
- The SIR epidemic model: susceptible, infected, recovered
- Basic reproduction number R₀
- Herd immunity threshold
- How network structure changes R₀
- Network-adjusted vaccination: targeted vs. random strategies
- Threshold models for information and behavior spread
- Cascade failures

*Social Networks*
- Homophily: like connects to like
- Echo chambers and filter bubbles
- Opinion dynamics (DeGroot model)
- Polarization as a network phenomenon
- Misinformation and hub amplification

*Financial Networks*
- Counterparty risk and financial contagion
- Fire-sale contagion
- Systemic importance and too-interconnected-to-fail
- The diversification paradox

*COVID as a Network Policy Problem*
- Mobility data and contact network structure
- How lockdowns changed network topology
- Contact tracing as network surgery
- Heterogeneous mixing by age group

**Data Sources:**
- Stanford SNAP social network datasets
- Google COVID-19 Community Mobility Reports
- Our World in Data R_eff estimates
- Oxford COVID-19 Government Response Tracker
- OpenFlights airport and route data

---

## Lecture 6 — Complex Systems
**Motivating Question:** Scientists have understood the physics of climate change
for fifty years. Why does the system keep producing surprises — and why is it
so hard to govern?

**Application:** Climate feedbacks, tipping points, and irreversibility as a
complex system; energy technology adoption as an emergence phenomenon.

**Topics:**

*Emergence and Non-Equilibrium Dynamics*
- Emergence: the whole is qualitatively different from the sum of its parts
- Equilibrium vs. non-equilibrium systems
- Dissipative structures: self-organized patterns maintained by energy flow
- The atmosphere as a dissipative structure

*Feedback Loops*
- Positive (amplifying) feedback: examples and dynamics
- Negative (stabilizing) feedback: examples and dynamics
- Causal loop diagrams
- Delays and oscillations
- Nonlinear feedback
- Climate feedbacks: ice-albedo, water vapor, permafrost-methane,
  Planck response, cloud feedbacks
- Equilibrium climate sensitivity (ECS) and the feedback factor

*Tipping Points and Bifurcations*
- Stable vs. unstable equilibria: the marble-in-a-bowl analogy
- Bifurcation theory: qualitative change as parameters change
- Saddle-node bifurcation (fold catastrophe)
- Bifurcation diagrams: stable and unstable branches
- IPCC tipping points: West Antarctic Ice Sheet, Greenland, Amazon,
  AMOC, permafrost

*Hysteresis and Path Dependence*
- Hysteresis: history-dependent system behavior
- The hysteresis loop: forward and return paths differ
- Path dependence in technology and institutions
- Irreversibility and the cost of overshoot
- Policy implications of irreversibility: the precautionary argument

*Critical Slowing Down*
- Resilience as return rate
- Critical slowing down near bifurcations
- Statistical signatures: increasing variance and autocorrelation
- Early warning signals in Arctic sea ice data
- Limits of early warning: false positives and detection lag

*Agent-Based Models*
- Agents, states, rules, and environment
- Conway's Game of Life as minimal emergence
- Schelling's segregation model: segregation without preferences for it
- Climate models as agent-based models
- Energy technology adoption as an ABM with network effects

*Power Laws and Extreme Events*
- Power law distributions: P(X > x) ~ x^(-α)
- Self-organized criticality
- Fat tails vs. Gaussian tails: why extremes matter more than intuition suggests
- How mean shifts change tail probabilities
- Cascading failures as the mechanism behind power laws

*Resilience and Adaptation*
- Engineering resilience: return rate after disturbance
- Ecological resilience: size of basin of attraction
- Sources of resilience: diversity, redundancy, modularity
- Sources of fragility: monoculture, tight coupling, efficiency optimization
- Panarchy and adaptive cycles
- Mitigation vs. adaptation as a resilience choice

**Data Sources:**
- NOAA Mauna Loa CO2 record
- NASA GISTEMP global temperature anomalies
- NSIDC Arctic sea ice extent (September minimum)
- European Climate Assessment extreme temperature data
- IPCC AR6 tipping point assessments

---

## Lecture 7 — Artificial Intelligence and Trustworthy AI
**Motivating Question:** When an AI system decides whether you get a loan, a job,
or a medical diagnosis — how do you know whether to trust it?

**Application:** AI in high-stakes decisions — what AI is, how it learns,
and the mathematics of trustworthiness: robustness, calibration, fairness,
and interpretability.

**Topics:** *(to be finalized in design session)*
- What AI is: optimization over a loss function
- Supervised learning and generalization
- Overfitting and the bias-variance tradeoff
- Uncertainty quantification in AI predictions
- Calibration of AI systems (connection to Lecture 1)
- Adversarial robustness
- Fairness definitions and their mathematical incompatibilities
- Interpretability: feature importance and SHAP values
- Reinforcement learning and reward specification
- AI alignment as a mechanism design problem (connection to Lecture 4)

---

## Lecture 8 — Ethics of Technology
**Motivating Question:** When an algorithm shapes who gets a loan, who goes to
prison, who sees which news, and who gets which medical treatment — who is
responsible, and how do we decide what is fair?

**Application:** Algorithmic fairness in criminal justice and hiring;
social media and democratic discourse; AI governance.

**Topics:** *(to be finalized in design session)*
- Formal fairness definitions: demographic parity, equalized odds,
  individual fairness, counterfactual fairness
- Mathematical incompatibility of fairness criteria
- Causality vs. correlation in fairness analysis
- Arrow's Impossibility Theorem revisited (connection to Lecture 3)
- Social welfare functions and preference aggregation
- The limits of optimization for normative goals
- Measurement theory: the problem of quantifying values
- Risk scores and distributional effects

---

## Lecture 9 — Optimization
**Motivating Question:** How do companies route delivery trucks, how does your
phone find the fastest path, and how do governments allocate scarce resources —
and what are the limits of these methods?

**Application:** Supply chain logistics, urban mobility, resource allocation
under constraints, and gradient descent as the engine of AI.

**Topics:** *(to be finalized in design session)*
- Objective functions and feasible sets
- Unconstrained optimization: gradients and first-order conditions
- Constrained optimization: Lagrange multipliers
- Linear programming and the simplex method
- Integer programming and combinatorial optimization
- Convexity and why it matters
- Gradient descent as the engine of machine learning
- Multi-objective optimization and Pareto frontiers (connection to Lecture 2)
- Computational complexity: why some problems are easy and others are hard
- Heuristics and approximation algorithms

---

## Cross-Lecture Connections

| Theme | Lectures |
|---|---|
| Probability and uncertainty | 1, 2, 3, 6, 7 |
| Optimization and objective functions | 2, 4, 7, 9 |
| Utility and values | 2, 4, 7, 8 |
| Nash equilibrium and incentives | 3, 4, 7 |
| Bayesian reasoning | 1, 2, 5 |
| Networks and cascades | 5, 6 |
| Power laws and fat tails | 1, 5, 6 |
| Tipping points and irreversibility | 3, 6, 8 |
| Fairness and aggregation impossibility | 3, 4, 8 |
| AI as a system | 6, 7, 8, 9 |

---

## What Students Will Be Able to Do

1. Read a statistical claim and evaluate whether it is trustworthy
2. Frame a policy decision as a formal optimization problem with objectives,
   uncertainties, and constraints
3. Recognize prisoner's dilemma and collective action structures in real policy
4. Evaluate whether an institution is well-designed given its goals
5. Analyze how network structure affects spreading dynamics
6. Identify feedback loops, tipping points, and early warning signals in
   complex systems
7. Ask an AI to perform quantitative analysis and critically evaluate the result
8. Articulate the mathematical basis of fairness claims and understand
   why they sometimes conflict