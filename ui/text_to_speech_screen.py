# import tkinter as tk
# from tkinter import scrolledtext, ttk
# import threading
# import time
# import numpy as np
# import sounddevice as sd
# import wave
# import tempfile
# import os
# from datetime import datetime
# from faster_whisper import WhisperModel
# from utils.text_to_speech import TextToSpeechEngine


# class TextToSpeechScreen(tk.Frame):

#     def __init__(self, parent, app_controller):
#         super().__init__(parent, bg="#f0f4f8")
#         self.app_controller = app_controller

#         self.tts_engine      = TextToSpeechEngine()
#         self._whisper_model  = None
#         self._model_loading  = False
#         self._model_ready    = False
#         self._is_recording   = False
#         self._record_thread  = None
#         self._recorded_frames = []

#         self._build_ui()
#         self.notebook.bind("<<NotebookTabChanged>>", self._on_tab_change)

#         # Load whisper model immediately in background at startup
#         self._load_model_background()

#     # ================================================================
#     #  MODEL PRELOAD
#     # ================================================================

#     def _load_model_background(self):
#         self._model_loading = True

#         def load():
#             try:
#                 self._whisper_model = WhisperModel(
#                     "base", device="cpu", compute_type="int8"
#                 )
#                 self._model_ready = True
#                 self._model_loading = False
#                 self.after(0, lambda: self.model_status.config(
#                     text="✅ Speech model ready", fg="#43A047"
#                 ))
#                 self.after(0, lambda: self.ptt_btn.config(state=tk.NORMAL))
#             except Exception as e:
#                 self._model_loading = False
#                 print("[WHISPER LOAD ERROR]", e)
#                 self.after(0, lambda: self.model_status.config(
#                     text="⚠ Model load failed. Restart app.", fg="#e53935"
#                 ))

#         threading.Thread(target=load, daemon=True).start()

#     # ================================================================
#     #  UI BUILD
#     # ================================================================

#     def _build_ui(self):
#         tk.Label(
#             self,
#             text="🗣  Text to Speech Communication",
#             font=("Arial", 20, "bold"),
#             bg="#f0f4f8", fg="#1a1a2e"
#         ).pack(pady=(14, 4))

#         style = ttk.Style()
#         style.configure("TNotebook.Tab", font=("Arial", 12, "bold"), padding=[18, 6])

#         self.notebook = ttk.Notebook(self)
#         self.notebook.pack(fill="both", expand=True, padx=16, pady=6)

#         self.tab_tts    = tk.Frame(self.notebook, bg="#f0f4f8")
#         self.tab_listen = tk.Frame(self.notebook, bg="#f0f4f8")

#         self.notebook.add(self.tab_tts,    text="🔊  Speak")
#         self.notebook.add(self.tab_listen, text="🎤  Listen (2-Way)")

#         self._build_tts_tab()
#         self._build_listen_tab()

#         tk.Button(
#             self,
#             text="⬅  Back to Dashboard",
#             font=("Arial", 11), width=22,
#             bg="#cfd8dc",
#             command=self.go_back
#         ).pack(pady=(4, 12))

#     def _on_tab_change(self, event):
#         selected = self.notebook.index(self.notebook.select())
#         if selected == 1:
#             self.tts_engine.stop()
#             self._reset_speaking_ui()
#         elif selected == 0:
#             self._stop_recording()

#     # ----------------------------------------------------------------
#     #  TAB 1 — SPEAK
#     # ----------------------------------------------------------------

#     def _build_tts_tab(self):
#         p = self.tab_tts

#         tk.Label(
#             p,
#             text="Type your message and click Speak, or choose a quick phrase.",
#             font=("Arial", 11), bg="#f0f4f8", fg="#555"
#         ).pack(pady=(12, 4))

#         self.text_box = scrolledtext.ScrolledText(
#             p, wrap=tk.WORD, font=("Arial", 13),
#             width=70, height=5, relief="solid", bd=1
#         )
#         self.text_box.pack(padx=16, pady=(0, 4))

#         self.status_label = tk.Label(
#             p, text="", font=("Arial", 10, "italic"),
#             bg="#f0f4f8", fg="#555"
#         )
#         self.status_label.pack()

#         ctrl = tk.Frame(p, bg="#f0f4f8")
#         ctrl.pack(pady=6)

