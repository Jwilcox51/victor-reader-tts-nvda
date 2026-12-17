# Victor Reader TTS

Version 0.2.1, by Johnathon Wilcox.

A separate prototype NVDA add-on inspired by the first-generation Victor
Reader Stream.

## Commands

- **NVDA+Alt+1** — play the Samantha sample
- **NVDA+Alt+2** — play the Tom sample
- **NVDA+Alt+3** — play the Blair sample (from the
  first-generation Stream video)
- **NVDA+Alt+4** — play the Daniel sample
- **NVDA+Alt+0** — stop

## Status

This prototype plays samples; it is not a text-to-speech synthesizer yet.
Samantha and Tom were the Stream's Vocalizer TTS voices, while Blair was the
human narrator of the recorded menu prompts. A real synthesizer needs a
lawful Vocalizer engine/voice package. Blair can be included as recorded
prompts/samples, not as a general TTS voice, unless a licensed Blair TTS
voice is created by its rights holders.

## Roadmap

1. Add more Blair prompts extracted from Johnathon's first-generation Stream
   video, with permission/rights checked before public distribution.
2. Add an NVDA synth driver using a licensed Vocalizer Samantha/Tom engine.
3. Test in NVDA on Windows: voice switching, rate, pitch, volume,
   cancellation, punctuation, and spelling.
4. Prepare for NV Access only after testing and rights are clear.

## Credits

Built with Muse from Meta (Angie), working with Johnathon Wilcox.
GitHub collaboration has been requested; GitHub Copilot had not been used
to build this add-on as of this version.
