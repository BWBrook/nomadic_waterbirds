# Supplement: Fish-eating waterbirds are scarcer on Australian lakes in the first year after refilling

<div id="authors"></div>

## S1. Order of analysis

The order matters, because several choices followed earlier results. Each step is recorded with its date in the repository's decision log.

1. The project began as a general study of how waterbirds respond to water. Two AI systems from other companies reviewed that design and called for a narrower question. The question about recent history at similar current water was adopted then, with the predictions stated in the Introduction.
2. The first models compared refilled lakes with all other lakes and used satellite images for water history. Ducks appeared to favour refilled lakes. The comparison group included dry lakes, so it did not match the stated question.
3. With only wet lakes compared, the duck effect disappeared and a fish-eater deficit appeared.
4. Simulations showed that satellite error could create part of that deficit. We moved to the aerial observers' own record of water one year earlier. The deficit remained.
5. The volunteer-survey test was specified, published in the repository and then run.
6. One of its simulations showed that lasting differences between lakes could pass as an effect of refilling. The within-lake terms were added to the aerial model. The deficit remained.
7. The simulations of observer error and the checks on confirmed water and dispersal followed. The time-since-dry test was specified before it was run.

## S2. Replication rules and outcome

The plan (docs/prespec_cs_043.md) set three conditions for replication: an interval wholly below 1, an estimate below the lowest 5% of simulations with satellite error alone, and an estimate below 1 when the lake with most refilled surveys was left out. It set failure as an estimate of 1 or more, or an interval wholly above the aerial benchmark on the same scale ([0.44]{.C12}, [0.32]{.C12}–[0.60]{.C12}). Anything else was inconclusive.

| | Birdata | eBird |
|---|---|---|
| Surveys, refilled and long-wet | [191]{.C10} and [1,249]{.C10} | [806]{.C10} and [6,494]{.C10} |
| Odds ratio (95% interval) | [0.59]{.C10} ([0.43]{.C10}–[0.83]{.C10}) | [0.69]{.C10} ([0.46]{.C10}–[1.03]{.C10}) |
| Satellite-error threshold | [0.44]{.C10} | [0.62]{.C10} |
| Verdict | Inconclusive | Fails to replicate |

eBird failed narrowly: the lower end of its interval lay just above the benchmark. Ducks were seen more often on refilled lakes in both volunteer datasets. The aerial counts do not show this, and we treat it as a lead for later work.

## S3. Prediction for lakes and years left out

Gains are differences in log score per held-out row when refill history is added to a model of current water, for fish-eaters, without linear trends. Positive values mean better prediction. The models did not include the within-lake terms.

| Left out | Gain (95% interval) |
|---|---|
| Survey bands | [0.0020]{.C13} ([0.0005]{.C13} to [0.0036]{.C13}) |
| River regions | [0.0018]{.C13} ([0.0004]{.C13} to [0.0033]{.C13}) |
| Later years | [−0.0519]{.C13} ([−0.1138]{.C13} to [−0.0040]{.C13}) |
| Driest and wettest years | [0.0065]{.C13} ([−0.0267]{.C13} to [0.0324]{.C13}) |

## S4. Regional water

We expected birds to respond more steeply to local water when the surrounding region was dry. Across five bird groups and three distances, no interaction between regional water and either local water or refilling remained convincing after allowing for the number of tests (smallest adjusted p value [0.09]{.C14}).

## S5. How AI was used

Claude (Anthropic; Opus 5.5 and Opus 5.6) proposed and ran the analyses, wrote the code and drafted the text. Codex (OpenAI; Astra 6.3) and Gemini (Google; Neon) reviewed the design before the main models were fitted, and reviewed the draft. Their design reviews are kept verbatim in the repository. Barry W. Brook set the direction, required that all data be public, and endorsed the final question.
