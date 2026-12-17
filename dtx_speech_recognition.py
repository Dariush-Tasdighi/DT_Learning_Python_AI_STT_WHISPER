"""
Dariush Tasdighi - Custom 'SpeechRecognition' Package Module
"""

from __future__ import annotations

import logging
import speech_recognition as sr

from typing import Final
from speech_recognition import AudioData
from dt_utility import prevent_direct_execution

__version__ = "1.0.4"

MICROPHONE_DURATION: Final[int] = 1
MICROPHONE_DEVICE_INDEX: Final[int] = 1
MICROPHONE_CHUNK_SIZE: Final[int] = 1_024
MICROPHONE_SAMPLE_RATE: Final[int] = 16_000
MICROPHONE_PAUSE_THRESHOLD: Final[float] = 2.0
MICROPHONE_PHRASE_TIME_LIMIT: Final[float] = 30.0

TEMP_AUDIO_FILE_PATH: Final[str] = "./temp.wav"

logger = logging.getLogger(name=__name__)
logger.addHandler(hdlr=logging.NullHandler())


def listen(audio_file_path: str = TEMP_AUDIO_FILE_PATH) -> None:
    """Listen to microphone and save audio to file function."""

    logger.debug(msg="Listening Started...")

    print("Listening...")

    with sr.Microphone(
        chunk_size=MICROPHONE_CHUNK_SIZE,
        sample_rate=MICROPHONE_SAMPLE_RATE,
        device_index=MICROPHONE_DEVICE_INDEX,
    ) as microphone:
        recognizer = sr.Recognizer()

        recognizer.pause_threshold = MICROPHONE_PAUSE_THRESHOLD
        recognizer.adjust_for_ambient_noise(
            source=microphone,
            duration=MICROPHONE_DURATION,
        )

        audio: AudioData = recognizer.listen(
            source=microphone,
            phrase_time_limit=MICROPHONE_PHRASE_TIME_LIMIT,
        )

        data: bytes = audio.get_wav_data()

        logger.debug(msg="Listening Finished.")
        logger.debug(msg="Writting to File Started...")

        with open(file=audio_file_path, mode="wb") as file:
            file.write(data)

        logger.debug(msg="Writting to File Finished.")


if __name__ == "__main__":
    prevent_direct_execution()
