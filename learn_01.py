# **************************************************
import whisper

from rich import print
from dt_utility import (
    clear_screen,
    display_divider,
    display_main_divider,
)

clear_screen()
display_main_divider()
print(f"Version of 'openai-whisper' package: {whisper.__version__}")
display_divider()
print(f"Version of 'openai-whisper' package: {whisper.version.__version__}")
display_main_divider()
print()
# **************************************************


# **************************************************
# import torch

# from rich import print
# from dt_utility import (
#     clear_screen,
#     display_divider,
#     display_main_divider,
# )

# clear_screen()

# display_main_divider()
# print(f"Torch Version               : {torch.__version__}")
# print(f"Torch Version Cuda          : {torch.version.cuda}")
# print(f"Torch Cuda is Available     : {torch.cuda.is_available()}")
# print(f"Torch Backends Cuda Version : {torch.backends.cudnn.version()}")
# display_divider()
# if torch.cuda.is_available():
#     print(f"Torch Cuda Device Name      : {torch.cuda.get_device_name(0)}")
#     print(f"Torch Cuda Device Capability: {torch.cuda.get_device_capability(0)}")
# display_main_divider()
# print()
# **************************************************


# **************************************************
# **************************************************
# **************************************************
# Download: Ollama / Hugging Face

# Each Parameter: 16bit (2 Bytes) Floating Point

# 7B ~ 7GB Download / Size -> 14GB VRAM

# 8bit (1 Bytes) Floating Point
# 7B ~ 7GB Download -> 7GB VRAM

# 4bit (1 Bytes) Floating Point
# 7B ~ 7GB Download -> 3.5GB VRAM

# 2bit (1 Bytes) Floating Point
# 7B ~ 7GB Download -> 1.5GB VRAM
# **************************************************
# **************************************************
# **************************************************


# **************************************************
# import os
# import sys
# import time

# # NEW
# import torch
# import whisper

# from rich import print
# from typing import Final

# from dt_utility import (
#     clear_screen,
#     display_divider,
#     display_main_divider,
#     display_error_message,
# )

# STT_LANGUAGE: Final[str] = "en".replace(" ", "").lower()
# STT_MODEL_NAME: Final[str] = "tiny".replace(" ", "").lower()  # About 72 MB
# TEMP_AUDIO_FILE_PATH: Final[str] = "./speech_files/english.mp3"

# # STT_MODEL_NAME: Final[str] = "base".replace(" ", "").lower()  # About 140 MB - Default
# # STT_MODEL_NAME: Final[str] = "small".replace(" ", "").lower()  # About 460 MB
# # STT_MODEL_NAME: Final[str] = "medium".replace(" ", "").lower()  # About 1.4 GB
# # STT_MODEL_NAME: Final[str] = "large".replace(" ", "").lower()  # About 2.9 GB - قوی‌ترین و بزرگ‌ترین مدل

# # STT_LANGUAGE: Final[str] = "fa".replace(" ", "").lower()
# # # از قوی‌ترین مدل، کمی ضعیف تر! ولی با سایز کوچکتر
# # STT_MODEL_NAME: Final[str] = "turbo".replace(" ", "").lower()  # About 1.5 GB
# # TEMP_AUDIO_FILE_PATH: Final[str] = "./speech_files/Recording.mp3"

# STT_TEMPRETURE: Final[float] = 0.0
# STT_VALID_AUDIO_FILE_EXTENSIONS: Final[list[str]] = [
#     "mp3".replace(" ", "").lower(),
#     "wav".replace(" ", "").lower(),
# ]


# def main() -> None:
#     """
#     Main function
#     """

#     clear_screen()
#     display_main_divider()

#     # ********************
#     message: str

#     if not os.path.exists(path=TEMP_AUDIO_FILE_PATH):
#         message = f"File '{TEMP_AUDIO_FILE_PATH}' not found"
#         raise Exception(message)

