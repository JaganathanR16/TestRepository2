'''
pytest test_windows_sound.py
'''

import winsound

class TestAutomation:
    def test_sound(self):
        # Frequency in Hz (37 to 32,767)
        frequency = 1000  
        # Duration in milliseconds
        duration = 500  

        winsound.Beep(frequency, duration)
