# CogniAdapt

A desktop app that estimates how strained you are while you work, from how you type and move the mouse
(and optionally from your webcam), and changes its own interface in response: larger text, a breathing
guide, a micro-break prompt. It also ships the tools to test whether that adaptation helps: an
adaptive ON/OFF condition, NASA-TLX and SUS questionnaires, and a counterbalanced study mode.

| Focused | Overloaded | Fatigued |
|---|---|---|
| ![focused](docs/screenshots/live_focused.png) | ![overloaded](docs/screenshots/live_overloaded.png) | ![fatigued](docs/screenshots/live_fatigued.png) |

*Screenshots use the built-in demo simulator (synthetic input), not a real person's data.*

![workspace](docs/screenshots/workspace_overloaded.png)

## What it does
- **Sensing.** Typing rhythm, error-correction rate, mouse speed and direction changes, idle time. Optional
  webcam features (MediaPipe FaceMesh): blink rate, PERCLOS, eye openness, head movement.
- **Model.** Random Forest over three states (Focused, Overloaded, Fatigued). Signals that cannot be
  measured in the current window are treated as missing, not as zero.
- **Personalisation.** 30 s baseline calibration (per-feature z-scoring against your own normal), self-report
  buttons, retraining on your labels with cross-validated accuracy on your own data.
- **Explainability.** Per-sample occlusion chart showing which signals pushed the strain estimate up or down.
- **Adaptation policy.** EMA smoothing plus hysteresis, so the interface does not flicker.
- **Evaluation.** Study mode with locked, counterbalanced conditions; control condition hides the readouts;
  NASA-TLX and SUS are stored against the session's condition. See [docs/STUDY_PROTOCOL.md](docs/STUDY_PROTOCOL.md).
- **Privacy.** Timing only, no typed text, no camera frames, consent screen, export and delete-all.
  See [docs/PRIVACY_AND_ETHICS.md](docs/PRIVACY_AND_ETHICS.md).
- **Data.** SQLite, CSV export, optional Hive-style partitioned S3 upload (`dt=YYYY-MM-DD/session=...`).

## Install and run
Python 3.10 to 3.12.

```bash
pip install -r requirements.txt          # keyboard + mouse sensing
pip install -r requirements-vision.txt   # optional: webcam (pins mediapipe 0.10.21)
pip install -r requirements-aws.txt      # optional: S3 upload
python main.py
```
Linux needs Tk (`sudo apt install python3-tk`). Use `python main.py --home ./data/P01` to keep data
in a specific folder, for example one per study participant.

### Quick demo (30 seconds)
1. Run the app, accept the consent screen.
2. Sidebar, *Demo simulator*: pick **Overloaded**. After a few seconds the state turns red, the text grows
   and the breathing guide starts (Workspace tab). Pick **Fatigued** to see the micro-break prompt.
3. Switch the simulator **Off**, calibrate, type for a while, press the coloured self-report buttons
   when you notice a state, then **Retrain on my data**.

## Tests
```bash
pip install -r requirements-dev.txt
pytest                      # unit tests; GUI smoke tests run when a display is available
xvfb-run -a pytest          # headless Linux / CI
```

## Layout
```
main.py
cogniadapt/
  config.py      states, features, priors
  features.py    keyboard/mouse features (missing = NaN)
  vision.py      FaceSignalProcessor (testable) + webcam thread
  model.py       synthetic bootstrap, calibration, explanation, retraining
  adaptive.py    smoothing + hysteresis policy
  surveys.py     SUS and NASA-TLX scoring
  storage.py     SQLite, sessions, counterbalancing, export, S3, erasure
  app.py         GUI
tests/           unit + GUI smoke tests
docs/            privacy/ethics, study protocol, screenshots
```

## Honest limitations
- The shipped model is bootstrapped from **synthetic, literature-inspired priors**. The accuracy the app
  shows is on synthetic hold-out data and says nothing about real people. Real validity needs calibration,
  self-reports and a user study.
- Blink, PERCLOS and head-pose features are proxies and depend on lighting and camera angle. Mouse speed
  depends on screen resolution and DPI.
- Webcam capture has been tested only up to the MediaPipe call (no camera in the test environment); the
  signal processing is unit-tested with synthetic landmarks.
- Cross-validated accuracy on your own labels is only reported when each class has at least 3 labels, and
  small label sets give noisy estimates.
- Not a medical or diagnostic tool.

## Roadmap
Sequence model over feature windows, SHAP, per-participant model export, Streamlit/AWS dashboard
(Kinesis, S3, Athena), a real pilot study (5 to 10 participants) with results added here.

MIT licence. Changelog in [CHANGELOG.md](CHANGELOG.md).
