import os
import ctypes
import ui
from scriptHandler import script
import globalPluginHandler

ADDON_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VOICES = {
    "heather": ("Heather", os.path.join(ADDON_DIR, "samples", "heather.mp3")),
    "ryan": ("Ryan", os.path.join(ADDON_DIR, "samples", "ryan.mp3")),
    "sharon": ("Sharon", os.path.join(ADDON_DIR, "samples", "sharon.mp3")),
    "demo": ("Stream 2 demonstration voice", os.path.join(ADDON_DIR, "samples", "stream2-demo.mp3")),
    "welcome": ("Stream 2 welcome voice", os.path.join(ADDON_DIR, "samples", "stream2-welcome.mp3")),
}
_alias = "victorReaderStream2TTS"

def _play(key):
    name, path = VOICES[key]
    if not os.path.isfile(path):
        ui.message(f"{name} sample not included yet. Send the second-generation Stream video.")
        return
    winmm = ctypes.windll.winmm
    winmm.mciSendStringW(f'close {_alias}', None, 0, None)
    winmm.mciSendStringW(f'open "{path}" type mpegvideo alias {_alias}', None, 0, None)
    winmm.mciSendStringW(f'play {_alias}', None, 0, None)
    ui.message(f"Playing {name}")

class GlobalPlugin(globalPluginHandler.GlobalPlugin):
    @script(description="Play Heather sample", gesture="kb:NVDA+alt+h")
    def script_heather(self, gesture):
        _play("heather")

    @script(description="Play Ryan sample", gesture="kb:NVDA+alt+y")
    def script_ryan(self, gesture):
        _play("ryan")

    @script(description="Play Sharon sample", gesture="kb:NVDA+alt+n")
    def script_sharon(self, gesture):
        _play("sharon")

    @script(description="Play Stream 2 demonstration voice sample", gesture="kb:NVDA+alt+d")
    def script_demo(self, gesture):
        _play("demo")

    @script(description="Play Stream 2 welcome sample", gesture="kb:NVDA+alt+w")
    def script_welcome(self, gesture):
        _play("welcome")

    @script(description="Stop sample", gesture="kb:NVDA+alt+0")
    def script_stop(self, gesture):
        ctypes.windll.winmm.mciSendStringW(f'close {_alias}', None, 0, None)
        ui.message("Stopped")
