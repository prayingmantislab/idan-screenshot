# פתרון למורה - מטלת בית שיעור 4

(לא לשתף עם התלמיד לפני ההגשה)

## משימה 1 - `server.py`

```python
import subprocess  # בראש הקובץ


def do_execute(args):
    subprocess.call(args)
    return "התוכנה הורצה"
```
וב-`handle_command`:
```python
        elif name == "EXECUTE" and len(args) >= 1:
            send_msg(client_socket, do_execute(args))
```
- `>= 1` ולא `== 1`: `open -a Calculator` הם שלושה חלקים. ב-Windows `notepad.exe` הוא אחד.
- `subprocess.call` **מחכה** שהתוכנה תסתיים. עם `open` זה מיידי (`open` מפעיל ויוצא). עם `notepad.exe` ב-Windows, השרת נתקע עד שסוגרים את ה-Notepad, והלקוח מחכה לתשובה. אם הוא נתקל בזה, שאלה טובה: "מה השרת עושה עכשיו?" הפתרון: `subprocess.Popen(args)`, שלא מחכה.
- שם תוכנה שלא קיים: `FileNotFoundError`, וה-`try` הקיים שולח אותה ללקוח.

## משימה 2 - `client.py`

```python
import datetime  # בראש הקובץ

            if command.upper() == "SEND_PHOTO":
                data = recv_file_bytes(my_socket)
                filename = f"screenshot_{datetime.datetime.now().strftime('%H%M%S')}.jpg"
                with open(filename, "wb") as f:
                    f.write(data)
                print(f"התמונה נשמרה ב-{filename} ({len(data)} בתים)")
```
- שים לב לגרשיים: בתוך f-string עם `"` משתמשים ב-`'` (או מחשבים את השעה בשורה נפרדת, קריא יותר).

## משימה 3

### `server.py`
```python
        elif name == "SEND_PHOTO":
            if not os.path.exists(SCREENSHOT_PATH):
                send_msg(client_socket, "אין צילום, שלח קודם TAKE_SCREENSHOT")
            else:
                with open(SCREENSHOT_PATH, "rb") as f:
                    data = f.read()
                send_msg(client_socket, "OK")
                send_file_bytes(client_socket, data)
```
וב-`except` אפשר עכשיו למחוק את המקרה המיוחד של `SEND_PHOTO`.

### `client.py`
```python
            if command.upper() == "SEND_PHOTO":
                status = recv_msg(my_socket)
                if status == "OK":
                    data = recv_file_bytes(my_socket)
                    ...  # שמירה כמו קודם
                else:
                    print(status)
```

נקודות להסבר:
- זה שינוי ב**פרוטוקול**, לא רק בקוד: התשובה ל-`SEND_PHOTO` הייתה "קובץ", ועכשיו היא "טקסט, ואולי קובץ". לכן חייבים לשנות **את שני הצדדים**. שרת חדש עם לקוח ישן יישבר. שווה לשאול: "מה יקרה אם תריץ את השרת החדש עם הלקוח מהשיעור?"
- הסדר בשרת: קוראים את הקובץ **לפני** ששולחים `OK`. אם הקריאה נכשלת אחרי `OK`, הלקוח כבר מחכה לקובץ.
- גם ב-HTTP זה עובד ככה: קוד סטטוס (`200 OK`, `404 Not Found`) ואחריו התוכן.

## בונוס - `client.py`

```python
            if command.upper() == "PHOTO":
                send_msg(my_socket, "TAKE_SCREENSHOT")
                print(recv_msg(my_socket))
                send_msg(my_socket, "SEND_PHOTO")
                ...  # קבלה ושמירה כמו במשימה 3
                continue
            send_msg(my_socket, command)
```
- הבדיקה של `PHOTO` חייבת לבוא **לפני** `send_msg(my_socket, command)`, אחרת השרת מקבל `PHOTO` ועונה "פקודה לא מוכרת".
- למה השרת לא משתנה: השרת רואה בדיוק את אותן שתי פקודות כמו קודם. `PHOTO` קיים רק בלקוח. זה טוב לשאול עליו.
- כדאי להוציא את הקבלה והשמירה לפונקציה `receive_photo(my_socket)`, כי עכשיו משתמשים בה בשני מקומות.
