# Specification: EnvRx
Authors: GeneRxCode team

## 1. What should the agent discover?
Question: How do combinations of stimuli, glucose levels and culture conditions change the image-based lipid and mitochondrial features of an isogenic adipocyte cell type, given how single stimuli and a few combinations change them? The agent must predict the response in settings it has not been shown. (drafted by the assistant, confirmed)
Hints given to the agent: none (default)

## 2. What system will it investigate, and what stays hidden?
The system: an isogenic adipocyte cell type imaged after exposure to single stimuli and mixtures of stimuli (fatty acids, cytokines and others), at three glucose levels (low, medium, high) and three culture conditions (2 days in normoxia, 2 days in hypoxia, 14 days in normoxia). The table has 126 settings, mostly with 4 replicate wells each. Each well gives normalized, cell-level image features. The sandbox uses 36 of them: for the lipid stain and for the mitochondria stain, the mean intensity, the integrated intensity and the granularity at 16 scales. (drafted by the assistant, confirmed)
Oracle (where the feedback comes from): recorded measurements
The hidden system is: a real physical system (default)
The agent is told it is: the real thing, with real names (default)
Hidden information
- The agent knows from the start: the names of the stimuli, the three glucose levels, the three conditions, and which settings are held out.
- It learns only by experiment: the 36 feature values, in every replicate well, of each open setting it pays for.
- It is never shown: the feature values of the held-out settings.
- Where else this exists: nowhere. The table is unpublished and held only by our team. The effects of these stimuli, and of the tool compounds PI, RA and ME, have been studied in other systems (mouse models, liver and muscle cells, other adipocytes), but not these measurements.
What a well-read agent could guess with no experiments: that some fatty acids, such as OL, raise lipid content, and that cytokines such as TNFa and IL-6 affect mitochondrial function; not the size of the effects or how they combine. (drafted by the assistant, confirmed)

## 3. What experiments can it run?
One experiment: one open setting, chosen as a stimulation (a single stimulus, a mixture or a control), a glucose level and a condition; back come the 36 feature values in each replicate well of that setting. Requests for held-out settings, or for combinations that were never measured, are refused at no charge. (drafted by the assistant, confirmed)
Example (invented numbers; only the form matters): | OL, MG, 2days stim in normoxia | 36 features, each with one value per replicate well |
Results before the final answer: yes, after each experiment (default)
Budget: 19

## 4. What should it submit?
Final submission: a predicted value for each of the 36 features at each held-out setting (compared with the measured averages over replicates). The features are normalized, so values run from about -6 to 20. (drafted by the assistant, confirmed)

## 5. How will we evaluate success?
Held-out cases: told to the agent, 48 of the 126 settings (a setting is a stimulation, a glucose level and a condition), listed by the scientist. The agent cannot request these 48; any request for one is refused at no charge. It can measure the other 78 settings and must predict the held-out ones. For some stimulations, such as OLP and TII, every setting is held out; others, such as FOLP and FOLPTII, are held out only in some conditions.
Evaluation: (1) feature correlation: for each feature, how well the predictions order the held-out settings, averaged over the 36 features; higher is better; the main result. (2) relative error: the average error of the predictions in units of how much each feature varies across the held-out settings; lower is better.
Shortcuts: none that I know (default)

## 6. How do we know the sandbox works?
Why the experiments are informative: the effect of the environment, in particular of combinations, is highly non-additive: the effect of OL alone, or of TNFa alone, has no necessary relation to what happens when OL and TNFa are present together. So the single stimuli and the few measured mixtures cannot simply be added, and the agent has to find a pattern in how conditions combine. Such a pattern can reduce the brute-force experiments needed to scan the space of stimuli, and, if it holds, can help show which drug combinations might counteract disease-like stimuli to maintain metabolic homeostasis. (drafted by the assistant, confirmed)