#         self.speak_btn = tk.Button(
#             ctrl, text="🔊  Speak",
#             font=("Arial", 12, "bold"), width=14,
#             bg="#43A047", fg="white",
#             command=self.speak_from_textbox
#         )
#         self.speak_btn.grid(row=0, column=0, padx=8)

#         self.stop_btn = tk.Button(
#             ctrl, text="⏹  Stop",
#             font=("Arial", 12), width=12,
#             bg="#e53935", fg="white",
#             state=tk.DISABLED,
#             command=self.stop_speaking
#         )
#         self.stop_btn.grid(row=0, column=1, padx=8)

#         tk.Button(
#             ctrl, text="🗑  Clear",
#             font=("Arial", 12), width=10,
#             bg="#90A4AE", fg="white",
#             command=lambda: self.text_box.delete("1.0", tk.END)
#         ).grid(row=0, column=2, padx=8)

#         bottom = tk.Frame(p, bg="#f0f4f8")
#         bottom.pack(fill="x", padx=16, pady=8)
#         bottom.columnconfigure(0, weight=1)
#         bottom.columnconfigure(1, weight=1)

#         qf = tk.LabelFrame(
#             bottom, text="  Quick Phrases  ",
#             font=("Arial", 11, "bold"), bg="#f0f4f8"
#         )
#         qf.grid(row=0, column=0, padx=8, sticky="nsew")

#         for phrase in [
#             "I need help", "Please help me", "Thank you",
#             "Call emergency", "I am not feeling well",
#             "Please wait", "Yes", "No"
#         ]:
#             tk.Button(
#                 qf, text=phrase, font=("Arial", 10),
#                 width=26, anchor="w",
#                 command=lambda ph=phrase: self._speak(ph)
#             ).pack(pady=3, padx=8, fill="x")

#         rf = tk.LabelFrame(
#             bottom, text="  Recent Messages  ",
#             font=("Arial", 11, "bold"), bg="#f0f4f8"
#         )
#         rf.grid(row=0, column=1, padx=8, sticky="nsew")

#         self.recent_frame = tk.Frame(rf, bg="#f0f4f8")
#         self.recent_frame.pack(fill="both", expand=True, padx=8, pady=4)

#     # ----------------------------------------------------------------
#     #  TAB 2 — LISTEN (Start/Stop)
#     # ----------------------------------------------------------------

#     def _build_listen_tab(self):
#         p = self.tab_listen

#         tk.Label(
#             p,
#             text="2-Way Communication — Hear Others",
#             font=("Arial", 15, "bold"),
#             bg="#f0f4f8", fg="#1a1a2e"
#         ).pack(pady=(16, 4))

#         tk.Label(
#             p,
#             text=(
#                 "This tab is for the OTHER PERSON (doctor, helper, family).\n"
#                 "They click Start, speak into the mic, click Stop.\n"
#                 "What they said appears as text below for YOU to read."
#             ),
#             font=("Arial", 11), bg="#f0f4f8", fg="#555",
#             justify="center"
#         ).pack(pady=(0, 6))

#         # Model status
#         self.model_status = tk.Label(
#             p,
#             text="⏳ Loading speech model in background...",
#             font=("Arial", 9, "italic"),
#             bg="#f0f4f8", fg="#FB8C00"
#         )
#         self.model_status.pack()

#         # Start / Stop button
#         self.ptt_btn = tk.Button(
#             p,
#             text="🎙  Start — Click to Begin Speaking",
#             font=("Arial", 14, "bold"),
#             width=32, height=2,
#             bg="#1565C0", fg="white",
#             state=tk.DISABLED,  # enabled once model loads
#             command=self._toggle_recording
#         )
#         self.ptt_btn.pack(pady=12)

#         # Live mic status
#         self.mic_status = tk.Label(
#             p,
#             text="● Waiting for model to load...",
#             font=("Arial", 11, "bold"),
#             bg="#f0f4f8", fg="#999"
#         )
#         self.mic_status.pack(pady=2)

#         # Live audio level bar
#         self.level_canvas = tk.Canvas(
#             p, width=400, height=18,
#             bg="#e0e0e0", relief="solid", bd=1,
#             highlightthickness=0
#         )
#         self.level_canvas.pack(pady=4)
#         self.level_bar = self.level_canvas.create_rectangle(
#             0, 0, 0, 18, fill="#43A047", width=0
#         )

