### Project Overview
 # Interruption Handling System

A real-time voice assistant interruption handling system that detects when a user starts speaking while the AI assistant is actively responding through Text-to-Speech (TTS).

The system immediately pauses ongoing speech playback and switches to listening mode, enabling natural and human-like conversations without overlapping speech.

This project demonstrates real-time speech detection, state management, event handling, and voice assistant workflow integration.

### Features
- Real-time interruption detection
- Text-to-Speech (TTS) monitoring
- Automatic TTS pause/stop functionality
- Voice Activity Detection (VAD)
- Listening mode activation
- Reduced speech overlap
- Low-latency response handling
- Integration-ready architecture

### Problem Statement
Traditional voice assistants continue speaking even when users try to interrupt them. This creates overlapping conversations and poor user experience.
The goal of this project is to detect user speech during active TTS playback and immediately transfer control from speaking mode to listening mode.

### System Architecture
User Speech
      │
      ▼
Voice Activity Detection
      │
      ▼
Is TTS Active?
      │
   Yes ▼
Interruption Detected
      │
      ▼
Pause / Stop TTS
      │
      ▼
Switch to Listening Mode

### Technologies Used
 ## Programming Language
- Python 3

 ## Libraries
- SpeechRecognition
- PyAudio
- WebRTC VAD
- NumPy
- Threading
- Queue

## Tools
- VS Code
- GitHub

### Project Workflow
1. Assistant starts speaking using TTS.
2. System continuously monitors microphone input.
3. Voice Activity Detection analyzes audio frames.
4. User speech is detected.
5. Interruption event is triggered.
6. TTS playback is paused/stopped.
7. System switches to listening mode.
8. User input is processed.

### Example Output
Assistant:
"Your appointment is scheduled for tomorrow."
User:
"Wait, can you repeat that?"
System Response:
{
    "interruption": true,
    "action": "pause_tts"
}

### Results
-Successfully detected user interruptions during active TTS playback.
- Reduced overlapping conversations.
- Improved conversational experience.
- Achieved real-time response handling.
- Demonstrated effective state management.
- Enabled seamless transition between speaking and listening modes.

### Skills Demonstrated
- Python Programming
- Real-Time Event Handling
- Voice Activity Detection
- Speech Processing
- State Management
- Threading
- Problem Solving
- Software Development

### Future Enhancements
- Support for multiple languages
- Noise cancellation integration
- AI-powered interruption prediction
- Advanced speech recognition
- Cloud deployment support
- Integration with virtual assistants

### About Me
  ## Author
Dimple Tejaswini Mavuri
B.Tech Electronics and Communication Engineering

Skills:
- Python
- SQL
- Power BI
- Excel
- Data Analysis

GitHub:
https://github.com/M-D-Tejaswini
               
