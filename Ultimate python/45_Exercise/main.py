# Text to Speech

import pyttsx3

# Initialize speech engine
engine = pyttsx3.init('sapi5')

# Set speech properties
engine.setProperty('rate', 170)      # Speaking speed
engine.setProperty('volume', 1.0)    # Volume (0.0 to 1.0)

# Select voice
voices = engine.getProperty('voices')

for i, voice in enumerate(voices):
    print(i, voice.name, voice.id)

engine.setProperty('voice', voices[0].id)

# Convert text to speech
text = '''
	Hello, welcome to Python text to speech
  In this module you are going learn about how to do text to speech interactions.

'''
engine.say(text)
engine.runAndWait()
