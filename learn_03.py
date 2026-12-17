# **************************************************
import os
import time
import logging

from dt_utility import (
    clear_screen,
    format_seconds,
    display_divider,
    display_main_divider,
    display_error_message,
)

from dtx_speech_recognition import (
    listen,
    TEMP_AUDIO_FILE_PATH,
)

from rich import print
from playsound3 import playsound
from dtx_whisper import transcribe
from dtx_logging import setup_logging


def main() -> None:
    """Main function"""

    clear_screen()
    display_main_divider()

    listen()
    time.sleep(2)

    display_divider()
    print("Playing Started...")
    playsound(sound=TEMP_AUDIO_FILE_PATH)
    print("Playing Finished.")
    display_divider()

    text, elapsed_time = transcribe()
    formatted_elapsed_time: str = format_seconds(seconds=elapsed_time)

    display_divider()
    print(text)
    display_divider()
    print(f"Elapsed Time: {formatted_elapsed_time}")


if __name__ == "__main__":
    try:
        file_name: str = os.path.basename(p=__file__)
        setup_logging(file_path=f"./{file_name}.log")
        logger = logging.getLogger(name=__name__)

        main()

    except KeyboardInterrupt:
        pass

    except Exception as exception:
        display_divider()
        logger.error(msg=exception)
        display_error_message(message=str(exception))

    finally:
        display_main_divider()
        print()
# **************************************************


# **************************************************
# # import time

# import os
# import logging

# from dt_utility import (
#     clear_screen,
#     format_seconds,
#     display_divider,
#     display_main_divider,
#     display_error_message,
# )

# from dtx_speech_recognition import (
#     listen,
#     TEMP_AUDIO_FILE_PATH,
# )

# # from playsound3 import playsound

# from rich import print
# from readchar import readkey
# from dtx_whisper import transcribe
# from dtx_logging import setup_logging


# def main() -> None:
#     """Main function"""

#     clear_screen()
#     display_main_divider()

#     while True:
#         listen()

#         # time.sleep(2)  # For Debugging!
#         # display_divider()  # For Debugging!
#         # print("Playing Started...")  # For Debugging!
#         # playsound(sound=TEMP_AUDIO_FILE_PATH)  # For Debugging!
#         # print("Playing Finished.")  # For Debugging!
#         # display_divider()  # For Debugging!

#         text, elapsed_time = transcribe()
#         formatted_elapsed_time: str = format_seconds(seconds=elapsed_time)

#         if text.lower() in [
#             "bye",
#             "bye.",
#             "bye!",
#             "exit",
#             "goodbye",
#             "goodbye.",
#             "good bye",
#             "quit",
#         ]:
#             break

#         display_divider()
#         print(text)
#         display_divider()
#         print(f"Elapsed Time: {formatted_elapsed_time}")
#         display_divider()

#         # print()  # For Debugging!
#         # print("Press any key to continue... ", end="")  # For Debugging!
#         # readkey()  # For Debugging!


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
