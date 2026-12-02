"""הלקוח - תרגיל שיעור 2.

המטרה: לכתוב לקוח שמתחבר לשרת, שולח פקודות ומציג את התשובות.
את protocol.py ו-server.py לא צריך לשנות - משתמשים בהם כמו שהם.

הרצה (בשני חלונות טרמינל, בתוך התיקייה lesson2):
    חלון 1:  python server.py
    חלון 2:  python client.py

רמז כללי: תסתכל על echo_client.py משיעור 1. הרבה ממה שצריך כבר שם.
"""
import socket

# מה אפשר להשתמש בו מ-protocol.py (השורה הזו כבר כתובה בשבילך):
#   send_msg(sock, text)  - שולחת הודעת טקסט דרך ה-socket
#   recv_msg(sock)        - מקבלת הודעת טקסט שלמה דרך ה-socket ומחזירה אותה
from protocol import send_msg, recv_msg

IP = "127.0.0.1"  # המחשב שלך עצמו
PORT = 8820       # חייב להיות זהה לפורט בשרת


def main():
    # TODO 1: צור socket לחיבור TCP בכתובות IPv4, ושמור אותו במשתנה.
    #         (רמז: איזו שורה יצרה socket ב-echo_client.py?)
    my_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # TODO 2: התחבר לשרת.
    #         (רמז: מתודה של ה-socket שמקבלת כתובת ופורט יחד בתוך tuple)

    my_socket.connect((IP, PORT))

    # TODO 3: לולאה שחוזרת על הצעדים האלה עד שהמשתמש מבקש לצאת:

    #   א. קרא פקודה מהמשתמש (רמז: input)
    #   ב. שלח אותה לשרת (רמז: send_msg, ולא send של ה-socket - למה?)
    #   ג. קבל את התשובה של השרת (רמז: recv_msg)
    #   ד. הדפס את התשובה
    #   ה. אם הפקודה היא EXIT - צא מהלולאה.
    #      (רמז: המשתמש יכול לכתוב גם exit באותיות קטנות. מה אפשר לעשות עם המחרוזת?)
    try:
        while True:
            command = input( "> ").strip()
            if not command:
                continue
            send_msg(my_socket, command)
            print(recv_msg(my_socket))
            if command.upper() == "EXIT":
                break
    except Exception as e:
        print ("error ", e)
    finally:
        my_socket.close()




    # TODO 4: סגור את החיבור כשהלולאה נגמרה.

    # בונוס 1: אם המשתמש לחץ Enter בלי לכתוב כלום, אל תשלח כלום לשרת.
    # בונוס 2: אם השרת לא רץ, הצג הודעה ברורה במקום שגיאה ארוכה.
    #          (רמז: איזה מבנה תופס שגיאות?)
    pass


if __name__ == "__main__":
    main()
