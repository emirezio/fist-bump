![L’Inverno — Emir Ghasemi](docs/winter/assets/winter.png)

# Fist-Bump

**Pass a screenshot between two computers with a hand gesture.** Inspired by Huawei’s gesture sharing, Fist-Bump uses a webcam and a local network.

[Quick start](#requirements) · [Türkçe](README_TR.md) · [Listen to Copper in the Snow · 0:33](docs/winter/assets/copper.mp3)

> Use a trusted network and keep sensitive content off screen. This prototype sends screenshots without encryption or peer authentication.

![I · Allegro non molto](docs/winter/assets/I.svg)

**The camera watches.** OpenCV reads the webcam feed. [HandTracker](core/hand_detector.py) uses MediaPipe landmarks to distinguish an open hand from a fist.

![II · Largo](docs/winter/assets/II.svg)

**A one-second pause.** Open your hand at the receiving computer to start searching for a sender. At the sending computer, hold your hand open for at least a second, then close it. [Fist-Bump](main.py) captures the screen.

![III · Allegro](docs/winter/assets/III.svg)

**The image travels.** [NetworkHandler](core/network_manager.py) uses UDP for local discovery and TCP to transfer the screenshot. The transfer runs in a separate thread so the camera can keep watching.

<details>
<summary>About the music</summary>

*Copper in the Snow* is an original miniature in F minor inspired by Vivaldi’s *Winter*. [The Python score](docs/winter/conductor.py) uses NumPy to synthesize three movements. Run it separately to render a stereo WAV. The app itself does not play music.

</details>

---

## Features

- **Hand Gesture Detection**: Uses OpenCV and MediaPipe to detect whether a hand is open or closed.
- **File Sharing**:
  - **Send Files**: Automatically takes a screenshot and sends it when a specific gesture (closed fist) is detected.
  - **Receive Files**: Listens for incoming files when another gesture (open hand) is detected.
- **Directory Management**: Automatically creates directories for saving screenshots and received files.
- **Multithreaded Design**: Sending and receiving operations run in separate threads for efficiency.
- **Logging**: Configurable logging to track application behavior and errors.

---

## Requirements

- Python 3.7+
- OpenCV
- PyAutoGUI
- MediaPipe

### Install Dependencies
To install the required dependencies, run the following command:
```bash
pip install -r requirements.txt
```

---

## Usage

1. Clone the repository:
   ```bash
   git clone https://github.com/emirezio/fist-bump.git
   cd fist-bump
   ```

2. Run the main script:
   ```bash
   python main.py
   ```

3. By default, the script uses your primary webcam. You can modify the `cam` parameter in the `FistBump` class to use a different video source.

---

## How It Works

- The program uses a `HandTracker` class to identify hand landmarks and detect the openness or closedness of the hand.
- Based on the detected gestures:
  - Closing your fist after the one-second hold sends a screenshot to a discovered peer.
  - An **open hand** triggers the program to listen for incoming files.
- The `NetworkHandler` handles the sending and receiving of files over a local network.
- Logging and directory management are handled using the `Config` class for better modularity and debugging.

---

## Challenges & Future Goals

While the basic functionality is in place, there are areas where this project can be improved:

### Security
- **Encryption**: Currently, file transfers lack encryption. Implementing secure protocols (e.g., TLS or file encryption) is crucial.
- **Authentication**: Add mechanisms to ensure that files are only shared between trusted parties.

### Reliability
- **Error Handling**: Improve exception handling for network issues, file system errors, etc.
- **Robust Gesture Detection**: Enhance accuracy to reduce false positives.

### Expandability
- **New Features**: Explore additional gestures or extend functionality to include voice commands.
- **Cross-Platform Compatibility**: Ensure smooth operation on different operating systems and hardware configurations.

---

## Contributing

Contributions are highly encouraged! Here’s how you can help:

1. Fork the repository.
2. Create a branch for your feature or fix.
3. Commit your changes and push them to your fork.
4. Submit a pull request with a detailed explanation of your changes.

---

## Contact

If you have any questions or ideas, feel free to open an issue or contact me directly. Let’s make Fist-Bump better together!

---

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for more details.

---

## Acknowledgments

Special thanks to the open-source community and everyone who inspired this project by contributing to gesture recognition and file-sharing technologies. Your input is invaluable!

---

## Other Languages
- [Türkçe (README_TR.md)](README_TR.md)
