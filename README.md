Voice File Mover (Web Version)

This is a Python project that provides a simple web interface (HTML/CSS/JS) to view two directories and move files between them using voice commands in your browser.

Features

Displays the contents of two separate directories (directory_a and directory_b) in real-time.

Uses your browser's built-in Speech Recognition API to listen for voice commands.

Moves files from left-to-right or right-to-left based on commands.

A Python Flask server manages the file operations in the background.

How to Install

Save the files:

Save server.py, index.html, and requirements.txt in a new project folder.

Create a virtual environment (Recommended):

python -m venv venv
source venv/bin/activate  # On Windows, use `venv\Scripts\activate`


Install the required libraries:

pip install -r requirements.txt


How to Run

Start the backend server:

Make sure your microphone is connected and working.

Run the server.py script:

python server.py


The terminal will show that the server is running (e.g., Running on http://127.0.0.1:5000). This server is now managing your files.

Open the frontend:

Open your web browser (Chrome, Edge, or Safari are recommended for best Web Speech API support).

Go to the address: https://www.google.com/search?q=http://127.0.0.1:5000

Use the App:

The application window will open in your browser.

Allow the page to access your microphone if prompted.

Click the "Start Listening" button. The status will change to "Listening...".

Speak your command.

Voice Commands

Wait for the "Listening..." status to appear, then speak clearly into your microphone.

"Move [filename] to right"

Example: "Move sample1.txt to right"

This will move the file from directory_a to directory_b.

"Move [filename] to left"

Example: "Move document.pdf to left"

This will move the file from directory_b to directory_a.

You must say the full filename, including the extension (e.g., ".txt", ".pdf"). The GUI will update automatically.