#         tk.Label(
#             p, text="What the other person said:",
#             font=("Arial", 11, "bold"),
#             bg="#f0f4f8"
#         ).pack(padx=24, anchor="w", pady=(8, 2))

#         self.stt_display = scrolledtext.ScrolledText(
#             p, wrap=tk.WORD, font=("Arial", 13),
#             width=70, height=9,
#             state=tk.DISABLED,
#             bg="#e8f5e9", relief="solid", bd=1
#         )
#         self.stt_display.pack(padx=24, pady=4)

#         tk.Button(
#             p, text="🗑  Clear Conversation",
#             font=("Arial", 10),
#             bg="#90A4AE", fg="white",
#             command=self.clear_stt
#         ).pack(pady=4)

#     # ================================================================
#     #  TTS LOGIC
#     # ================================================================

#     def speak_from_textbox(self):
#         text = self.text_box.get("1.0", tk.END).strip()
#         if not text:
#             self._set_status("⚠ Please type something first.", "#e53935")
#             return
#         self._speak(text, track_recent=True)

#     def _speak(self, text, track_recent=False):
#         if not text.strip():
#             return
#         self.tts_engine.stop()
#         self._set_ui_speaking(True)
#         self._set_status("🔊 Speaking...", "#43A047")

#         def on_done():
#             self.after(0, self._reset_speaking_ui)

#         self.tts_engine.speak(text, on_done=on_done)

#         if track_recent:
#             self._track_recent(text)

#     def stop_speaking(self):
#         self.tts_engine.stop()
#         self.stop_btn.config(state=tk.DISABLED)
#         self.speak_btn.config(state=tk.NORMAL, text="🔊  Speak")
#         self._set_status("⏹ Stopped.", "#e53935")

#     def _set_ui_speaking(self, on):
#         if on:
#             self.speak_btn.config(state=tk.NORMAL, text="🔊  Speak")
#             self.stop_btn.config(state=tk.NORMAL)
#         else:
#             self.speak_btn.config(state=tk.NORMAL, text="🔊  Speak")
#             self.stop_btn.config(state=tk.DISABLED)

#     def _reset_speaking_ui(self):
#         self._set_ui_speaking(False)
#         self._set_status("")

#     def _set_status(self, msg, color="#555"):
#         self.status_label.config(text=msg, fg=color)

#     # ================================================================
#     #  RECENT MESSAGES
#     # ================================================================

#     def _track_recent(self, text):
#         recent = self._get_recent()
#         if recent and recent[0] == text:
#             return
#         if text in recent:
#             recent.remove(text)
#         recent.insert(0, text)
#         recent = recent[:5]
#         self.app_controller.user_manager.update_current_user(
#             {"tts_recent_messages": recent}
#         )
#         self.refresh_recent_buttons()

#     def refresh_recent_buttons(self):
#         for w in self.recent_frame.winfo_children():
#             w.destroy()
#         for text in self._get_recent():
#             tk.Button(
#                 self.recent_frame,
#                 text=text[:38] + ("..." if len(text) > 38 else ""),
#                 font=("Arial", 10), width=26, anchor="w",
#                 command=lambda t=text: self._speak(t)
#             ).pack(pady=3, fill="x")

#     def _get_recent(self):
#         ud = self.app_controller.user_manager.current_user_data
#         if not ud:
#             return []
#         return ud.setdefault("tts_recent_messages", [])

#     # ================================================================
#     #  STT LOGIC — Start/Stop with live level meter
#     # ================================================================

#     def _toggle_recording(self):
#         if not self._is_recording:
#             self._start_recording()
#         else:
#             self._stop_recording()

#     def _start_recording(self):
#         if not self._model_ready:
#             self.mic_status.config(
#                 text="⏳ Model still loading, please wait...", fg="#FB8C00"
#             )
#             return

#         self._is_recording = True
#         self._recorded_frames = []

#         self.ptt_btn.config(
#             text="⏹  Stop — Click When Done Speaking",
#             bg="#c62828"
#         )
#         self.mic_status.config(
#             text="🔴 Recording — other person speak now",
#             fg="#c62828"
#         )

