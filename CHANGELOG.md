# Changelog

## 1.0.0
Fixes
- App could not start: `BreathingGuide._draw` overrode CustomTkinter's internal `CTkFrame._draw`.
- Webcam: current `mediapipe` has no `mp.solutions`; version pinned, clear error otherwise. Removed the
  conflicting `opencv-python` requirement.
- Absent signals (no mouse, fewer than 3 keystrokes) were encoded as 0 / 1.0 and read as Fatigued
  (sparse typing scored 94% Fatigued). They are now missing values, imputed neutrally.
- Calibration: additive, zero-clipped shift replaced by per-feature z-scoring on the user's own baseline;
  features never observed during calibration are left alone; calibration can no longer hang; baseline persists.
- A/B analysis no longer compares the model's own output. It compares NASA-TLX and SUS.
- Survey condition is taken from the locked study session, not from the toggle at the moment of saving.
- Control condition hides model readouts (treatment no longer leaks).
- Blink detection is time-based (not frame-count based) and ignores pending closures when the face is lost.
- Camera preview only rebuilds the image on a new frame; breathing guide can no longer run two loops.
- S3 upload sends the current session only (it used to upload every session ever recorded).
- Retrained model and labels persist across restarts; fusion model only trains on fusion labels.
- Explanation chart is labelled as per-sample.

Added
- Consent screen, data export, delete-all, versioned DB schema (legacy DB set aside, not mixed in).
- Study mode with counterbalanced condition assignment.
- Demo simulator (never logged), personal cross-validated accuracy after retraining.
- Unit tests, GUI smoke tests, CI, pinned optional requirements, LICENSE, `.gitignore`, docs, screenshots.
