# Victor Reader Stream 2 TTS

Version 0.4.0, by Johnathon Wilcox.

Prototype NVDA add-on inspired by the second-generation Victor Reader Stream,
which arrived loaded with Heather and Ryan voices. Only the device voice
itself will be included, not reviewers.

## Commands

- **NVDA+Alt+H** — Heather
- **NVDA+Alt+Y** — Ryan
- **NVDA+Alt+N** — Sharon
- **NVDA+Alt+D** — Stream 2 demonstration voice (name not confirmed in video)
- **NVDA+Alt+W** — Stream 2 welcome voice
- **NVDA+Alt+0** — stop

Sharon sample added from Johnathon's video; Heather and Ryan samples pending. This is not a full synthesizer yet.
Goal: NVDA synthesizer driver selectable with Ctrl+Insert+S, each voice
separate, device voice only even if some words are missing.

## Credits

Built with Muse from Meta (Angie), working with Johnathon Wilcox.
GitHub collaboration has been requested; GitHub Copilot had not been used
to build this add-on as of version 0.4.0.

## Python compatibility

Compatible with current Python version used by NVDA 2026 and later: Python 3.13, 64-bit. Pure Python, no native DLLs; compatible with both 64-bit NVDA 2026+ (Python 3.13) and older 32-bit NVDA, subject to API/testing.

