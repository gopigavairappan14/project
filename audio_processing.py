import librosa
import numpy as np

def confidence_score(audio_path):
    y, sr = librosa.load(audio_path)
    energy = np.mean(librosa.feature.rms(y=y))

    if energy > 0.05:
        return 80
    elif energy > 0.03:
        return 60
    else:
        return 40