#         self._record_thread = threading.Thread(
#             target=self._record_loop, daemon=True
#         )
#         self._record_thread.start()

#     def _stop_recording(self):
#         if not self._is_recording:
#             return
#         self._is_recording = False

#         self.ptt_btn.config(
#             text="⏳  Processing... please wait",
#             bg="#FB8C00", state=tk.DISABLED
#         )
#         self.mic_status.config(
#             text="⏳ Converting speech to text...", fg="#FB8C00"
#         )
#         # Reset level bar
#         self.level_canvas.coords(self.level_bar, 0, 0, 0, 18)

#     def _record_loop(self):
#         SAMPLE_RATE = 16000
#         CHUNK       = 1024

#         try:
#             with sd.InputStream(
#                 samplerate=SAMPLE_RATE,
#                 channels=1,
#                 dtype='int16',
#                 blocksize=CHUNK
#             ) as stream:
#                 while self._is_recording:
#                     data, _ = stream.read(CHUNK)
#                     self._recorded_frames.append(data.copy())

#                     # Update live level bar
#                     level = float(np.abs(data).mean())
#                     bar_width = min(int(level / 30), 400)
#                     self.after(0, lambda w=bar_width: self.level_canvas.coords(
#                         self.level_bar, 0, 0, w, 18
#                     ))

#         except Exception as e:
#             print("[RECORD ERROR]", e)
#             self.after(0, self._reset_listen_ui)
#             return

#         # Process after recording stops
#         self._process_audio()

#     def _process_audio(self):
#         if not self._recorded_frames:
#             self.after(0, self._reset_listen_ui)
#             return

#         SAMPLE_RATE = 16000
#         audio_np = np.concatenate(self._recorded_frames, axis=0)

#         # Too short check
#         if len(audio_np) < SAMPLE_RATE * 0.5:
#             self.after(0, lambda: self.mic_status.config(
#                 text="⚠ Too short — click Start and speak more", fg="#e53935"
#             ))
#             self.after(0, self._reset_listen_ui)
#             return

#         # Energy check
#         energy = float(np.abs(audio_np).mean())
#         if energy < 80:
#             self.after(0, lambda: self.mic_status.config(
#                 text="⚠ No speech detected — try again", fg="#e53935"
#             ))
#             self.after(0, self._reset_listen_ui)
#             return

#         # Save temp WAV
#         tmp = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
#         tmp_path = tmp.name
#         tmp.close()

#         try:
#             with wave.open(tmp_path, 'wb') as wf:
#                 wf.setnchannels(1)
#                 wf.setsampwidth(2)
#                 wf.setframerate(SAMPLE_RATE)
#                 wf.writeframes(audio_np.tobytes())

#             # Transcribe with noise filter
#             segments, _ = self._whisper_model.transcribe(
#                 tmp_path,
#                 language="en",
#                 beam_size=5,
#                 vad_filter=True,
#                 vad_parameters=dict(min_silence_duration_ms=300)
#             )
#             text = " ".join([s.text.strip() for s in segments]).strip()

#             if text:
#                 self.after(0, lambda t=text: self._append_stt(t))
#                 self.after(0, lambda: self.mic_status.config(
#                     text="✅ Done — click Start to listen again",
#                     fg="#43A047"
#                 ))
#             else:
#                 self.after(0, lambda: self.mic_status.config(
#                     text="⚠ Could not understand — speak clearly and try again",
#                     fg="#e53935"
#                 ))

#         except Exception as e:
#             print("[TRANSCRIBE ERROR]", e)
#             self.after(0, lambda: self.mic_status.config(
#                 text=f"⚠ Error during transcription", fg="#e53935"
#             ))
#         finally:
#             try:
#                 os.remove(tmp_path)
#             except:
#                 pass
#             self.after(0, self._reset_listen_ui)

#     def _reset_listen_ui(self):
#         self.ptt_btn.config(
#             text="🎙  Start — Click to Begin Speaking",
#             bg="#1565C0", state=tk.NORMAL
#         )

#     def _append_stt(self, text):
#         timestamp = datetime.now().strftime("%H:%M:%S")
#         self.stt_display.config(state=tk.NORMAL)
#         self.stt_display.insert(
#             tk.END,
#             f"[{timestamp}]  {text}\n{'─' * 40}\n"
#         )
#         self.stt_display.see(tk.END)
#         self.stt_display.config(state=tk.DISABLED)

