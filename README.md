# Victor Reader TTS for NVDA

By Johnathon Wilcox.

A separate prototype NVDA add-on inspired by the first-generation Victor
Reader Stream, with Samantha, Tom, and Daniel Vocalizer voice samples and
Blair, the human narrator of the old Stream's recorded prompts.

Commands: NVDA+Alt+1 Samantha, NVDA+Alt+2 Tom, NVDA+Alt+3 Blair, NVDA+Alt+4 Daniel,
NVDA+Alt+0 stop.

This prototype plays samples; it is not a synthesizer yet. A real
synthesizer needs a lawful Vocalizer engine/voice package for Samantha and
Tom. Blair was a human prompt narrator, not a TTS voice.

Build with `python build.py`.

Code licence: GPL-2.0-only. Bundled recordings are not covered by that
licence; rights remain with their respective owners and redistribution
permission should be confirmed before any public store listing.

## Credits

Built with Muse from Meta (Angie), working with Johnathon Wilcox.
GitHub collaboration has been requested; GitHub Copilot had not been used
to build this add-on as of this version.

## Python compatibility

Compatible with current Python version used by NVDA 2026 and later: Python 3.13, 64-bit. Pure Python, no native DLLs; compatible with both 64-bit NVDA 2026+ (Python 3.13) and older 32-bit NVDA, subject to API/testing.

