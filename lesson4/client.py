"""הלקוח - שיעור 4. רוב הקוד מוכן (כתבת אותו בשיעור 2).

היום מוסיפים: כשהפקודה היא SEND_PHOTO, התשובה היא קובץ ולא טקסט.

הרצה (בשני חלונות טרמינל, בתוך התיקייה lesson4):
    חלון 1:  python3 server.py
    חלון 2:  python3 client.py
"""
import socket
import subprocess

from protocol import recv_file_bytes, recv_msg, send_msg

IP = "127.0.0.1"
PORT = 8820
OUTPUT_FILE = "screenshot.jpg"  # איפה הלקוח שומר את התמונה שקיבל

HELP = """פקודות:
  DIR <תיקייה>
  DELETE <קובץ>
  COPY <מקור> <יעד>
  TAKE_SCREENSHOT
  SEND_PHOTO
  EXIT"""


def main():
    my_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        my_socket.connect((IP, PORT))
    except ConnectionRefusedError:
        print("השרת לא רץ, הפעל קודם את server.py")
        return
    print(HELP)

    try:
        while True:
            command = input("> ").strip()
            if not command:
                continue
            send_msg(my_socket, command)

            if command.upper() == "SEND_PHOTO":
                # TODO 5: כל שורה כאן היא שורת קוד אחת שאתה כותב.
                #
                # שורה 1: קבל את הקובץ מהשרת ושמור במשתנה.
                #         (רמז: recv_file_bytes, לא recv_msg)
                image = recv_file_bytes(my_socket)
                # שורה 2: פתח את OUTPUT_FILE לכתיבה *בינארית*.
                #         (רמז: with open(..., "wb") as f:)
                with open (OUTPUT_FILE, "wb") as f:
                    f.write(image)
                    print(f"התמונה נשמרה ב-{OUTPUT_FILE} {len(image)} בתים")


                # שורה 3 (בתוך ה-with): כתוב את הבתים לקובץ.
                #         (רמז: f.write)
                #
                # שורה 4: הדפס שהתמונה נשמרה, ואת הגודל שלה בבתים.
                #
                # בונוס: פתח את התמונה על המסך.
                #         (רמז: subprocess.run(["open", OUTPUT_FILE]) ב-Mac)
                pass
            else:
                print(recv_msg(my_socket))

            if command.upper() == "EXIT":
                break
    except Exception as e:
        print("שגיאה:", e)
    finally:
        my_socket.close()


if __name__ == "__main__":
    main()
