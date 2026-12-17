"""Victor Reader TTS prototype for NVDA.

Inspired by the first-generation Victor Reader Stream: Samantha and Tom were
its Vocalizer text-to-speech voices, while Blair was the human narrator of
the recorded menu prompts.

This prototype plays supplied samples. It is not a synthesizer yet: MP3
recordings are not a speech engine or voice data. A real synthesizer needs a
lawful Vocalizer engine/voice package for Samantha and Tom. Blair, as a human
prompt narrator, can be included as recorded prompts/samples, not as a
general text-to-speech voice, unless HumanWare/Acapela create and licence one.
"""

import ctypes
import os

import globalPluginHandler
import ui
from scriptHandler import script


ADDON_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAMPLES = {
    "samantha": ("Samantha", os.path.join(ADDON_DIR, "samples", "sam0.mp3")),
    "tom": ("Tom", os.path.join(ADDON_DIR, "samples", "tom0.mp3")),
    "blair": ("Blair", os.path.join(ADDON_DIR, "samples", "blair.mp3")),
    "daniel": ("Daniel", os.path.join(ADDON_DIR, "samples", "daniel.mp3")),
}
ALIAS = "victorReaderTTSSample"


def _mci(command):
    try:
        return ctypes.windll.winmm.mciSendStringW(command, None, 0, None) == 0
    except Exception:
        return False


def _stop_sample():
    _mci(f"stop {ALIAS}")
    _mci(f"close {ALIAS}")


def _play_sample(key):
    name, path = SAMPLES[key]
    if not os.path.isfile(path):
        if key == "blair":
            ui.message(
                "Victor Reader TTS: the Blair sample is not included yet. "
                "Send the first-generation Stream video to add it."
            )
        else:
            ui.message(f"Victor Reader TTS: the {name} sample file is missing.")
        return
    _stop_sample()
    if not _mci(f'open "{path}" type mpegvideo alias {ALIAS}'):
        ui.message(f"Victor Reader TTS: could not open the {name} sample.")
        return
    if not _mci(f"play {ALIAS}"):
        _stop_sample()
        ui.message(f"Victor Reader TTS: could not play the {name} sample.")
        return
    ui.message(f"Playing the Victor Reader {name} sample. Press NVDA+Alt+0 to stop.")


class GlobalPlugin(globalPluginHandler.GlobalPlugin):
    @script(description="Play the Victor Reader Samantha sample", gesture="kb:NVDA+alt+1")
    def script_playSamantha(self, gesture):
        _play_sample("samantha")

    @script(description="Play the Victor Reader Tom sample", gesture="kb:NVDA+alt+2")
    def script_playTom(self, gesture):
        _play_sample("tom")

    @script(description="Play the Victor Reader Blair sample", gesture="kb:NVDA+alt+3")
    def script_playBlair(self, gesture):
        _play_sample("blair")

    @script(description="Play the Victor Reader Daniel sample", gesture="kb:NVDA+alt+4")
    def script_playDaniel(self, gesture):
        _play_sample("daniel")

    @script(description="Stop the Victor Reader voice sample", gesture="kb:NVDA+alt+0")
    def script_stopSample(self, gesture):
        _stop_sample()
        ui.message("Victor Reader voice sample stopped.")

    def terminate(self):
        _stop_sample()
