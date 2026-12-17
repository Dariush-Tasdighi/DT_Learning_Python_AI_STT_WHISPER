# **************************************************
import whisper

from rich import print

from dt_utility import (
    clear_screen,
    display_main_divider,
    display_tiny_divider,
)

clear_screen()
display_main_divider()

print(f"Version of 'openai-whisper' package: {whisper.__version__}")
display_tiny_divider()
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
# > python -c "print('Hello, World!')"
# > python -c "import torch; print(torch.cuda.is_available())"
# **************************************************
# **************************************************
# **************************************************


# **************************************************
# **************************************************
# **************************************************
# Download: Ollama / Hugging Face

# Each Parameter

# 16FP: 16bit (2 Bytes) Floating Point
# 7B -> 14B Bytes VRAM -> 14GB Size (Download)

# 8INT/FP: 8bit (1 Byte) Integer / Floating Point
# 7B -> 7B Bytes VRAM -> 7GB Size (Download)

# 4INT: 4bit (0.5 Byte) Integer
# 7B -> 3.5B Bytes VRAM -> 3.5GB Size (Download)

# 2INT: 2bit (0.25 Byte) Integer
# 7B -> 1.75B Bytes VRAM -> 1.75GB Size (Download)
# **************************************************
# **************************************************
# **************************************************


# **************************************************
# import sys
# import time

# # NEW
# import torch
# import whisper

# from typing import (
#     Dict,
#     List,
#     Final,
# )

# from rich import print

# from dt_utility import (
#     clear_screen,
#     display_divider,
#     display_main_divider,
#     display_error_message,
#     check_file_exists_force,
# )

# # STT_MODEL_NAME: Final[str] = "tiny".replace(" ", "").lower()  # About 72 MB
# # STT_MODEL_NAME: Final[str] = "base".replace(" ", "").lower()  # About 140 MB - Default
# # STT_MODEL_NAME: Final[str] = "small".replace(" ", "").lower()  # About 460 MB
# # STT_MODEL_NAME: Final[str] = "medium".replace(" ", "").lower()  # About 1.4 GB
# # برای فارسی، دو مدل ذیل مناسب است
# # از قوی‌ترین مدل، کمی ضعیف تر! ولی با سایز خیلی کوچکتر
# # STT_MODEL_NAME: Final[str] = "turbo".replace(" ", "").lower()  # About 1.5 GB
# # STT_MODEL_NAME: Final[str] = "large".replace(" ", "").lower()  # About 2.9 GB - قوی‌ترین و بزرگ‌ترین مدل

# STT_TEMPRETURE: Final[float] = 0.0

# STT_VALID_AUDIO_FILE_EXTENSIONS: Final[List[str]] = [
#     "mp3".replace(" ", "").lower(),
#     "wav".replace(" ", "").lower(),
# ]

# # Step (1)
# STT_LANGUAGE: Final[str] = "en".replace(" ", "").lower()
# STT_MODEL_NAME: Final[str] = "tiny".replace(" ", "").lower()
# TEMP_AUDIO_FILE_PATH: Final[str] = "./speech_files/Alaki.mp3"

# # Step (2)
# # STT_LANGUAGE: Final[str] = "en".replace(" ", "").lower()
# # STT_MODEL_NAME: Final[str] = "tiny".replace(" ", "").lower()
# # TEMP_AUDIO_FILE_PATH: Final[str] = "./speech_files/Recording.txt"

# # Step (3)
# # STT_LANGUAGE: Final[str] = "en".replace(" ", "").lower()
# # STT_MODEL_NAME: Final[str] = "tiny".replace(" ", "").lower()
# # TEMP_AUDIO_FILE_PATH: Final[str] = "./speech_files/english.mp3"

# # Step (4)
# # STT_LANGUAGE: Final[str] = "fa".replace(" ", "").lower()
# # TEMP_AUDIO_FILE_PATH: Final[str] = "./speech_files/Recording.mp3"
# # STT_MODEL_NAME: Final[str] = "turbo".replace(" ", "").lower()


# def main() -> None:
#     """Main function"""

#     clear_screen()
#     display_main_divider()

#     # ********************
#     check_file_exists_force(file_path=TEMP_AUDIO_FILE_PATH)

#     file_extension: str = TEMP_AUDIO_FILE_PATH.split(sep=".")[-1].lower()
#     if file_extension not in STT_VALID_AUDIO_FILE_EXTENSIONS:
#         message: str = f"The file '{TEMP_AUDIO_FILE_PATH}' format is not valid"
#         raise Exception(message)
#     # ********************

