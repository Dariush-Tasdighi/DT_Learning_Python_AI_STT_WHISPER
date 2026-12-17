# **************************************************
from rich import print

from dt_utility import (
    clear_screen,
    display_main_divider,
)

import speech_recognition as sr

clear_screen()
display_main_divider()

print(f"Version of 'speech_recognition' package: {sr.__version__}")

display_main_divider()
print()
# **************************************************


# **************************************************
# Error: AttributeError: Could not find PyAudio; check installation
# > python -m pip install -U PyAudio
# **************************************************
# from rich import print
# from typing import List

# from dt_utility import (
#     clear_screen,
#     display_main_divider,
# )

# import speech_recognition as sr

# clear_screen()
# display_main_divider()

# microphone_names: List = sr.Microphone.list_microphone_names()

# # for name in microphone_names:
# # for index, name in enumerate(iterable=microphone_names, start=1):
# for index, name in enumerate(iterable=microphone_names, start=0):
#     fixed_name: str = str(name).replace("\r", "").replace("\n", "").ljust(80, " ")
#     message: str = f"Name: {fixed_name} - Index: {index}"
#     print(message)

# display_main_divider()
# print()
# **************************************************


# **************************************************
# from rich import print
# from typing import Final

# from dt_utility import (
#     clear_screen,
#     display_main_divider,
# )

# import speech_recognition as sr
# from speech_recognition import AudioData

# # Note: Sample Rate: 16_000, Mono, 16-bit PCM, WAV -> Transcription Accuracy: 95%+

# MICROPHONE_DURATION: Final[int] = 1
# MICROPHONE_DEVICE_INDEX: Final[int] = 1
# MICROPHONE_CHUNK_SIZE: Final[int] = 1_024
# MICROPHONE_SAMPLE_RATE: Final[int] = 16_000  # 16_000, 24_000, 44_100, 48_000, ...

# TEMP_AUDIO_FILE_PATH: Final[str] = "./speech_files/LiveRecording_01.wav"

# clear_screen()
# display_main_divider()

# # file = open(...)       -> Bad Practice
# # with open(...) as file -> Best Practice

# with sr.Microphone(
#     chunk_size=MICROPHONE_CHUNK_SIZE,
#     sample_rate=MICROPHONE_SAMPLE_RATE,
#     device_index=MICROPHONE_DEVICE_INDEX,
# ) as microphone:
#     recognizer = sr.Recognizer()

#     recognizer.adjust_for_ambient_noise(
#         source=microphone,
#         duration=MICROPHONE_DURATION,
#     )

#     print("Listening...")

#     audio: AudioData = recognizer.listen(source=microphone)
#     data: bytes = audio.get_wav_data()

#     with open(file=TEMP_AUDIO_FILE_PATH, mode="wb") as file:
#         file.write(data)

#     print("Finished.")

#     display_main_divider()
#     print()
# **************************************************


# **************************************************
# from rich import print
# from typing import Final

# from dt_utility import (
#     clear_screen,
#     display_divider,
#     display_main_divider,
#     display_error_message,
# )

# import speech_recognition as sr
# from speech_recognition import AudioData

# MICROPHONE_DURATION: Final[int] = 1
# MICROPHONE_DEVICE_INDEX: Final[int] = 1
# MICROPHONE_CHUNK_SIZE: Final[int] = 1_024
# MICROPHONE_SAMPLE_RATE: Final[int] = 16_000

# TEMP_AUDIO_FILE_PATH: Final[str] = "./speech_files/LiveRecording_02.wav"

# # NEW
# MICROPHONE_PAUSE_THRESHOLD: Final[float] = 3.0
# MICROPHONE_PHRASE_TIME_LIMIT: Final[float] = 15.0


# # NEW
# def main() -> None:
#     """Main function"""

#     clear_screen()
#     display_main_divider()

#     with sr.Microphone(
#         chunk_size=MICROPHONE_CHUNK_SIZE,
#         sample_rate=MICROPHONE_SAMPLE_RATE,
#         device_index=MICROPHONE_DEVICE_INDEX,
#     ) as microphone:
#         recognizer = sr.Recognizer()

#         # NEW
#         recognizer.pause_threshold = MICROPHONE_PAUSE_THRESHOLD

#         recognizer.adjust_for_ambient_noise(
#             source=microphone,
#             duration=MICROPHONE_DURATION,
#         )

