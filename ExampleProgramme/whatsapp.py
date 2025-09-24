'''
pip install pywhatkit
python whatsapp.py
'''

import pywhatkit

# Send a WhatsApp message at specific time (24-hour format)
pywhatkit.sendwhatmsg(
    phone_no="+919731449433",           # Replace with recipient's number
    message="Hello, this is an automated message from Python!",
    time_hour=12,                       # Hour (24-hr format)
    time_min=30                         # Minute
)
