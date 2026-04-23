import sounddevice as sd
import numpy as np
import time
import subprocess


THRESHOLD = 0.5
DURATION = 0.2
COOLDOWN = 2

ARCHIVO = r"C:\Users\Administrator\Videos\Back-In-Black.mp4"

sd.default.device = 1

ultimo_trigger = 0

def detectar_sonido():
    audio = sd.rec(int(DURATION * 44100), samplerate=44100, channels=1)
    sd.wait()
    
    rms = np.sqrt(np.mean(audio**2))
    print("RMS:", rms)
    
    return rms > THRESHOLD

print("Escuchando...")

while True:
    if detectar_sonido():
        ahora = time.time()

        if ahora - ultimo_trigger > COOLDOWN:
            print("APLAUSO DETECTADO!")

            
            subprocess.Popen(
                f'"C:\\Program Files (x86)\\VideoLAN\\VLC\\vlc.exe" --one-instance --no-video-title-show "{ARCHIVO}"',
                shell=True
            )

            ultimo_trigger = ahora

        time.sleep(0.5)

    time.sleep(0.05)