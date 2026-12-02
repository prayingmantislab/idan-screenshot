"""השרת - תרגיל. קודם משלימים את protocol.py ועוברים את הבדיקות.

הרצה (בשני חלונות טרמינל, בתוך התיקייה lesson3):
    חלון 1:  python3 server.py
    חלון 2:  python3 client.py

סדר מומלץ: TODO 6 (main), אחר כך TODO 4 (handle_command), ואחר כך TODO 5 (do_dir).
"""
import glob
import os
import socket

from protocol import recv_msg, send_msg

IP = "0.0.0.0"
PORT = 8820


def do_dir(path):
    """מחזיר מחרוזת עם רשימת הקבצים בתיקייה."""
    # TODO 5: כל שורה כאן היא שורת קוד אחת שאתה כותב.
    #
    # שורה 1: בדוק אם התיקייה *לא* קיימת.
    #         (רמז: if not ... ו- os.path.isdir(path))
    #
    # שורה 2 (בתוך ה-if): החזר הודעת שגיאה, למשל "התיקייה nope לא קיימת".
    #         (רמז: f-string עם path)
    #
    # שורה 3: מצא את כל הקבצים בתיקייה ושמור ברשימה.
    #         "*.*" = כל שם שיש בו נקודה.
    #         (רמז: glob.glob(...) ו- os.path.join(path, "*.*"))
    #
    # שורה 4: חבר את הרשימה למחרוזת אחת, קובץ בכל שורה, והחזר אותה.
    #         (רמז: "\n".join(...))
    #
    # בונוס: אם הרשימה ריקה, החזר "אין קבצים" במקום מחרוזת ריקה.
    pass


def handle_command(client_socket, command):
    """מבצע פקודה אחת. מחזיר False אם צריך לסגור את החיבור."""
    parts = command.strip().split()      # "DIR ." -> ["DIR", "."]
    name = parts[0].upper()              # שם הפקודה
    args = parts[1:]                     # הפרמטרים

    # TODO 4: כל שורה כאן היא שורת קוד אחת שאתה כותב.
    #
    # שורה 1: אם שם הפקודה הוא DIR *וגם* יש בדיוק פרמטר אחד...
    #         (רמז: if, ==, and, len(args))
    #
    # שורה 2 (בתוך ה-if): שלח ללקוח את התוצאה של do_dir על הפרמטר.
    #         (רמז: send_msg(client_socket, ...) ו- args[0])
    #
    # שורה 3: אחרת, אם שם הפקודה הוא EXIT...
    #         (רמז: elif)
    #
    # שורה 4 (בתוך ה-elif): שלח ללקוח "להתראות".
    #
    # שורה 5 (בתוך ה-elif): החזר False, כדי ש-main תדע לסגור את החיבור.
    #
    # שורה 6: אחרת (כל פקודה אחרת)...
    #         (רמז: else)
    #
    # שורה 7 (בתוך ה-else): שלח ללקוח "פקודה לא מוכרת".
    return True


def main():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((IP, PORT))
    server_socket.listen()
    print(f"השרת מאזין על פורט {PORT}")

    # TODO 6: כל שורה כאן היא שורת קוד אחת שאתה כותב.
    # יש שתי לולאות: החיצונית מקבלת לקוח אחרי לקוח,
    # והפנימית מקבלת פקודה אחרי פקודה מאותו לקוח.
    #
    # שורה 1: לולאה חיצונית שרצה לנצח.
    #         (רמז: while True)
    #
    # שורה 2: חכה ללקוח חדש. מקבלים בחזרה שני דברים: socket של הלקוח וכתובת.
    #         (רמז: server_socket.accept(), ושני משתנים משמאל לסימן =)
    #
    # שורה 3: הדפס שלקוח התחבר, ואת הכתובת שלו.
    #
    # שורה 4: try:  (כדי שבסוף נסגור את החיבור בכל מקרה)
    #
    # שורה 5 (בתוך ה-try): לולאה פנימית שרצה לנצח.
    #
    # שורה 6 (בתוך הלולאה הפנימית): קבל פקודה מהלקוח.
    #         (רמז: recv_msg, ועל איזה socket? לא server_socket!)
    #
    # שורה 7: הדפס את הפקודה שהתקבלה.
    #
    # שורה 8: הרץ את handle_command. אם היא החזירה False...
    #         (רמז: if not handle_command(...):)
    #
    # שורה 9 (בתוך ה-if): צא מהלולאה הפנימית.
    #         (רמז: break)
    #
    # שורה 10: finally:  (באותה הזחה של ה-try)
    #
    # שורה 11 (בתוך ה-finally): סגור את ה-socket של הלקוח.
    #         (רמז: close. שוב, לא של server_socket!)
    pass


if __name__ == "__main__":
    main()