#     # NEW
#     # device: str = "cpu"
#     device: str = "cuda" if torch.cuda.is_available() else "cpu"
#     print(f"Device: '{device}'")

#     # display_main_divider()  # For Debugging!
#     # print()  # For Debugging!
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

#     # NEW: Bad Practice
#     # model = whisper.load_model(name=STT_MODEL_NAME).to(device=device)

#     # NEW: Best Practice
#     model = whisper.load_model(
#         device=device,
#         name=STT_MODEL_NAME,
#     )

#     start_time: float = time.perf_counter()

#     response: Dict = model.transcribe(
#         fp16=fp16_enabled,
#         language=STT_LANGUAGE,
#         audio=TEMP_AUDIO_FILE_PATH,
#         temperature=STT_TEMPRETURE,
#     )

#     end_time: float = time.perf_counter()
#     elapsed_time: float = end_time - start_time

#     # Step (1)
#     print(response)
#     display_divider()

#     # Step (2)
#     # print(response["text"])  # Bad Practice
#     # print(response.get("text"))  # Semi Best Practice
#     # print(response.get("text", ""))  # Best Practice
#     # display_divider()

#     # Step (3)
#     # text: str = response.get("text", "")
#     # print(f"|{text}|")
#     # display_divider()

#     # Step (4)
#     # text: str = response.get("text", "")
#     # text = text.strip()
#     # print(f"|{text}|")
#     # display_divider()

#     print(f"Elapsed time: {elapsed_time:.2f} seconds")


# if __name__ == "__main__":
#     try:
#         main()
#         display_main_divider()
#         print()

#     except KeyboardInterrupt:
#         display_main_divider()
#         print()

#     except Exception as exception:
#         display_error_message(message=str(exception))
#         display_main_divider()
#         print()

#     finally:
#         pass
# **************************************************


# **************************************************
# import time
# import torch
# import whisper

# from typing import (
#     Dict,
#     List,
#     Final,
#     Tuple,
# )

# from rich import print

# from dt_utility import (
#     clear_screen,
#     format_seconds,
#     display_divider,
#     display_main_divider,
#     display_error_message,
#     check_file_exists_force,
# )

# STT_TEMPRETURE: Final[float] = 0.0

# STT_VALID_AUDIO_FILE_EXTENSIONS: Final[List[str]] = [
#     "mp3".replace(" ", "").lower(),
#     "wav".replace(" ", "").lower(),
# ]

# # Step (1)
# STT_LANGUAGE: Final[str] = "en".replace(" ", "").lower()
# STT_MODEL_NAME: Final[str] = "tiny".replace(" ", "").lower()
# TEMP_AUDIO_FILE_PATH: Final[str] = "./speech_files/Alaki.mp3"

# # Step (2)
# # STT_LANGUAGE: Final[str] = "en".replace(" ", "").lower()
# # STT_MODEL_NAME: Final[str] = "tiny".replace(" ", "").lower()
# # TEMP_AUDIO_FILE_PATH: Final[str] = "./speech_files/Recording.txt"

# # Step (3)
# # STT_LANGUAGE: Final[str] = "en".replace(" ", "").lower()
# # STT_MODEL_NAME: Final[str] = "tiny".replace(" ", "").lower()
# # TEMP_AUDIO_FILE_PATH: Final[str] = "./speech_files/english.mp3"

# # Step (4)
# # STT_LANGUAGE: Final[str] = "fa".replace(" ", "").lower()
# # TEMP_AUDIO_FILE_PATH: Final[str] = "./speech_files/Recording.mp3"
# # STT_MODEL_NAME: Final[str] = "turbo".replace(" ", "").lower()


# def transcribe(
#     notify: bool = True,
#     language: str = STT_LANGUAGE,
#     model_name: str = STT_MODEL_NAME,
#     tempreture: float = STT_TEMPRETURE,
#     audio_file_path: str = TEMP_AUDIO_FILE_PATH,
# ) -> Tuple[str, float]:
#     """Transcribe speech to text offline"""

#     # ********************
#     check_file_exists_force(file_path=audio_file_path)

#     file_extension: str = audio_file_path.split(sep=".")[-1].lower()
#     if file_extension not in STT_VALID_AUDIO_FILE_EXTENSIONS:
#         message: str = f"The file '{audio_file_path}' format is not valid"
#         raise Exception(message)
#     # ********************