#         print("Listening...")

#         audio: AudioData = recognizer.listen(
#             source=microphone,
#             # NEW
#             phrase_time_limit=MICROPHONE_PHRASE_TIME_LIMIT,
#         )

#         data: bytes = audio.get_wav_data()

#         with open(file=TEMP_AUDIO_FILE_PATH, mode="wb") as file:
#             file.write(data)

#         print("Finished.")


# # NEW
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
# # NEW
# import time

# import speech_recognition as sr

# from rich import print
# from typing import Final

# from dt_utility import (
#     clear_screen,
#     display_divider,
#     display_main_divider,
#     display_error_message,
# )

# # NEW
# from playsound3 import playsound

# from speech_recognition import AudioData

# MICROPHONE_DURATION: Final[int] = 1
# MICROPHONE_DEVICE_INDEX: Final[int] = 1
# MICROPHONE_CHUNK_SIZE: Final[int] = 1_024
# MICROPHONE_SAMPLE_RATE: Final[int] = 16_000
# MICROPHONE_PAUSE_THRESHOLD: Final[float] = 3.0
# MICROPHONE_PHRASE_TIME_LIMIT: Final[float] = 30.0

# TEMP_AUDIO_FILE_PATH: Final[str] = "./speech_files/LiveRecording_03.wav"


# # NEW
# def listen(audio_file_path: str = TEMP_AUDIO_FILE_PATH) -> None:
#     """Listen to microphone and save audio to file function."""

#     print("Listening...")

#     with sr.Microphone(
#         chunk_size=MICROPHONE_CHUNK_SIZE,
#         sample_rate=MICROPHONE_SAMPLE_RATE,
#         device_index=MICROPHONE_DEVICE_INDEX,
#     ) as microphone:
#         recognizer = sr.Recognizer()
#         recognizer.pause_threshold = MICROPHONE_PAUSE_THRESHOLD

#         recognizer.adjust_for_ambient_noise(
#             source=microphone,
#             duration=MICROPHONE_DURATION,
#         )

#         audio: AudioData = recognizer.listen(
#             source=microphone,
#             phrase_time_limit=MICROPHONE_PHRASE_TIME_LIMIT,
#         )

#         data: bytes = audio.get_wav_data()

#         with open(file=audio_file_path, mode="wb") as file:
#             file.write(data)


# def main() -> None:
#     """Main function"""

#     clear_screen()
#     display_main_divider()

#     # NEW
#     listen()
#     display_divider()
#     time.sleep(2)
#     print("Playing Started...")
#     playsound(sound=TEMP_AUDIO_FILE_PATH)
#     print("Playing Finished.")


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
# import time

# from dt_utility import (
#     clear_screen,
#     display_divider,
#     display_main_divider,
#     display_error_message,
# )

# from rich import print
# from playsound3 import playsound

# from dtx_speech_recognition import (
#     listen,
#     TEMP_AUDIO_FILE_PATH,
# )


# def main() -> None:
#     """Main function"""

#     clear_screen()
#     display_main_divider()

#     listen()
#     display_divider()
#     time.sleep(2)
#     print("Playing Started...")
#     playsound(sound=TEMP_AUDIO_FILE_PATH)
#     print("Playing Finished.")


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
# import os
# import time
# import logging

# from dt_utility import (
#     clear_screen,
#     display_divider,
#     display_main_divider,
#     display_error_message,
# )

# from dtx_speech_recognition import (
#     listen,
#     TEMP_AUDIO_FILE_PATH,
# )

# from rich import print
# from playsound3 import playsound
# from dtx_logging import setup_logging


# def main() -> None:
#     """Main function"""

#     clear_screen()
#     display_main_divider()

#     listen()
#     display_divider()
#     time.sleep(2)
#     print("Playing Started...")
#     playsound(sound=TEMP_AUDIO_FILE_PATH)
#     print("Playing Finished.")


# if __name__ == "__main__":
#     try:
#         file_name: str = os.path.basename(p=__file__)
#         setup_logging(file_path=f"./{file_name}.log")
#         logger = logging.getLogger(name=__name__)

#         main()

#     except KeyboardInterrupt:
#         pass

#     except Exception as exception:
#         display_divider()
#         logger.error(msg=exception)
#         display_error_message(message=str(exception))

#     finally:
#         display_main_divider()
#         print()
# **************************************************
