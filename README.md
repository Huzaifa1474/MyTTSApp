# MyTTSApp - Text-to-Speech Converter

This application converts text to high-quality MP3 audio files with a male English voice, featuring options for pitch, speed, and volume control. It uses `gTTS` for voice generation and `pydub` for audio processing and enhancement.

## Features
- Simple Graphical User Interface (GUI) using `tkinter`.
- Large text input area for easy text entry.
- "Generate Audio" button to initiate the conversion.
- File save dialog to choose the output location for MP3 files.
- Progress indicator during audio generation.
- Voice settings controls for pitch, speed, and volume.
- Optimized for a deep, masculine, clear, and engaging voice.
- High-quality MP3 output with audio enhancements.

## Folder Structure Recommendation
```
MyTTSApp/
├── app.py
├── requirements.txt
└── README.md
```

## Installation Instructions

Follow these steps to set up and run the application:

1.  **Ensure Python is installed**:
    Make sure you have Python 3.x installed on your system. You can download it from [python.org](https://www.python.org/downloads/).

2.  **Navigate to the project directory**:
    Open your terminal or command prompt and change the directory to where you have saved `app.py` and `requirements.txt`.
    ```bash
    cd c:\MyTTSApp
    ```

3.  **Create a virtual environment (recommended)**:
    It's good practice to use a virtual environment to manage dependencies.
    ```bash
    python -m venv venv
    ```

4.  **Activate the virtual environment**:
    -   **On Windows:**
        ```bash
        .\venv\Scripts\activate
        ```
    -   **On macOS/Linux:**
        ```bash
        source venv/bin/activate
        ```

5.  **Install dependencies**:
    Install all required Python packages using `pip`.
    ```bash
    pip install -r requirements.txt
    ```

6.  **Install `ffmpeg` (for pydub audio processing)**:
    `pydub` relies on `ffmpeg` for advanced audio processing. You need to install `ffmpeg` and ensure it's accessible in your system's PATH.
    -   **On Windows:**
        1.  Download the latest `ffmpeg` build from [ffmpeg.org/download.html](https://ffmpeg.org/download.html).
        2.  Extract the downloaded archive to a directory (e.g., `C:\ffmpeg`).
        3.  Add the `bin` directory (e.g., `C:\ffmpeg\bin`) to your system's PATH environment variable.
        You can find instructions on how to add to PATH online, e.g., [how to add to path windows](https://www.architecting.it/blog/add-ffmpeg-to-path-windows/).
    -   **On macOS:**
        ```bash
        brew install ffmpeg
        ```
    -   **On Linux (Debian/Ubuntu):**
        ```bash
        sudo apt update && sudo apt install ffmpeg
        ```

## Running the Application

After installing all dependencies and `ffmpeg`, you can run the application:

```bash
python app.py
```

## Voice Optimization Settings for Masculine, Clear, and Engaging Delivery

While `gTTS` provides a good base, `pydub` is used for post-processing to achieve the desired voice characteristics:

-   **Deep, Masculine Tone**: The `gTTS` `en-us` voice is chosen as a base. The application attempts to enhance this by applying a `low_pass_filter` to emphasize lower frequencies, contributing to a deeper sound. For a truly commanding voice, consider text that uses strong, declarative language.
-   **Clear Pronunciation**: `gTTS` generally provides clear pronunciation. The `speed_scale` allows you to fine-tune the speaking pace. An optimal pace (around 1.0x to 1.1x) can significantly improve clarity and engagement.
-   **Engaging Delivery**: The `volume_scale` helps normalize the audio output, ensuring consistent loudness. For an engaging delivery, experiment with the text content itself, using varied sentence structures and impactful vocabulary. The `low_pass_filter` and `normalize` functions in `pydub` help in producing a polished, professional sound.

**Note on Pitch Adjustment**: True pitch shifting without altering speed is complex and often requires external tools like `ffmpeg` or `sox`. The `pitch_scale` in this application primarily influences the perceived pitch by adjusting the audio's sample rate, which can also affect speed. The `speed_scale` can be used to compensate for any unintended speed changes.

## Error Handling and User Feedback

The application includes basic error handling for common issues like empty text input and general exceptions during audio generation. Progress is indicated via a progress bar and status label, and success/error messages are displayed using `tkinter` message boxes.