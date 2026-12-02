# פתרון למורה - מטלת בית שיעור 3

(לא לשתף עם התלמידים לפני ההגשה)

## משימות 1–3 - `server.py`

```python
import shutil  # בראש הקובץ


def do_delete(path):
    os.remove(path)
    return f"הקובץ {path} נמחק"


def do_copy(src, dst):
    shutil.copy(src, dst)
    return "הקובץ הועתק"


def handle_command(client_socket, command):
    parts = command.strip().split()
    name = parts[0].upper()
    args = parts[1:]

    try:  # משימה 3
        if name == "DIR" and len(args) == 1:
            send_msg(client_socket, do_dir(args[0]))
        elif name == "DELETE" and len(args) == 1:
            send_msg(client_socket, do_delete(args[0]))
        elif name == "COPY" and len(args) == 2:
            send_msg(client_socket, do_copy(args[0], args[1]))
        elif name == "EXIT":
            send_msg(client_socket, "להתראות")
            return False
        else:
            send_msg(client_socket, "פקודה לא מוכרת")
    except Exception as e:
        send_msg(client_socket, f"שגיאה: {e}")
    return True
```

נקודות להסבר:
- ה-`try` סביב **ביצוע** הפקודה בלבד. שגיאה בקובץ היא תשובה ללקוח, לא סיבה להפיל את השרת.
- `len(args) == 2` ב-COPY: עם פרמטר אחד חסר יעד, ומגיעים ל-`else`.
- `except Exception` רחב בכוונה כאן (קובץ לא קיים, אין הרשאה, תיקייה במקום קובץ). אפשר לשאול: "אילו שגיאות יכולות לקרות?"

## בונוס - `protocol.py`

```python
def recv_exact(sock, size):
    received_data = b""
    while len(received_data) < size:
        chunk = sock.recv(size - len(received_data))
        if not chunk:  # הצד השני סגר את החיבור
            raise ConnectionError("החיבור נסגר")
        received_data += chunk
    return received_data
```

## בונוס - `server.py`, בתוך `main`

```python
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
```

נקודות להסבר:
- בלי הבדיקה, `recv` על חיבור סגור מחזיר `b""` מיד, והלולאה ב-`recv_exact` רצה לנצח (100% מעבד). זה לא נראה כמו שגיאה, אלא כמו שרת "קפוא".
- `ConnectionResetError` (מה שקורה לפעמים ב-Windows) הוא תת-סוג של `ConnectionError`, כך ש-`except` אחד תופס את שניהם.
- `finally` סוגר את ה-socket של הלקוח בכל מקרה, והלולאה החיצונית חוזרת ל-`accept`.
