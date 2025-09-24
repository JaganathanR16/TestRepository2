'''
pytest test_words_to_speech.py

pip install gTTS
pip install playsound
pytest test_words_to_speech.py

'''

# from gtts import gTTS

# class TestAutomation:
#     def test_sound(self):
#         text = "Hello, this is a text to speech test."
#         tts = gTTS(text=text, lang='en')  # 'en' = English

#         tts.save("output.mp3")
#         print("Saved as output.mp3")

import pygame
import time

from gtts import gTTS
from playsound import playsound  # Import this to play audio

class TestAutomation:
    def test_words_to_speech_sound(self):
#To Save the Words to MP3 file        
        #text = "I have approved one successfully"  #Hello, this is a text to speech test one
        
        text = "Shiva sir All Given task are closed, could you please assign me another task sir"  #Hello, this is a text to speech test one
        tts = gTTS(text=text, lang='en')

        tts.save("D:\QA_Automation_Document\word_to_speech\output1.mp3")
        print("Saved as output1.mp3")

#To Play the saved mp3 file
        pygame.init()
        pygame.mixer.init()
        #pygame.mixer.music.load("output.mp3")
        pygame.mixer.music.load(r"D:\QA_Automation_Document\word_to_speech\output1.mp3")
        pygame.mixer.music.play()
        print("✅ MP3 is now playing...")

        # Wait while the music plays (adjust time as needed)
        time.sleep(5)