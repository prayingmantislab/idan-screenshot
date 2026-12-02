# פתרון למורה - מטלת בית שיעור 2

(לא לשתף עם התלמידים לפני ההגשה)

## משימות 1 ו-2 - `client.py`

```python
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

            # משימה 1: DIR בלי תיקייה לא נשלח לשרת
            parts = command.split()
            if parts[0].upper() == "DIR" and len(parts) < 2:
                print("שימוש: DIR <תיקייה>")
                continue

            send_msg(my_socket, command)
            print(recv_msg(my_socket))
            if command.upper() == "EXIT":
                break
    except Exception as e:
        print("error ", e)
    finally:
        my_socket.close()
```

נקודות להסבר:
- ה-`connect` נמצא מחוץ ל-`try` הגדול, כדי שכשל חיבור יקבל הודעה משלו.
- `return` אחרי ההודעה: אין מה לסגור, כי החיבור לא נוצר.
- בדיקה של `len(parts) < 2` (ולא `!= 2`) כדי לאפשר את הבונוס, נתיב עם רווחים.

## משימה 3 - `server.py`, הפונקציה `do_dir`

```python
def do_dir(path):
    if not os.path.isdir(path):
        return f"התיקייה {path} לא קיימת (נתיב יחסי ל-{os.getcwd()})"
    items = []
    for name in sorted(os.listdir(path)):
        if os.path.isdir(os.path.join(path, name)):
            name += " [תיקייה]"
        items.append(name)
    return "\n".join(items) if items else "התיקייה ריקה"
```

נקודות להסבר:
- `glob("*.*")` הציג רק שמות עם נקודה; `os.listdir` מחזיר הכול.
- צריך `os.path.join(path, name)` לבדיקת `isdir`, כי `name` לבדו הוא יחסי לתיקייה הנוכחית ולא ל-`path`.
- `sorted` נותן סדר קבוע (`listdir` לא מבטיח סדר).

## בונוס - נתיב עם רווחים

הבעיה: ב-`handle_command` הפקודה מפורקת עם `split()`, ולכן `DIR My Folder` נראית כמו שני פרמטרים והתנאי `len(args) == 1` נכשל.

פתרון ב-`handle_command` בשרת, מחליפים את התנאי של DIR:

```python
if name == "DIR" and len(args) >= 1:
    # כל מה שאחרי "DIR" הוא הנתיב, כולל רווחים
    path = command.strip().split(None, 1)[1]
    send_msg(client_socket, do_dir(path))
```

`split(None, 1)` מפצל פעם אחת בלבד לפי רווחים: `"DIR My Folder"` -> `["DIR", "My Folder"]`.

## בדיקה

| קלט | פלט צפוי |
|---|---|
| `DIR .` | קבצים ותיקיות, ליד תיקייה `[תיקייה]` |
| `DIR` | `שימוש: DIR <תיקייה>` (לא נשלח לשרת) |
| `DIR nope` | `התיקייה nope לא קיימת ...` |
| תיקייה ריקה | `התיקייה ריקה` |
| לקוח כשהשרת כבוי | `השרת לא רץ, הפעל קודם את server.py` |

## טעויות נפוצות
- לשכוח `os.path.join` ולקבל `isdir` שגוי לכל התיקיות.
- לשים את `connect` בתוך `try` הכללי ולקבל הודעת "error" לא ברורה.
- להשתמש ב-`len(parts) != 2` ואז הבונוס לא יעבוד.
- אחרי תיקון הלקוח ב-`client.py`, לשכוח לשמור את הקובץ.
