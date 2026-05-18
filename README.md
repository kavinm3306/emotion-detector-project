# oaqjp-final-project-emb-ai

## Overview

This project is an AI-based Emotion Detection web application developed using Python and Flask.
The application analyzes text entered by the user and identifies emotions such as:

* Joy
* Anger
* Disgust
* Fear
* Sadness

It also determines the dominant emotion from the given statement.

---

## Features

* Emotion analysis from user text
* Dominant emotion detection
* Flask web interface
* Error handling for blank input
* Unit testing support
* Static code analysis using pylint

---

## Technologies Used

* Python
* Flask
* Requests
* Pylint
* HTML/CSS

---

## Project Structure

```bash
EmotionDetection/
│
├── EmotionDetection/
│   ├── __init__.py
│   └── emotion_detection.py
│
├── server.py
├── test_emotion_detection.py
├── templates/
├── static/
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/kavinm3306/emotion-detector-project.git
```

Move into the project folder:

```bash
cd emotion-detector-project
```

Create virtual environment:

```bash
python -m venv venv
```

Activate virtual environment:

### Windows

```bash
venv\Scripts\activate
```

Install required packages:

```bash
pip install flask requests pylint
```

---

## Running the Application

Start the Flask server:

```bash
python server.py
```

Open browser:

```bash
http://127.0.0.1:5000
```

---

## Running Unit Tests

```bash
python test_emotion_detection.py
```

---

## Static Code Analysis

```bash
pylint server.py
```

---

## Author

Kavin M