#     if not os.path.isfile(path=TEMP_AUDIO_FILE_PATH):
#         message = f"File '{TEMP_AUDIO_FILE_PATH}' not found"
#         raise Exception(message)

#     file_extension: str = TEMP_AUDIO_FILE_PATH.split(sep=".")[-1].lower()
#     if file_extension not in STT_VALID_AUDIO_FILE_EXTENSIONS:
#         message: str = f"The '{TEMP_AUDIO_FILE_PATH}' file format is not valid"
#         raise Exception(message)
#     # ********************

#     # NEW
#     device: str = "cpu"
#     # device: str = "cuda" if torch.cuda.is_available() else "cpu"
#     print(f"Device: '{device}'")
#     # sys.exit(0)  # For Debugging!
#     display_divider()

#     # ********************
#     # NEW
#     # Warning: FP16 is not supported on CPU; using FP32 instead
#     # ********************
#     # fp16_enabled: bool = False
#     # if device == "cuda":
#     #     fp16_enabled = True
#     # ********************
#     fp16_enabled: bool = True if device == "cuda" else False
#     # ********************

#     # NEW
#     # model = whisper.load_model(name=STT_MODEL_NAME).to(device=device)

#     # NEW: Best Practice
#     model = whisper.load_model(
#         device=device,
#         name=STT_MODEL_NAME,
#     )

#     start_time: float = time.perf_counter()

#     response: dict = model.transcribe(
#         fp16=fp16_enabled,
#         language=STT_LANGUAGE,
#         audio=TEMP_AUDIO_FILE_PATH,
#         temperature=STT_TEMPRETURE,
#     )

#     end_time: float = time.perf_counter()
#     elapsed_time: float = end_time - start_time

#     # print(response)
#     # display_divider()

#     # print(response["text"])  # Bad Practice
#     # print(response.get("text"))  # Best Practice
#     print(response.get("text", ""))  # Best Practice
#     display_divider()
#     text: str = response.get("text", "")
#     print(f"|{text}|")
#     display_divider()
#     text = text.strip()
#     print(f"|{text}|")
#     display_divider()
#     print(f"Elapsed time: {elapsed_time:.2f} seconds")


# if __name__ == "__main__":
#     try:
#         main()

#     except KeyboardInterrupt:
#         pass

#     except Exception as exception:
#         display_divider()
#         display_error_message(message=str(exception))

#     finally:
#         display_main_divider()
#         print()
# **************************************************


# **************************************************
# import os
# import time
# import torch
# import whisper

# from rich import print
# from typing import Final

# from dt_utility import (
#     clear_screen,
#     format_seconds,
#     display_divider,
#     display_main_divider,
#     display_error_message,
# )

# STT_LANGUAGE: Final[str] = "en".replace(" ", "").lower()
# STT_MODEL_NAME: Final[str] = "tiny".replace(" ", "").lower()
# TEMP_AUDIO_FILE_PATH: Final[str] = "./speech_files/english.mp3"

# # STT_LANGUAGE: Final[str] = "fa".replace(" ", "").lower()
# # STT_MODEL_NAME: Final[str] = "turbo".replace(" ", "").lower()
# # TEMP_AUDIO_FILE_PATH: Final[str] = "./speech_files/Recording.mp3"

# STT_TEMPRETURE: Final[float] = 0.0
# STT_VALID_AUDIO_FILE_EXTENSIONS: Final[list[str]] = [
#     "mp3".replace(" ", "").lower(),
#     "wav".replace(" ", "").lower(),
# ]


# def transcribe(
#     notify: bool = True,
#     language: str = STT_LANGUAGE,
#     model_name: str = STT_MODEL_NAME,
#     tempreture: float = STT_TEMPRETURE,
#     audio_file_path: str = TEMP_AUDIO_FILE_PATH,
# ) -> tuple[str, float]:
#     """
#     Transcribe speech to text offline
#     """

#     if notify:
#         print("Transcribe Started...")

#     start_time: float = time.perf_counter()

