# AI Powered Harassment Prevention System

This system is a dual-module prototype designed to detect and prevent harassment in real-time. It combines a **Social Media Harassment Shield** for text-based platforms and a **Real-Time Risk Predictor** for physical environments.

## Features

1. **Social Media Shield**
   - Natural Language Processing (NLP) to detect toxic, abusive language.
   - Filters harmful messages in real-time.
   - Detects "Coordinated Bullying" (multiple users attacking a single target simultaneously).
   - Contextual mental health support suggestions for targets.
   
2. **Real-Time Risk Predictor**
   - Analyzes simulated audio distress signals (volume, pitch).
   - Analyzes simulated aggressive physical body language patterns.
   - Uses proximity metrics to measure spatial threats.
   - Auto-triggers alerts (SMS Simulation/Location Sharing) when danger levels cross escalation thresholds.

## Installation Instructions

1. **Prerequisites**
   - It is highly recommended to use **Python 3.10** or **Python 3.11** for maximum compatibility.

2. **Clone/Open the Project**
   - Open your terminal and navigate to this project folder.

3. **Install Dependencies**
   - Run the following command in your terminal to install the necessary libraries:
   ```cmd
   python -m pip install -r requirements.txt
   ```

## Running the Application

This prototype runs on Streamlit to provide an interactive web dashboard. 

**To Start the Dashboard:**
Run this command in your terminal:
```cmd
python -m streamlit run app.py
```

*Note: The `-m` flag is included to ensure that if `streamlit` is not on your Windows PATH variable, Python will still find it and run the script correctly.*

## Usage

Once Streamlit launches the app in your browser:

- **Tab 1: Social Media Shield** 
  - Simulate an incoming message by typing a username and message content.
  - The system will allow or block the message based on its toxicity score.
  - Sending multiple toxic messages rapidly simulates "Coordinated Bullying".

- **Tab 2: Real-Time Risk Predictor**
  - Use the Sensor Simulators to adjust incoming physical data (Proximity, Audio Volume, Body Language).
  - Click "Analyze Current Environment" to see how the mathematical model fuses these inputs to calculate an imminent danger percentage.

- **Tab 3: Dashboard**
  - Review the overall system analytics log.
