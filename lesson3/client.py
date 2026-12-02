"""הלקוח - מוכן (כתבת אותו בשיעור 2). לא צריך לשנות אותו.

הוא עובד רק אחרי ש-protocol.py שלך עובר את כל הבדיקות.

הרצה (בשני חלונות טרמינל, בתוך התיקייה lesson3):
    חלון 1:  python3 server.py
    חלון 2:  python3 client.py
"""
import socket

from protocol import recv_msg, send_msg

IP = "127.0.0.1"
PORT = 8820


def main():
    my_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        my_socket.connect((IP, PORT))
    except ConnectionRefusedError:
        print("השרת לא רץ, הפעל קודם את server.py")
        return

    try:
        while True:
            command = input("> ").strip()
            if not command:
                continue
            send_msg(my_socket, command)
            print(recv_msg(my_socket))
            if command.upper() == "EXIT":
                break
    except Exception as e:
        print("שגיאה:", e)
    finally:
        my_socket.close()


if __name__ == "__main__":
    main()