#     def clear_stt(self):
#         self.stt_display.config(state=tk.NORMAL)
#         self.stt_display.delete("1.0", tk.END)
#         self.stt_display.config(state=tk.DISABLED)

#     # ================================================================
#     #  NAVIGATION
#     # ================================================================

#     def go_back(self):
#         self.tts_engine.stop()
#         self._stop_recording()
#         if self.app_controller.user_manager.current_user:
#             self.app_controller.show_user_dashboard()
#         else:
#             self.app_controller.show_welcome()

#     def show(self):
#         self.text_box.delete("1.0", tk.END)
#         self.refresh_recent_buttons()
#         self._reset_speaking_ui()
#         # Clear 2-way conversation for fresh start per session
#         self.clear_stt()
#         self.notebook.select(0)
#         self.pack(fill="both", expand=True)

#     def hide(self):
#         self.tts_engine.stop()
#         self._stop_recording()
#         self._reset_speaking_ui()
#         self.pack_forget()

#     def cleanup(self):
#         self.tts_engine.stop()
#         self._stop_recording()


# ui/text_to_speech_screen.py
import tkinter as tk
from tkinter import scrolledtext, ttk
import threading
import time
import numpy as np
import sounddevice as sd
import wave
import tempfile
import os
from datetime import datetime
from faster_whisper import WhisperModel
from utils.text_to_speech import TextToSpeechEngine
from ui.theme import *

