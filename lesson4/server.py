"""השרת - שיעור 4. קודם משלימים את protocol.py ועוברים את הבדיקות.

החלק של הטקסט (DIR, DELETE, COPY, EXIT) מוכן: זה השרת משיעור 3.
היום מוסיפים שתי פקודות:
    TAKE_SCREENSHOT  - השרת מצלם את המסך שלו ושומר ל-screen.jpg
    SEND_PHOTO       - השרת שולח את screen.jpg ללקוח

הרצה (בשני חלונות טרמינל, בתוך התיקייה lesson4):
    חלון 1:  python3 server.py
    חלון 2:  python3 client.py

סדר: TODO 3 (do_take_screenshot), ואחר כך TODO 4 (SEND_PHOTO).
"""
import glob
import os
import shutil
import socket

from protocol import recv_msg, send_file_bytes, send_msg

IP = "0.0.0.0"
PORT = 8820
SCREENSHOT_PATH = "screen.jpg"  # איפה השרת שומר את צילום המסך


def do_dir(path):
    if not os.path.isdir(path):
        return f"התיקייה {path} לא קיימת"
    files_list = glob.glob(os.path.join(path, "*.*"))
    return "\n".join(files_list) if files_list else "אין קבצים"


def do_delete(path):
    os.remove(path)
    return f"הקובץ {path} נמחק"


def do_copy(src, dst):
    shutil.copy(src, dst)
    return "הקובץ הועתק"


def do_take_screenshot():
    """מצלם את המסך ושומר אותו ב-SCREENSHOT_PATH."""
    import pyautogui  # מייבאים כאן, כדי שהשרת ירוץ גם בלי pyautogui

    # TODO 3: כל שורה כאן היא שורת קוד אחת שאתה כותב.
    #
    # שורה 1: צלם את המסך ושמור את התמונה במשתנה.
    #         (רמז: pyautogui.screenshot())
    image = pyautogui.screensho()
    # שורה 2: שמור את התמונה לקובץ SCREENSHOT_PATH.
    #         jpg לא יודע לשמור שקיפות, ולכן קודם ממירים ל-"RGB".
    #         (רמז: image.convert("RGB").save(...))
    image.convert("RGB").save(SCREENSHOT_PATH)
    
    # שורה 3: החזר הודעה שהצילום נשמר, עם הגודל שלו בבתים.
    #         (רמז: os.path.getsize(SCREENSHOT_PATH) ו-f-string)
    return f"צילום המסך נשמר - {SCREENSHOT_PATH} {len(image)} בתים"


def handle_command(client_socket, command):
    """מבצע פקודה אחת. מחזיר False אם צריך לסגור את החיבור."""
    parts = command.strip().split()
    if not parts:
        send_msg(client_socket, "פקודה ריקה")
        return True
    name = parts[0].upper()
    args = parts[1:]

    try:
        if name == "DIR" and len(args) == 1:
            send_msg(client_socket, do_dir(args[0]))
        elif name == "DELETE" and len(args) == 1:
            send_msg(client_socket, do_delete(args[0]))
        elif name == "COPY" and len(args) == 2:
            send_msg(client_socket, do_copy(args[0], args[1]))
        elif name == "TAKE_SCREENSHOT":
            send_msg(client_socket, do_take_screenshot())
        elif name == "SEND_PHOTO":
            # TODO 4: כל שורה כאן היא שורת קוד אחת שאתה כותב.
            #
            # שורה 1: פתח את SCREENSHOT_PATH לקריאה *בינארית*.
            #         (רמז: with open(..., "rb") as f:)
            #
            # שורה 2 (בתוך ה-with): קרא את כל הקובץ למשתנה.
            #         (רמז: f.read())
            #
            # שורה 3 (אחרי ה-with): שלח את הבתים ללקוח.
            #         (רמז: send_file_bytes, לא send_msg. למה?)
            pass
        elif name == "EXIT":
            send_msg(client_socket, "להתראות")
            return False
        else:
            send_msg(client_socket, "פקודה לא מוכרת")
    except Exception as e:
        if name == "SEND_PHOTO":
            # הלקוח מחכה לקובץ, לא לטקסט. אם נשלח לו הודעת שגיאה הוא יתבלבל,
            # אז פשוט סוגרים את החיבור.
            print("שגיאה בשליחת התמונה:", e)
            return False
        send_msg(client_socket, f"שגיאה: {e}")
    return True


def main():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((IP, PORT))
    server_socket.listen()
    print(f"השרת מאזין על פורט {PORT}")

    while True:
        client_socket, address = server_socket.accept()
        print("לקוח התחבר:", address)
        try:
            while True:
                command = recv_msg(client_socket)
                print("התקבל:", command)
                if not handle_command(client_socket, command):
                    break
        except ConnectionError:
            print("הלקוח התנתק")
        finally:
            client_socket.close()


if __name__ == "__main__":
    main()
