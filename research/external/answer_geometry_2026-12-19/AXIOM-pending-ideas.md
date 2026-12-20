# AXIOM • Pending ideas

Working notes for Dimitar Vagalinski, 19 December 2026. Reconcile these with Claude’s next update before choosing a new experiment. These ideas have no assigned experiment number and do not change X11 or X12.

## New idea • Before the Ding

Dimitar’s observation from the Briggs–Rauscher reaction was the delay between invisible changes and an abrupt visible change. Could a system develop a useful internal structure while the answer we see stays wrong? The oscillation itself is secondary.

Two distinct timescales matter.

- **Across training.** On fixed, previously unseen questions, do internal relationships change before accuracy jumps? Track answer accuracy, the score gap between the top two choices, probability assigned to the correct choice, and what a simple fixed diagnostic can recover from hidden states. A smooth score crossing a decision threshold can create an abrupt visible flip.
- **Within one attempt.** When two attempts end at the same wrong answer, does their earlier path predict which is closer or what to change? Compare the final state alone with the direction and rate of change, reversals, and response to small perturbations. Include confident, stable mistakes.

The strongest test would forecast an upcoming improvement on fresh runs before it happens, using only information already available. Compare against the prediction from output scores and elapsed training alone. If a hidden signal adds useful information, test whether intervening on it helps more than matched changes elsewhere. Then test whether transferring the relationship reduces the cost of solving a different task.

## Already mentioned • Answer geometry lab

Claude has received the heads-up. Receipt of the actual [Answer_geometry_lab.zip](https://chatgpt.com/library?file_id=libfile_2a25bb264dc08191ab361c0bd546139e&account_id=personal) and independent review are unconfirmed.

The pilot’s most direct lead was that one hidden direction ordered the true answers of two problems with the same wrong guess correctly 67.3% of the time. The probability-weighted output scored 64.2% and the hidden direction in scrambled arithmetic scored 50.4%. This comparison was exploratory, with overlapping pairs and five initializations. It measured relative magnitude. Whether a signal can guide a useful correction is still open.

A fresh replication could test proximity to a solution, direction of a useful edit, and actual attempts saved as separate outcomes. Include the simple strategy of feeding predicted symbols back in, which solved both worlds in the pilot.

## Connections to revisit after the update

- **X12 and HRLR.** Does learning correspondences make the early signal appear sooner or carry over to unfamiliar representations? Check whether it survives changes in labels and beats an equally calibrated output-only predictor.
- **Tool use.** If a conventional transformation such as ICA already helps, can a learner recognize when to apply it, combine it with another tool, and learn when to stop using it? Compare against always using the strongest single tool, with costs counted.
- **Vagalinski conjecture.** Does the same measurable relationship preserve a useful next action across genuinely different tasks, including situations with several equally good actions? A shared visual pattern alone would be weak evidence.
