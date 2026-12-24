## FIR Bandpass Filter GUI
> **College team project, 2025.** In December 2026 I used Claude Code to fix a few bugs, add tests and update this README. The filter design is still the team's original.

A desktop app that reduces noise in speech recordings with a Finite Impulse Response (FIR) bandpass filter, designed with the Kaiser window method. By default it keeps 80 Hz to 6 kHz, so it removes low hum and high hiss and leaves the speech.

Users can load a `.wav` file, define the filter's parameters, process the audio, and then visualize the results. The application also allows for playback of both the original and filtered audio and saving the processed audio to a new file.

It's a three-person team project for the Digital Signal Processing course at Palestine Technical College (2025). This repo is a fork of [the team's original](https://github.com/ahmedjalambo-dev/fir_bandpass_filter_using_kaiser_window_gui), and the slides are in [Project-Report.pdf](Project-Report.pdf).

### 📱 Screenshot

<img width="1590" height="927" alt="image" src="https://github.com/user-attachments/assets/9d294085-3193-42a4-8c78-dd9fa701bf77" />


### ⚡ Features

  * **Load Audio:** Browse and load `.wav` audio files. The application reads the sample rate, mixes stereo down to mono, and converts 8, 16 and 32-bit or float audio to one format.
  * **Filter Parameter Control:** Interactively adjust filter parameters using sliders and entry boxes:
      * Lower Cutoff Frequency (Hz)
      * Upper Cutoff Frequency (Hz)
      * Transition Width (Hz)
      * Stopband Attenuation (dB)
  * **Kaiser Window Design:** Automatically calculates the required filter order (M) and beta parameter for the Kaiser window based on the specified parameters.
  * **Filter Application:** Applies the designed FIR filter to the audio data using a zero-phase `filtfilt` (forward-backward) filter to prevent phase distortion.
  * **Visual Analysis:** Generates a 3-panel Matplotlib plot embedded within the GUI:
    1.  **Original Audio Waveform** (zoomed)
    2.  **Filtered Audio Waveform** (zoomed)
    3.  **Filter Frequency Response** (in dB), showing the filter's shape, passband, and cutoff frequencies.
  * **Audio Playback:**
      * Play the original, unprocessed audio.
      * Play the newly filtered audio to hear the changes immediately.
      * Stop playback at any time.
  * **Save Filtered Audio:** Export the processed audio as a new `.wav` file.
  * **Threading:** Audio processing is run in a separate thread to prevent the GUI from freezing during computation.

### 🔧 How to Run

You need Python 3 with Tkinter. On Ubuntu and Debian, Tkinter is a separate package: `sudo apt install python3-tk`.

1.  **Install the libraries** in a virtual environment, from the project folder:

    ```sh
    python3 -m venv .venv
    source .venv/bin/activate    # on Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    ```

2.  **Run the app:**

    ```sh
    python .
    ```

3.  **Run the tests** (optional):

    ```sh
    python -m unittest
    ```

### 📌 Good to know

  * The filter only removes sound outside its band. Noise between 80 Hz and 6 kHz, such as other voices, stays.
  * `filtfilt` runs the filter twice, forward and backward, so the real attenuation in dB is double what the plot shows.
  * The upper cutoff must be below half the file's sample rate. For an 8 kHz recording, choose less than 4000 Hz.
  * A narrow transition width needs a long filter, so very short clips may be refused. A larger width helps.

### 📁 Project Structure

  * **`__main__.py`**: The main entry point for the application. It initializes the Tkinter root and the `FIRFilterGUI` class.
  * **`gui.py`**: The core of the application. This file defines the `FIRFilterGUI` class, which builds all Tkinter UI elements, manages user input, and coordinates calls to the logic, plotting, and audio utility modules.
  * **`filter_logic.py`**: Contains the core digital signal processing (DSP) functions:
      * `design_kaiser_bandpass_filter()`: Uses `scipy.signal.firwin` to design the filter coefficients based on user parameters.
      * `apply_fir_filter()`: Uses `scipy.signal.filtfilt` to apply the filter to the audio data.
  * **`plotting.py`**:
      * `generate_analysis_plot()`: Uses Matplotlib to create the 3-panel figure comparing original/filtered waveforms and showing the filter's frequency response (calculated with `scipy.signal.freqz`).
  * **`audio_utils.py`**:
      * Reads `.wav` files as mono audio between -1 and 1.
      * Manages all audio playback using `pygame.mixer`.
      * Handles saving the filtered audio to a `.wav` file using `scipy.io.wavfile.write`.
      * Manages the creation and cleanup of temporary files used for playback.
  * **`test_filter.py`**: Tests for the filter and for reading `.wav` files.


![Speech Noise Reduction through FIR Bandpass Filtering with Kaiser Window Method_page-0001](https://github.com/user-attachments/assets/ca7bedce-aedf-4c6f-847a-6c6d5af1f42d)
