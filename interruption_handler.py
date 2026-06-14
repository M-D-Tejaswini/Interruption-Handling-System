import time

tts_active = True

print("Assistant is speaking...")

time.sleep(5)

user_interrupts = True

if user_interrupts and tts_active:
    print({
        "interruption": True,
        "action": "pause_tts"
    })
else:
    print({
        "interruption": False,
        "action": "continue_tts"
    })