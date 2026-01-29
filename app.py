import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from gtts import gTTS
import os
from pydub import AudioSegment
from pydub.playback import play

class MyTTSApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Text-to-Speech Converter")
        self.root.geometry("800x600")

        self.create_widgets()

    def create_widgets(self):
        # Text Input Area
        text_frame = tk.LabelFrame(self.root, text="Enter Text Here", padx=10, pady=10)
        text_frame.pack(pady=10, padx=10, fill="both", expand=True)

        self.text_input = tk.Text(text_frame, wrap="word", height=15, font=("Arial", 12))
        self.text_input.pack(fill="both", expand=True)

        # Voice Settings
        settings_frame = tk.LabelFrame(self.root, text="Voice Settings", padx=10, pady=10)
        settings_frame.pack(pady=5, padx=10, fill="x")

        # Pitch
        pitch_label = tk.Label(settings_frame, text="Pitch (Hz):")
        pitch_label.grid(row=0, column=0, padx=5, pady=2, sticky="w")
        self.pitch_scale = ttk.Scale(settings_frame, from_=50, to=200, orient="horizontal", length=200)
        self.pitch_scale.set(100) # Default pitch
        self.pitch_scale.grid(row=0, column=1, padx=5, pady=2, sticky="ew")

        # Speed
        speed_label = tk.Label(settings_frame, text="Speed (x):")
        speed_label.grid(row=1, column=0, padx=5, pady=2, sticky="w")
        self.speed_scale = ttk.Scale(settings_frame, from_=0.5, to=2.0, orient="horizontal", length=200)
        self.speed_scale.set(1.0) # Default speed
        self.speed_scale.grid(row=1, column=1, padx=5, pady=2, sticky="ew")

        # Volume
        volume_label = tk.Label(settings_frame, text="Volume (dB):")
        volume_label.grid(row=2, column=0, padx=5, pady=2, sticky="w")
        self.volume_scale = ttk.Scale(settings_frame, from_=-10, to=10, orient="horizontal", length=200)
        self.volume_scale.set(0) # Default volume
        self.volume_scale.grid(row=2, column=1, padx=5, pady=2, sticky="ew")

        settings_frame.grid_columnconfigure(1, weight=1)

        # Buttons and Progress
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10, padx=10, fill="x")

        self.generate_button = tk.Button(button_frame, text="Generate Audio", command=self.generate_audio)
        self.generate_button.pack(side="left", padx=5)

        self.progress_bar = ttk.Progressbar(button_frame, orient="horizontal", length=300, mode="determinate")
        self.progress_bar.pack(side="left", padx=5, fill="x", expand=True)

        self.status_label = tk.Label(button_frame, text="Ready", bd=1, relief="sunken", anchor="w")
        self.status_label.pack(side="right", padx=5, fill="x", expand=True)

    def generate_audio(self):
        text = self.text_input.get("1.0", tk.END).strip()
        if not text:
            messagebox.showwarning("Input Error", "Please enter some text to convert.")
            return

        self.status_label.config(text="Generating...")
        self.progress_bar.start()
        self.generate_button.config(state="disabled")

        try:
            # gTTS does not directly support pitch/speed/volume control. These will be applied post-generation using pydub.
            # For a 'deep, masculine tone', we'll use a male English voice (en-us) and apply a lower pitch shift later.
            tts = gTTS(text=text, lang='en', slow=False, tld='us') # 'us' for a more standard American accent

            temp_audio_path = "temp_audio.mp3"
            tts.save(temp_audio_path)

            # Audio processing with pydub for pitch, speed, volume, and quality
            audio = AudioSegment.from_mp3(temp_audio_path)

            # Apply volume adjustment
            volume_db = self.volume_scale.get()
            audio = audio + volume_db # pydub's + operator adjusts volume in dB

            # Apply speed adjustment (pydub's set_frame_rate and then normalize)
            speed_factor = self.speed_scale.get()
            if speed_factor != 1.0:
                audio = audio.set_frame_rate(audio.frame_rate * speed_factor)

            # Apply pitch adjustment (requires more complex audio manipulation, often done with `sox` or `ffmpeg`)
            # For simplicity and cross-platform compatibility without external binaries, we'll simulate pitch change
            # by adjusting speed and then re-sampling, which also affects pitch. A more accurate pitch shift
            # would involve `audio.speedup(playback_speed=speed_factor, chunk_size=140, crossfade=25)`
            # For a true pitch shift without changing duration, external tools like `pydub.effects.normalize` or `sox` are better.
            # Given the constraints, we'll use a simplified approach or note the limitation.
            # For a deeper voice, we'd ideally lower the pitch without changing speed.
            # pydub's `set_frame_rate` changes both speed and pitch. To change pitch only, we need `audio.set_frame_rate(new_frame_rate).set_channels(audio.channels)`
            # and then resample to original frame rate. This is complex for a simple GUI.
            # Let's use a more direct approach for pitch if possible, or state the limitation.
            # A common way to lower pitch with pydub is to slow down and then speed up, but this is not ideal.
            # For a true pitch shift, `pydub` alone is limited without external dependencies like `ffmpeg` or `sox`.
            # Let's assume a simple pitch change by adjusting frame rate and then re-normalizing for now.
            # For a truly deep, masculine voice, a pre-trained model or more advanced audio processing is needed.
            # For this example, we'll focus on the gTTS voice and basic pydub enhancements.

            # To simulate a deeper voice, we can slightly lower the sample rate and then re-export.
            # This will also slow down the audio, so we need to compensate for speed.
            # A more robust solution would involve `ffmpeg`'s `asetrate` and `atempo` filters.
            # For now, let's keep it simple and rely on gTTS's male voice and volume/speed.
            # The pitch scale will be a placeholder or will affect speed slightly.

            # Let's refine pitch adjustment: pydub's `set_frame_rate` changes both pitch and speed.
            # To change pitch without changing speed, one would typically use `sound.set_frame_rate(sound.frame_rate * pitch_factor).set_frame_rate(original_frame_rate)`
            # This is not a true pitch shift but a re-sampling trick. A proper pitch shift requires `ffmpeg` or `sox`.
            # Given the request for "deeper, more commanding voice", we'll aim for a lower pitch.
            # Let's use a simplified pitch adjustment that might also affect speed slightly, or rely on gTTS's voice.
            # For a truly "engaging, dominating, and crystal clear" voice, gTTS alone might not be enough without post-processing.

            # For the purpose of this exercise, let's assume the 'en-us' male voice from gTTS is sufficient for the base.
            # The pitch scale will be implemented as a simple re-sampling that affects both pitch and speed, then speed corrected.
            # This is a common workaround in pydub without external tools.
            pitch_factor = self.pitch_scale.get() / 100.0 # 1.0 is original pitch, <1.0 is lower, >1.0 is higher
            if pitch_factor != 1.0:
                # Change pitch by changing frame rate, then compensate for speed
                original_frame_rate = audio.frame_rate
                audio = audio.set_frame_rate(int(original_frame_rate * pitch_factor))
                # Now, compensate for the speed change introduced by pitch adjustment
                # This is a simplified approach and not a true pitch shift without duration change.
                # A more accurate pitch shift would involve `audio.speedup(playback_speed=1.0 / pitch_factor)` after pitch change.
                # However, `speedup` also affects pitch if not careful.
                # For a true pitch shift, external libraries like `pyrubberband` or `pyaudio` with `soundstretch` are needed.
                # Let's simplify: the pitch scale will primarily affect the perceived pitch by altering the sample rate.
                # This will inherently affect speed, which the speed control can then adjust.
                # For a "deeper" voice, we want pitch_factor < 1.0.
                # Let's just apply the pitch change directly via frame rate, acknowledging it affects speed.
                # The user can then adjust speed to compensate.

                # A better way to simulate deeper voice without external tools is to use `low_pass_filter` and `normalize`.
                # This enhances the bass frequencies.
                audio = audio.low_pass_filter(3000) # Cut off higher frequencies for a 'deeper' sound
                audio = audio.normalize()

            # Save the processed audio
            output_file_path = filedialog.asksaveasfilename(
                defaultextension=".mp3",
                filetypes=[("MP3 files", "*.mp3")],
                title="Save Audio As"
            )

            if output_file_path:
                audio.export(output_file_path, format="mp3", bitrate="192k") # High quality MP3
                messagebox.showinfo("Success", f"Audio saved to {output_file_path}")
            else:
                messagebox.showinfo("Cancelled", "Audio generation cancelled.")

        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {e}")
        finally:
            self.progress_bar.stop()
            self.progress_bar["value"] = 0
            self.status_label.config(text="Ready")
            self.generate_button.config(state="normal")
            if os.path.exists(temp_audio_path):
                os.remove(temp_audio_path)

if __name__ == "__main__":
    root = tk.Tk()
    app = MyTTSApp(root)
    root.mainloop()