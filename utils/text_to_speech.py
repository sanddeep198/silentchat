import subprocess
import sys
import threading


class TextToSpeechEngine:
    def __init__(self):
        self._proc = None
        self._lock = threading.Lock()
        self._last_text = ""

    def speak(self, text, on_done=None):
        if not text or not text.strip():
            if on_done:
                on_done()
            return

        self.stop()  # Kill previous immediately
        self._last_text = text

        def run():
            try:
                # Run pyttsx3 in a separate subprocess — can be killed instantly
                code = (
                    f"import pyttsx3; "
                    f"e = pyttsx3.init(); "
                    f"e.setProperty('rate', 160); "
                    f"e.setProperty('volume', 1.0); "
                    f"e.say({repr(text)}); "
                    f"e.runAndWait()"
                )
                with self._lock:
                    self._proc = subprocess.Popen(
                        [sys.executable, "-c", code],
                        stdout=subprocess.DEVNULL,
                        stderr=subprocess.DEVNULL
                    )
                self._proc.wait()
            except Exception as e:
                print("[TTS ERROR]", e)
            finally:
                if on_done:
                    on_done()

        t = threading.Thread(target=run, daemon=True)
        t.start()

    def stop(self):
        try:
            if self._proc and self._proc.poll() is None:
                self._proc.kill()
                self._proc = None
        except Exception as e:
            print("[TTS STOP ERROR]", e)

    def get_last_text(self):
        return self._last_text