#     if notify:
#         print("Transcribe Started...")

#     device: str = "cuda" if torch.cuda.is_available() else "cpu"
#     fp16_enabled: bool = True if device == "cuda" else False

#     model = whisper.load_model(
#         device=device,
#         name=model_name,
#     )

#     start_time: float = time.perf_counter()

#     response: Dict = model.transcribe(
#         fp16=fp16_enabled,
#         language=language,
#         audio=audio_file_path,
#         temperature=tempreture,
#     )

#     end_time: float = time.perf_counter()
#     elapsed_time: float = end_time - start_time

#     if notify:
#         print("Transcribe Finished.")

#     text: str = response.get("text", "").strip()

#     return text, elapsed_time


# def main() -> None:
#     """Main function"""

#     clear_screen()
#     display_main_divider()

#     # دو دستور ذیل لوس‌بازی است
#     # text: str
#     # elapsed_time: float
#     text, elapsed_time = transcribe()
#     formatted_elapsed_time: str = format_seconds(seconds=elapsed_time)

#     display_divider()
#     print(text)
#     display_divider()
#     print(f"Elapsed Time: {formatted_elapsed_time}")


# if __name__ == "__main__":
#     try:
#         main()
#         display_main_divider()
#         print()

#     except KeyboardInterrupt:
#         display_main_divider()
#         print()

#     except Exception as exception:
#         display_error_message(message=str(exception))
#         display_main_divider()
#         print()

#     finally:
#         pass
# **************************************************


# **************************************************
# from dt_utility import (
#     clear_screen,
#     format_seconds,
#     display_divider,
#     display_main_divider,
#     display_tiny_divider,
#     display_error_message,
# )

# from rich import print
# from dtx_whisper import transcribe


# def main() -> None:
#     """Main function"""

#     clear_screen()
#     display_main_divider()

#     formatted_elapsed_time: str
#     audio_file_path: str = "./speech_files/english.mp3"

#     text, elapsed_time = transcribe(audio_file_path=audio_file_path)
#     formatted_elapsed_time = format_seconds(seconds=elapsed_time)
#     display_divider()
#     print(text)
#     display_tiny_divider()
#     print(f"Elapsed Time: {formatted_elapsed_time}")

#     display_divider()

#     text, elapsed_time = transcribe(audio_file_path=audio_file_path)
#     formatted_elapsed_time = format_seconds(seconds=elapsed_time)
#     print(text)
#     display_tiny_divider()
#     print(f"Elapsed Time: {formatted_elapsed_time}")

#     display_divider()

#     text, elapsed_time = transcribe(audio_file_path=audio_file_path)
#     formatted_elapsed_time = format_seconds(seconds=elapsed_time)
#     print(text)
#     display_tiny_divider()
#     print(f"Elapsed Time: {formatted_elapsed_time}")


# if __name__ == "__main__":
#     try:
#         main()
#         display_main_divider()
#         print()

#     except KeyboardInterrupt:
#         display_main_divider()
#         print()

#     except Exception as exception:
#         display_error_message(message=str(exception))
#         display_main_divider()
#         print()

#     finally:
#         pass
# **************************************************


# **************************************************
# Logging Enabled
# **************************************************
# from dt_utility import (
#     clear_screen,
#     format_seconds,
#     display_divider,
#     display_main_divider,
#     display_error_message,
# )

# from rich import print
# from dtx_whisper import transcribe

# # Step (1)
# import os
# import logging

# # Step (2)
# from dtx_logging import setup_logging


# def main() -> None:
#     """Main function"""

#     clear_screen()
#     display_main_divider()

#     text, elapsed_time = transcribe()
#     formatted_elapsed_time: str = format_seconds(seconds=elapsed_time)

#     print(text)
#     display_divider()
#     print(f"Elapsed Time: {formatted_elapsed_time}")


# if __name__ == "__main__":
#     try:
#         # Step (3)
#         file_name: str = os.path.basename(p=__file__)
#         setup_logging(file_path=f"./{file_name}.log")
#         logger = logging.getLogger(name=__name__)

#         main()
#         display_main_divider()
#         print()

#     except KeyboardInterrupt:
#         display_main_divider()
#         print()

#     except Exception as exception:
#         display_error_message(message=str(exception))
#         display_main_divider()
#         print()

#     finally:
#         pass
# **************************************************