class TextToSpeechScreen(tk.Frame):
    def __init__(self, parent, app_controller):
        super().__init__(parent, bg=BG_MAIN)
        self.app_controller = app_controller
        self.tts_engine = TextToSpeechEngine()
        self._whisper_model = None
        self._model_loading = False
        self._model_ready = False
        self._is_recording = False
        self._record_thread = None
        self._recorded_frames = []
        self._build_ui()
        self.notebook.bind("<<NotebookTabChanged>>", self._on_tab_change)
        self._load_model_background()

    def _load_model_background(self):
        self._model_loading = True
        def load():
            try:
                self._whisper_model = WhisperModel("base", device="cpu", compute_type="int8")
                self._model_ready = True
                self._model_loading = False
                self.after(0, lambda: self.model_status.config(
                    text="✅ Speech model ready", fg=TEXT_GREEN))
                self.after(0, lambda: self.ptt_btn.config(state=tk.NORMAL))
            except Exception as e:
                self._model_loading = False
                self.after(0, lambda: self.model_status.config(
                    text="⚠ Model load failed. Restart app.", fg=TEXT_RED))
        threading.Thread(target=load, daemon=True).start()

    def _build_ui(self):
        tk.Label(self, text="🗣  Text to Speech Communication",
                 font=('Arial', 20, 'bold'),
                 bg=BG_MAIN, fg=TEXT_WHITE).pack(pady=(14, 4))

        style = ttk.Style()
        style.configure("TNotebook", background=BG_MAIN)
        style.configure("TNotebook.Tab", font=('Arial', 12, 'bold'), padding=[18, 6])

        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=16, pady=6)

        self.tab_tts    = tk.Frame(self.notebook, bg=BG_MAIN)
        self.tab_listen = tk.Frame(self.notebook, bg=BG_MAIN)
        self.notebook.add(self.tab_tts,    text="🔊  Speak")
        self.notebook.add(self.tab_listen, text="🎤  Listen (2-Way)")

        self._build_tts_tab()
        self._build_listen_tab()

        tk.Button(self, text="⬅  Back to Dashboard",
                  font=('Arial', 11), width=22,
                  bg=BG_HOVER, fg=TEXT_WHITE, activebackground=BORDER,
                  relief='flat', command=self.go_back).pack(pady=(4, 12))

    def _on_tab_change(self, event):
        selected = self.notebook.index(self.notebook.select())
        if selected == 1:
            self.tts_engine.stop()
            self._reset_speaking_ui()
        elif selected == 0:
            self._stop_recording()

    def _build_tts_tab(self):
        p = self.tab_tts
        tk.Label(p, text="Type your message and click Speak, or choose a quick phrase.",
                 font=('Arial', 11), bg=BG_MAIN, fg=TEXT_SECONDARY).pack(pady=(12, 4))

        self.text_box = scrolledtext.ScrolledText(
            p, wrap=tk.WORD, font=('Arial', 13),
            width=70, height=5, relief="flat", bd=1,
            bg=BG_CARD, fg=TEXT_WHITE, insertbackground=TEXT_WHITE)
        self.text_box.pack(padx=16, pady=(0, 4))

        self.status_label = tk.Label(p, text="", font=('Arial', 10, 'italic'),
                                     bg=BG_MAIN, fg=TEXT_SECONDARY)
        self.status_label.pack()

        ctrl = tk.Frame(p, bg=BG_MAIN)
        ctrl.pack(pady=6)

        self.speak_btn = tk.Button(ctrl, text="🔊  Speak",
                                   font=('Arial', 12, 'bold'), width=14,
                                   bg=GREEN, fg=TEXT_WHITE, relief='flat',
                                   command=self.speak_from_textbox)
        self.speak_btn.grid(row=0, column=0, padx=8)

        self.stop_btn = tk.Button(ctrl, text="⏹  Stop",
                                  font=('Arial', 12), width=12,
                                  bg=RED, fg=TEXT_WHITE, relief='flat',
                                  state=tk.DISABLED, command=self.stop_speaking)
        self.stop_btn.grid(row=0, column=1, padx=8)

        tk.Button(ctrl, text="🗑  Clear",
                  font=('Arial', 12), width=10,
                  bg=BG_HOVER, fg=TEXT_WHITE, relief='flat',
                  command=lambda: self.text_box.delete("1.0", tk.END)
                  ).grid(row=0, column=2, padx=8)

        bottom = tk.Frame(p, bg=BG_MAIN)
        bottom.pack(fill="x", padx=16, pady=8)
        bottom.columnconfigure(0, weight=1)
        bottom.columnconfigure(1, weight=1)

        qf = tk.LabelFrame(bottom, text="  Quick Phrases  ",
                           font=('Arial', 11, 'bold'),
                           bg=BG_MAIN, fg=TEXT_SECONDARY)
        qf.grid(row=0, column=0, padx=8, sticky="nsew")
        for phrase in ["I need help", "Please help me", "Thank you",
                       "Call emergency", "I am not feeling well",
                       "Please wait", "Yes", "No"]:
            tk.Button(qf, text=phrase, font=('Arial', 10),
                      width=26, anchor="w", relief='flat',
                      bg=BG_CARD, fg=TEXT_WHITE,
                      command=lambda ph=phrase: self._speak(ph)
                      ).pack(pady=3, padx=8, fill="x")

        rf = tk.LabelFrame(bottom, text="  Recent Messages  ",
                           font=('Arial', 11, 'bold'),
                           bg=BG_MAIN, fg=TEXT_SECONDARY)
        rf.grid(row=0, column=1, padx=8, sticky="nsew")
        self.recent_frame = tk.Frame(rf, bg=BG_MAIN)
        self.recent_frame.pack(fill="both", expand=True, padx=8, pady=4)

    def _build_listen_tab(self):
        p = self.tab_listen
        tk.Label(p, text="2-Way Communication — Hear Others",
                 font=('Arial', 15, 'bold'),
                 bg=BG_MAIN, fg=TEXT_WHITE).pack(pady=(16, 4))
        tk.Label(p,
                 text="This tab is for the OTHER PERSON (doctor, helper, family).\n"
                      "They click Start, speak into the mic, click Stop.\n"
                      "What they said appears as text below for YOU to read.",
                 font=('Arial', 11), bg=BG_MAIN, fg=TEXT_SECONDARY,
                 justify="center").pack(pady=(0, 6))

        self.model_status = tk.Label(p, text="⏳ Loading speech model...",
                                     font=('Arial', 9, 'italic'),
                                     bg=BG_MAIN, fg=ORANGE)
        self.model_status.pack()

        self.ptt_btn = tk.Button(p, text="🎙  Start — Click to Begin Speaking",
                                 font=('Arial', 14, 'bold'),
                                 width=32, height=2,
                                 bg=BLUE, fg=TEXT_WHITE, relief='flat',
                                 state=tk.DISABLED, command=self._toggle_recording)
        self.ptt_btn.pack(pady=12)

        self.mic_status = tk.Label(p, text="● Waiting for model...",
                                   font=('Arial', 11, 'bold'),
                                   bg=BG_MAIN, fg=TEXT_MUTED)
        self.mic_status.pack(pady=2)

        self.level_canvas = tk.Canvas(p, width=400, height=18,
                                      bg=BG_CARD, relief="flat", bd=0,
                                      highlightthickness=0)
        self.level_canvas.pack(pady=4)
        self.level_bar = self.level_canvas.create_rectangle(
            0, 0, 0, 18, fill=GREEN, width=0)

        tk.Label(p, text="What the other person said:",
                 font=('Arial', 11, 'bold'),
                 bg=BG_MAIN, fg=TEXT_WHITE).pack(padx=24, anchor="w", pady=(8, 2))

        self.stt_display = scrolledtext.ScrolledText(
            p, wrap=tk.WORD, font=('Arial', 13),
            width=70, height=9, state=tk.DISABLED,
            bg=BG_CARD, fg=TEXT_WHITE, relief="flat", bd=0)
        self.stt_display.pack(padx=24, pady=4)

        tk.Button(p, text="🗑  Clear Conversation",
                  font=('Arial', 10), bg=BG_HOVER, fg=TEXT_WHITE,
                  relief='flat', command=self.clear_stt).pack(pady=4)

    # TTS logic
    def speak_from_textbox(self):
        text = self.text_box.get("1.0", tk.END).strip()
        if not text:
            self._set_status("⚠ Please type something first.", TEXT_RED); return
        self._speak(text, track_recent=True)

    def _speak(self, text, track_recent=False):
        if not text.strip(): return
        self.tts_engine.stop()
        self._set_ui_speaking(True)
        self._set_status("🔊 Speaking...", TEXT_GREEN)
        self.tts_engine.speak(text, on_done=lambda: self.after(0, self._reset_speaking_ui))
        if track_recent:
            self._track_recent(text)

    def stop_speaking(self):
        self.tts_engine.stop()
        self.stop_btn.config(state=tk.DISABLED)
        self.speak_btn.config(state=tk.NORMAL, text="🔊  Speak")
        self._set_status("⏹ Stopped.", TEXT_RED)

    def _set_ui_speaking(self, on):
        self.speak_btn.config(state=tk.NORMAL, text="🔊  Speak")
        self.stop_btn.config(state=tk.NORMAL if on else tk.DISABLED)

    def _reset_speaking_ui(self):
        self._set_ui_speaking(False)
        self._set_status("")

    def _set_status(self, msg, color=TEXT_SECONDARY):
        self.status_label.config(text=msg, fg=color)

    def _track_recent(self, text):
        recent = self._get_recent()
        if recent and recent[0] == text: return
        if text in recent: recent.remove(text)
        recent.insert(0, text)
        recent = recent[:5]
        self.app_controller.user_manager.update_current_user(
            {"tts_recent_messages": recent})
        self.refresh_recent_buttons()

    def refresh_recent_buttons(self):
        for w in self.recent_frame.winfo_children():
            w.destroy()
        for text in self._get_recent():
            tk.Button(self.recent_frame,
                      text=text[:38] + ("..." if len(text) > 38 else ""),
                      font=('Arial', 10), width=26, anchor="w",
                      bg=BG_CARD, fg=TEXT_WHITE, relief='flat',
                      command=lambda t=text: self._speak(t)
                      ).pack(pady=3, fill="x")

    def _get_recent(self):
        ud = self.app_controller.user_manager.current_user_data
        if not ud: return []
        return ud.setdefault("tts_recent_messages", [])

    # STT logic
    def _toggle_recording(self):
        if not self._is_recording:
            self._start_recording()
        else:
            self._stop_recording()

    def _start_recording(self):
        if not self._model_ready:
            self.mic_status.config(text="⏳ Model still loading...", fg=ORANGE); return
        self._is_recording = True
        self._recorded_frames = []
        self.ptt_btn.config(text="⏹  Stop — Click When Done Speaking", bg=RED)
        self.mic_status.config(text="🔴 Recording — other person speak now", fg=RED)
        self._record_thread = threading.Thread(target=self._record_loop, daemon=True)
        self._record_thread.start()

    def _stop_recording(self):
        if not self._is_recording: return
        self._is_recording = False
        self.ptt_btn.config(text="⏳  Processing...", bg=ORANGE, state=tk.DISABLED)
        self.mic_status.config(text="⏳ Converting speech to text...", fg=ORANGE)
        self.level_canvas.coords(self.level_bar, 0, 0, 0, 18)

    def _record_loop(self):
        SAMPLE_RATE, CHUNK = 16000, 1024
        try:
            with sd.InputStream(samplerate=SAMPLE_RATE, channels=1,
                                dtype='int16', blocksize=CHUNK) as stream:
                while self._is_recording:
                    data, _ = stream.read(CHUNK)
                    self._recorded_frames.append(data.copy())
                    level = float(np.abs(data).mean())
                    bar_width = min(int(level / 30), 400)
                    self.after(0, lambda w=bar_width:
                               self.level_canvas.coords(self.level_bar, 0, 0, w, 18))
        except Exception as e:
            print("[RECORD ERROR]", e)
            self.after(0, self._reset_listen_ui); return
        self._process_audio()

    def _process_audio(self):
        if not self._recorded_frames:
            self.after(0, self._reset_listen_ui); return
        SAMPLE_RATE = 16000
        audio_np = np.concatenate(self._recorded_frames, axis=0)
        if len(audio_np) < SAMPLE_RATE * 0.5:
            self.after(0, lambda: self.mic_status.config(
                text="⚠ Too short — speak more", fg=TEXT_RED))
            self.after(0, self._reset_listen_ui); return
        if float(np.abs(audio_np).mean()) < 80:
            self.after(0, lambda: self.mic_status.config(
                text="⚠ No speech detected — try again", fg=TEXT_RED))
            self.after(0, self._reset_listen_ui); return
        tmp = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
        tmp_path = tmp.name; tmp.close()
        try:
            with wave.open(tmp_path, 'wb') as wf:
                wf.setnchannels(1); wf.setsampwidth(2)
                wf.setframerate(SAMPLE_RATE)
                wf.writeframes(audio_np.tobytes())
            segments, _ = self._whisper_model.transcribe(
                tmp_path, language="en", beam_size=5,
                vad_filter=True,
                vad_parameters=dict(min_silence_duration_ms=300))
            text = " ".join([s.text.strip() for s in segments]).strip()
            if text:
                self.after(0, lambda t=text: self._append_stt(t))
                self.after(0, lambda: self.mic_status.config(
                    text="✅ Done — click Start to listen again", fg=TEXT_GREEN))
            else:
                self.after(0, lambda: self.mic_status.config(
                    text="⚠ Could not understand — speak clearly", fg=TEXT_RED))
        except Exception as e:
            print("[TRANSCRIBE ERROR]", e)
            self.after(0, lambda: self.mic_status.config(
                text="⚠ Error during transcription", fg=TEXT_RED))
        finally:
            try: os.remove(tmp_path)
            except: pass
            self.after(0, self._reset_listen_ui)

    def _reset_listen_ui(self):
        self.ptt_btn.config(
            text="🎙  Start — Click to Begin Speaking",
            bg=BLUE, state=tk.NORMAL)

    def _append_stt(self, text):
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.stt_display.config(state=tk.NORMAL)
        self.stt_display.insert(tk.END, f"[{timestamp}]  {text}\n{'─'*40}\n")
        self.stt_display.see(tk.END)
        self.stt_display.config(state=tk.DISABLED)

    def clear_stt(self):
        self.stt_display.config(state=tk.NORMAL)
        self.stt_display.delete("1.0", tk.END)
        self.stt_display.config(state=tk.DISABLED)

    def go_back(self):
        self.tts_engine.stop()
        self._stop_recording()
        if self.app_controller.user_manager.current_user:
            self.app_controller.show_user_dashboard()
        else:
            self.app_controller.show_welcome()

    def show(self):
        self.text_box.delete("1.0", tk.END)
        self.refresh_recent_buttons()
        self._reset_speaking_ui()
        self.clear_stt()
        self.notebook.select(0)
        self.pack(fill="both", expand=True)

    def hide(self):
        self.tts_engine.stop()
        self._stop_recording()
        self._reset_speaking_ui()
        self.pack_forget()

    def cleanup(self):
        self.tts_engine.stop()
        self._stop_recording()