#     # ********************
#     message: str

#     if not os.path.exists(path=audio_file_path):
#         message = f"File '{audio_file_path}' not found"
#         raise Exception(message)

#     if not os.path.isfile(path=audio_file_path):
#         message = f"File '{audio_file_path}' not found"
#         raise Exception(message)

#     file_extension: str = audio_file_path.split(sep=".")[-1].lower()
#     if file_extension not in STT_VALID_AUDIO_FILE_EXTENSIONS:
#         message: str = f"The '{audio_file_path}' file format is not valid"
#         raise Exception(message)
#     # ********************

#     device: str = "cuda" if torch.cuda.is_available() else "cpu"
#     fp16_enabled: bool = True if device == "cuda" else False

#     model = whisper.load_model(
#         device=device,
#         name=model_name,
#     )

#     response: dict = model.transcribe(
#         fp16=fp16_enabled,
#         language=language,
#         audio=audio_file_path,
#         temperature=tempreture,
#     )

#     text: str = str(response.get("text", "")).strip()

#     end_time: float = time.perf_counter()
#     elapsed_time: float = end_time - start_time

#     if notify:
#         print("Transcribe Finished.")

#     return text, elapsed_time


# def main() -> None:
#     """
#     Main function
#     """

#     clear_screen()
#     display_main_divider()

#     text, elapsed_time = transcribe()
#     formatted_elapsed_time: str = format_seconds(seconds=elapsed_time)

#     display_divider()
#     print(text)
#     display_divider()
#     print(f"Elapsed Time: {formatted_elapsed_time}")


# if __name__ == "__main__":
#     try:
#         main()

#     except KeyboardInterrupt:
#         pass

#     except Exception as exception:
#         display_divider()
#         display_error_message(message=str(exception))

#     finally:
#         display_main_divider()
#         print()
# **************************************************


# **************************************************
# from rich import print
# from dt_utility import (
#     clear_screen,
#     format_seconds,
#     display_divider,
#     display_main_divider,
#     display_error_message,
# )
# from dtx_whisper import transcribe


# def main() -> None:
#     """
#     Main function
#     """

#     clear_screen()
#     display_main_divider()

#     text, elapsed_time = transcribe()
#     formatted_elapsed_time: str = format_seconds(seconds=elapsed_time)

#     print(text)
#     display_divider()
#     print(f"Elapsed Time: {formatted_elapsed_time}")


# if __name__ == "__main__":
#     try:
#         main()

#     except KeyboardInterrupt:
#         pass

#     except Exception as exception:
#         display_divider()
#         display_error_message(message=str(exception))

#     finally:
#         display_main_divider()
#         print()
# **************************************************


# **************************************************
# Logging Enabled
# **************************************************
# from rich import print
# from dt_utility import (
#     clear_screen,
#     format_seconds,
#     display_divider,
#     display_main_divider,
#     display_error_message,
# )
# from dtx_whisper import transcribe

# # Step (1)
# import os
# import logging

# # Step (2)
# from dtx_logging import setup_logging


# def main() -> None:
#     """
#     Main function
#     """

#     clear_screen()
#     display_main_divider()

#     text, elapsed_time = transcribe()
#     formatted_elapsed_time: str = format_seconds(seconds=elapsed_time)

#     display_divider()
#     print(text)
#     display_divider()
#     print(f"Elapsed Time: {formatted_elapsed_time}")


# if __name__ == "__main__":
#     try:
#         # Step (3)
#         file_name: str = os.path.basename(p=__file__)
#         setup_logging(file_path=f"./{file_name}.log")

#         # Step (4)
#         logger = logging.getLogger(name=__name__)

#         main()

#     except KeyboardInterrupt:
#         pass

#     except Exception as exception:
#         display_divider()
#         # Step (5)
#         logger.error(msg=exception)
#         #
#         display_error_message(message=str(exception))

#     finally:
#         display_main_divider()
#         print()
# **************************************************
