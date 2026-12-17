"""
Dariush Tasdighi - Custom 'openai-whisper' Package Module
"""

from __future__ import annotations

import time
import torch
import logging
import whisper

from typing import (
    Dict,
    List,
    Final,
    Tuple,
)

from whisper import Whisper
from functools import cache

from dt_utility import (
    check_file_exists_force,
    prevent_direct_execution,
)

__version__ = "1.1.0"

TEMP_AUDIO_FILE_PATH: Final[str] = "./temp.wav"
# TEMP_AUDIO_FILE_PATH: Final[str] = "./temp.mp3"

STT_VALID_AUDIO_FILE_EXTENSIONS: Final[List[str]] = [
    "mp3".replace(" ", "").lower(),
    "wav".replace(" ", "").lower(),
]

STT_TEMPRETURE: Final[float] = 0.0

STT_LANGUAGE: Final[str] = "en".replace(" ", "").lower()
STT_MODEL_NAME: Final[str] = "tiny".replace(" ", "").lower()

# STT_LANGUAGE: Final[str] = "fa".replace(" ", "").lower()
# STT_MODEL_NAME: Final[str] = "turbo".replace(" ", "").lower()

logger = logging.getLogger(name=__name__)
logger.addHandler(hdlr=logging.NullHandler())


@cache
def get_device() -> str:
    """Get the device for running the model"""

    print("'get_device()' called")  # For Debugging!

    result: str = "cuda" if torch.cuda.is_available() else "cpu"
    return result


@cache
def _get_model(model_name: str = STT_MODEL_NAME) -> Whisper:
    """Get the Whisper model"""

    print("'_get_model()' called")  # For Debugging!

    device: str = get_device()

    model = whisper.load_model(
        device=device,
        name=model_name,
    )

    return model


def transcribe(
    language: str = STT_LANGUAGE,
    model_name: str = STT_MODEL_NAME,
    tempreture: float = STT_TEMPRETURE,
    audio_file_path: str = TEMP_AUDIO_FILE_PATH,
) -> Tuple[str, float]:
    """Offline transcribe speech to text"""

    # ********************
    check_file_exists_force(file_path=audio_file_path)

    file_extension: str = audio_file_path.split(sep=".")[-1].lower()
    if file_extension not in STT_VALID_AUDIO_FILE_EXTENSIONS:
        message: str = f"The file '{audio_file_path}' format is not valid"
        raise Exception(message)
    # ********************

    logger.debug(msg=f"Whisper Model: '{model_name}' - Transcribe started...")

    device: str = get_device()
    model = _get_model(model_name=model_name)
    fp16_enabled: bool = True if device == "cuda" else False

    start_time: float = time.perf_counter()

    response: Dict = model.transcribe(
        fp16=fp16_enabled,
        language=language,
        audio=audio_file_path,
        temperature=tempreture,
    )

    end_time: float = time.perf_counter()
    elapsed_time: float = end_time - start_time

    logger.debug(msg=f"Whisper Model: '{model_name}' - Transcribe finished.")

    text: str = response.get("text", "").strip()

    return text, elapsed_time


if __name__ == "__main__":
    prevent_direct_execution()
