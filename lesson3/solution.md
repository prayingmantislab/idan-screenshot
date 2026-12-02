# פתרון למורה - שיעור 3

(לא לשתף עם התלמיד. פתרון מטלת הבית נמצא ב-`homework_solution.md`.)

מספרי השורות בהערות (`# שורה 1` וכו') תואמים לרמזים בשלד, כך שקל לראות באיזו שורה הוא נמצא.

## `protocol.py`

```python
LENGTH_FIELD = 4


def recv_exact(sock, size):
    received_data = b""                                         # שורה 1
    while len(received_data) < size:                            # שורה 2
        received_data += sock.recv(size - len(received_data))   # שורה 3
    return received_data                                        # שורה 4


def send_msg(sock, text):
    data = text.encode()                                        # שורה 1
    length = str(len(data)).zfill(LENGTH_FIELD)                 # שורה 2
    sock.sendall(length.encode() + data)                        # שורה 3


def recv_msg(sock):
    length = int(recv_exact(sock, LENGTH_FIELD).decode())       # שורה 1
    return recv_exact(sock, length).decode()                    # שורה 2
```

**תוצאה צפויה:** `5 מתוך 5 בדיקות עברו`. שורת הבונוס נכשלת, וזה תקין (מטלת בית).

### הסבר למורה: `recv_exact`
הבעיה שהפונקציה פותרת: `recv(n)` מחזיר **עד** n בתים, לפי מה שכבר הגיע ברשת. ביקשת 6 והגיעו 3? תקבל 3.
- **שורה 1** `received_data = b""`: "קופה" ריקה שאוספת בתים. `b""` ולא `""`, כי מה שמגיע מהרשת הוא `bytes`, ואי אפשר לחבר `str` ו-`bytes`.
- **שורה 2** `while len(received_data) < size`: ממשיכים כל עוד חסר. זה **כל הרעיון** של הפונקציה.
- **שורה 3** `sock.recv(size - len(received_data))`: מבקשים רק את מה שחסר. אם מבקשים `size` שלם, עלולים "לגנוב" בתים מתחילת ההודעה הבאה, כי בזרם TCP הן צמודות.
- **שורה 4** `return`: מחזירים בדיוק `size` בתים.

שאלה לבדוק שהוא הבין: "נניח size=6. בסיבוב הראשון הגיעו 4 בתים. כמה מבקשים בסיבוב השני?" (2)

### הסבר למורה: `send_msg`
- **שורה 1** `text.encode()`: הרשת מעבירה בתים ולא טקסט. `encode` הופך `"DIR ."` ל-`b"DIR ."` (UTF-8).
- **שורה 2** `str(len(data)).zfill(4)`: שלושה צעדים. `len(data)` הוא האורך **בבתים** (5), `str` הופך אותו ל-`"5"`, ו-`zfill(4)` מרפד ל-`"0005"`. חייבים `len(data)` ולא `len(text)`: ב-`"שלום"` יש 4 תווים אבל 8 בתים, והמקבל קורא בתים.
- **שורה 3** `sendall(length.encode() + data)`: גם שדה האורך צריך `encode`, כי אי אפשר לחבר `str` ו-`bytes`. משתמשים ב-`sendall` ולא ב-`send`, כי גם `send` יכול לשלוח רק חלק. `sendall` מנסה שוב עד שהכול נשלח. זו אותה בעיה כמו ב-`recv`, רק בצד השולח.

### הסבר למורה: `recv_msg`
זו תמונת המראה של `send_msg`, בסדר הפוך.
- **שורה 1** `int(recv_exact(sock, 4).decode())`: קוראים **בדיוק** 4 בתים, כי שדה האורך תמיד באורך 4. `b"0005"` הופך ל-`"0005"`, ו-`int` הופך אותו ל-5 (האפסים בהתחלה לא מפריעים).
- **שורה 2** `recv_exact(sock, length).decode()`: קוראים בדיוק 5 בתים והופכים חזרה לטקסט. אחרי זה הבתים הבאים בזרם הם שדה האורך של ההודעה **הבאה**, וכך "שתי הודעות ברצף" עוברת.

שאלה לסיכום: "למה אי אפשר פשוט לכתוב `sock.recv(1024).decode()`?" (כי לא יודעים איפה ההודעה נגמרת. אולי יגיעו חצי הודעה, או שתי הודעות.)

**טעויות נפוצות לפי שורה:**
| פונקציה | שורה | טעות | איזו בדיקה נכשלת |
|---|---|---|---|
| `recv_exact` | 3 | `sock.recv(size)` בלי לחסר | אף בדיקה לא תופסת את זה, אבל ברשת אמיתית זה עלול לקרוא בתים של ההודעה הבאה. כדאי לשאול עליו גם אם הבדיקות עוברות |
| `recv_exact` | 2–3 | `return sock.recv(size)` בלי לולאה | `recv_exact(6)` |
| `send_msg` | 2 | `len(text)` במקום `len(data)` | "שלום" עם `0008` |
| `send_msg` | 3 | `length + data` בלי `encode` | `TypeError: can't concat str to bytes` |
| `recv_msg` | 1 | שכח `int` | `TypeError` ב-`recv_exact` (השוואה בין `int` ל-`str`) |
| כולן | | שכח `return` | הבדיקות נתקעות או מחזירות `None` |

## `server.py`

```python
def do_dir(path):
    if not os.path.isdir(path):                                  # שורה 1
        return f"התיקייה {path} לא קיימת"                        # שורה 2
    files_list = glob.glob(os.path.join(path, "*.*"))            # שורה 3
    return "\n".join(files_list) if files_list else "אין קבצים"  # שורה 4 + בונוס


def handle_command(client_socket, command):
    parts = command.strip().split()
    name = parts[0].upper()
    args = parts[1:]

    if name == "DIR" and len(args) == 1:                         # שורה 1
        send_msg(client_socket, do_dir(args[0]))                 # שורה 2
    elif name == "EXIT":                                         # שורה 3
        send_msg(client_socket, "להתראות")                       # שורה 4
        return False                                             # שורה 5
    else:                                                        # שורה 6
        send_msg(client_socket, "פקודה לא מוכרת")                # שורה 7
    return True


def main():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((IP, PORT))
    server_socket.listen()
    print(f"השרת מאזין על פורט {PORT}")

    while True:                                                  # שורה 1
        client_socket, address = server_socket.accept()          # שורה 2
        print("לקוח התחבר:", address)                            # שורה 3
        try:                                                     # שורה 4
            while True:                                          # שורה 5
                command = recv_msg(client_socket)                # שורה 6
                print("התקבל:", command)                         # שורה 7
                if not handle_command(client_socket, command):   # שורה 8
                    break                                        # שורה 9
        finally:                                                 # שורה 10
            client_socket.close()                                # שורה 11
```

### הסבר למורה: `do_dir`
- **שורות 1–2**: בודקים קודם שהתיקייה קיימת. בלי הבדיקה, `glob` על תיקייה שלא קיימת מחזיר רשימה ריקה, והתלמיד יחשוב שהתיקייה ריקה. הודעת שגיאה ברורה עדיפה על תוצאה מבלבלת.
- **שורה 3** `glob.glob(os.path.join(path, "*.*"))`: `os.path.join` מחבר נתיב עם הסימן הנכון למערכת (`/` ב-Mac, `\` ב-Windows). `"*.*"` היא תבנית שפירושה כל שם שיש בו נקודה, ולכן תיקיות (בלי נקודה) לא מופיעות. את זה הוא שיפר במטלת הבית של שיעור 2.
- **שורה 4** `"\n".join(...)`: הלקוח יכול לקבל רק מחרוזת אחת, לא רשימה. `join` מחבר את הרשימה למחרוזת, עם ירידת שורה בין קובץ לקובץ.

### הסבר למורה: `handle_command`
שלוש השורות הראשונות כבר כתובות: הן מפרקות `"dir ."` ל-`name="DIR"` (בזכות `upper`, אז גם אותיות קטנות עובדות) ול-`args=["."]`.
- **שורה 1** `name == "DIR" and len(args) == 1`: בודקים גם את שם הפקודה וגם את מספר הפרמטרים. בלי `len(args) == 1`, הפקודה `DIR` בלי פרמטר תגרום ל-`args[0]` לזרוק `IndexError`, והשרת יקרוס.
- **שורה 2**: השרת **לא מדפיס** את התשובה, הוא **שולח** אותה ללקוח. כדאי לשאול: "איפה תופיע התשובה, אצל השרת או אצל הלקוח?"
- **שורות 3–5**: ב-`EXIT` שולחים "להתראות" **לפני** `return False`. הלקוח מחכה לתשובה (`recv_msg`) אחרי כל פקודה, כולל `EXIT`. בלי תשובה, הוא ייתקע.
- **שורות 6–7**: כל דבר אחר מקבל תשובה. הכלל בפרוטוקול: **על כל פקודה יש תשובה אחת**, אחרת הלקוח והשרת יוצאים מסנכרון.
- **`return True`** (כבר כתוב בסוף): אומר ל-`main` להמשיך ולחכות לפקודה הבאה.

### הסבר למורה: `main`
החלק הראשון (עד ה-`print`) כבר כתוב: יצירת socket, `SO_REUSEADDR` (כדי שאפשר יהיה להפעיל את השרת מחדש מיד, בלי `Address already in use`), `bind` ו-`listen`.
- **שורה 1** `while True` החיצוני: שרת לא נגמר אחרי לקוח אחד. כל סיבוב של הלולאה הזו = לקוח אחד.
- **שורה 2** `client_socket, address = server_socket.accept()`: `accept` **חוסם**, כלומר מחכה עד שמגיע לקוח. הוא מחזיר שני דברים: socket **חדש** לשיחה עם הלקוח הזה, והכתובת שלו. `server_socket` ממשיך רק לקבל חיבורים חדשים. אנלוגיה: `server_socket` הוא פקיד הקבלה, ו-`client_socket` הוא החדר שבו מתקיימת הפגישה.
- **שורה 3** `print`: כדי לראות בחלון השרת שמישהו התחבר. עוזר מאוד לדיבאג.
- **שורה 4** `try`: כדי שה-`finally` יסגור את החיבור **בכל מקרה**, גם אם הייתה שגיאה.
- **שורה 5** `while True` הפנימי: כל סיבוב = פקודה אחת מאותו לקוח.
- **שורה 6** `recv_msg(client_socket)`: גם `recv_msg` חוסם, ומחכה עד שהלקוח שולח פקודה. כאן נכנס לשימוש הפרוטוקול שהוא כתב בחלק הראשון של השיעור.
- **שורה 7** `print`: מראה בחלון השרת מה הגיע.
- **שורות 8–9** `if not handle_command(...): break`: `handle_command` מחזירה `False` רק ב-`EXIT`. `break` יוצא **רק מהלולאה הפנימית**, ואז חוזרים ל-`accept` ומחכים ללקוח הבא.
- **שורות 10–11** `finally: client_socket.close()`: סוגרים את השיחה עם הלקוח הזה. את `server_socket` **לא** סוגרים, כי הוא צריך להמשיך לקבל לקוחות.

שאלה לבדוק שהוא הבין: "לקוח שלח `EXIT`. באיזו שורה נמצא השרת עכשיו?" (חוזר לשורה 2 ומחכה ב-`accept`.)

**טעויות נפוצות:**
- `recv_msg(server_socket)` במקום `client_socket`: `OSError` (‏`Socket is not connected`). שואלים: "עם מי אתה מדבר עכשיו?"
- `break` בלי `if not`: השרת סוגר אחרי הפקודה הראשונה.
- הזחה שגויה של `finally` (בתוך ה-`while` הפנימי): `SyntaxError`.
- `accept` מחוץ ל-`while True` החיצוני: אחרי `EXIT` הראשון השרת לא מקבל לקוח חדש, או נופל.
- `return False` לפני `send_msg("להתראות")`: הלקוח נתקע ומחכה לתשובה שלא מגיעה.
