# AXIOM · The answer dimension

An independent exploratory pilot for Dimitar Vagalinski. These are synthetic arithmetic tasks, separate from X11 and X12. No external timestamp, independent review or novelty claim. The design in PLAN.md preceded the first training run. The analyses in posthoc.py and wrong_only.py were motivated by the results. This package preserves both stages.

## Reproduce

Use Python 3.12 with NumPy 2.3.5 and SciPy 1.17.0. The optional figure uses Matplotlib 3.10.8. From a copy of this folder run the following commands in order. They replace the generated files in that copy.

    python experiment.py
    python posthoc.py
    python wrong_only.py
    python chart.py

The first program checks 16 finite differences of the backpropagation gradient, trains ten models and exports a CSV and seed 0 checkpoints in run.json. The second retrains, verifies the base metrics to within 1e-6 and builds the offline HTML from viewer.template. BLAS and library changes may alter training. The third repeats the training and tests the final models on errors. Open Answer_geometry.html locally to inspect a model. The browser uses the saved seed 0 weights rounded to ten decimal places for example paths. All summary scores use the Python results. The default arithmetic example illustrates drift and was picked after seeing predictions.

## Design

Let h start at the learned input embedding of the first symbol. Each move replaces h by tanh(h W + U[move]). A separate linear output map h V scores each of 21 answers. Entries of E, U, W and V start random. The IDs do not enter as numerical inputs. All networks use full-batch Adam with learning rate 0.015, 900 updates, no curriculum. There are 114 legal starting symbol and move pairs. Training enumerates 640 legal two-move paths. A one-move prefix repeats once per legal continuation. All moves keep the true answer in 0 to 20. The scrambled table permutes the valid outputs of each move, keeping the same legal inputs and the same output sets. It changes the algebra and neighborhoods together. It is a single control world, not an ensemble of possible worlds.

The two worlds use the same five initializations. Each world uses one fixed panel of 2,100 six-move paths and a separate eight-move panel. Each final symbol occurs 100 times. Paths are sampled backwards with replacement. Uniformly picking among incoming edges does not sample all possible paths uniformly. The five runs share these questions. No claim of 10,500 independent trials or independent pairs is warranted. A lookup table with sequential application would solve both worlds exactly.

## Findings

- Arithmetic single-step center distances correlate with answer distance even before training (mean Spearman 0.713, rising to 0.977). Nearby correct answers share input neighborhoods. Averages grouped by answer can produce a misleadingly good result. The scrambled trained value is 0.157.
- On six moves the continuous state gives 17.59% accuracy, snapping to the nearest stored answer center between moves gives 61.87%, and reading back the predicted token gives 100%. On the scrambled control those values are 5.23%, 9.00% and 100%. On eight arithmetic moves they are 14.18%, 53.29% and 100%. All models became exact at one and two steps. Token feedback then succeeds by induction. Both interventions were supplied externally.
- Conditioning on the 8,653 wrong six-move arithmetic responses across seeds, the next output score repairs 17.32% and the next available hidden center repairs 18.34%. That small difference is descriptive. A binary rejection is the only information supplied during retries.

## Exploratory follow-ups

- To avoid grouping by target, fit PCA to all individual one-move states. An axis here is one weighted sum of 48 unit activations. Its sign is chosen using single-move labels only. PC1 rank alignment uses the mean absolute correlation across initializations. Arithmetic changes from 0.100 to 0.963. Scrambled rules end at 0.158. The arithmetic axis accounts for 27.7% of state variance. Its mean signed rank correlation with the six-move answer is 0.879. The single-state distance diagnostic excludes pairs with identical starts or moves and ends at 0.826 in arithmetic versus 0.136 scrambled.
- Dropping the component along PC1 while preserving the mean changes final one-move accuracy to 90.88%. Dropping one random direction gives 99.99% averaged over 100 random directions per seed. PC1 removes much more variance, so this is a weak intervention comparison. It does not establish a uniquely causal circuit.
- Among wrong six-move predictions, PC1 rank correlation with the correct answer averages 0.857. Even the wrong predicted symbol correlates at 0.808. To make the test harder, group mistakes by identical top prediction, exclude tied truths and ask which correct answer is larger for each pair. The axis gets 67.34% in arithmetic and 50.41% scrambled. A comparison using the probability-weighted mean output gets 64.20% and 51.49%. The proxy is allowed numeric order at evaluation. Each seed has equal weight. The pairs overlap heavily. This is about relative magnitude, not a calibrated estimate of correctness or how many edits will repair the mistake.
- Repeating the same training is a reproducibility check only. A next experiment should freeze the axis-selection and error tests before fresh runs on new sizes, fresh tables and unseen transitions. Compare to an output-only probe with the same calibration budget. Blindly test whether it saves verified attempts. Success on these arithmetic paths alone says nothing definitive about cross-domain transfer.

The included viewer is a visualization, not used to compute the results.
