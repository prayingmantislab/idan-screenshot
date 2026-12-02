# פתרון למורה - שיעור 4

(לא לשתף עם התלמיד. פתרון מטלת הבית נמצא ב-`homework_solution.md`.)

מספרי השורות בהערות תואמים לרמזים בשלד.

## פתיחה: התיקונים ל-`lesson3/protocol.py` שלו

מצב נוכחי: **1 מתוך 5** (`recv_exact` עובדת). שלוש בעיות:

| איפה | מה כתוב | הבעיה | התיקון |
|---|---|---|---|
| `send_msg` | `str(len(msg).zfill(LENGTH_FIELD).encode() + msg)` | סוגר במקום הלא נכון: `zfill` נקרא על מספר (`int`), וכל הביטוי עטוף ב-`str` | `str(len(msg)).zfill(LENGTH_FIELD).encode() + msg` |
| `recv_msg` | `return recieved` | מחזיר את שדה האורך (`"0004"`) ולא קורא את התוכן | `return recv_exact(sock, int(recieved)).decode()` |
| `recv_exact` | `print("connection error")` | מדפיס וממשיך. הלולאה רצה לנצח ומציפה את המסך (זו מטלת הבונוס) | `raise ConnectionError("החיבור נסגר")` |

הערות:
- **השגיאה הראשונה היא הכי טובה ללמידה.** `'int' object has no attribute 'zfill'`: שואלים "על מה הפעלת `zfill`?", ומפרקים את הביטוי מבפנים החוצה ב-REPL: `len(b"abc")`, `str(3)`, `"3".zfill(4)`.
- `msg = msg[:9999]` ב-`send_msg` שלו: חיתוך יכול לחצות אות עברית באמצע (2 בתים), ואז ה-`decode` בצד השני נכשל. ב-`lesson4` מחליפים את זה ב-`raise ValueError`. לא חייבים להתעכב על זה.
- הקוד המת אחרי `return` ב-`recv_exact` (`b""`, `pass`) לא מזיק, אבל אפשר למחוק.
- **הציפה:** בהרצה הראשונה שורת הבונוס מדפיסה `connection error` אלפי פעמים במשך שנייה. זה בסדר, זה נעצר לבד. שואלים: "למה זה הודפס כל כך הרבה פעמים?"

## `protocol.py`

```python
def send_file_bytes(sock, data):
    size = str(len(data))                                       # שורה 1
    digits = str(len(size)).zfill(LENGTH_FIELD)                 # שורה 2
    sock.sendall(digits.encode() + size.encode() + data)        # שורה 3


def recv_file_bytes(sock):
    digits = int(recv_exact(sock, LENGTH_FIELD).decode())       # שורה 1
    size = int(recv_exact(sock, digits).decode())               # שורה 2
    return recv_exact(sock, size)                               # שורה 3
```

**תוצאה צפויה:** `5 מתוך 5`.

### הסבר: למה שתי שכבות
- `str(365595).zfill(4)` נותן `"365595"`, **6** תווים. `zfill` רק מוסיף אפסים, הוא לא חותך. המקבל קורא 4 בתים (`3655`), ואז 3655 בתים מתוך התמונה, וכל השאר יוצא זבל.
- הפתרון: קודם אומרים **כמה ספרות** יש בגודל (תמיד בדיוק 4 בתים), אחר כך את הגודל עצמו.
- כמה גדול יכול להיות קובץ? 9999 ספרות. יותר מכל מה שקיים.
- **שאלה טובה:** "למה לא פשוט שדה של 10 ספרות?" גם זה עובד (עד ~10GB). שתי השכבות הן מה שהמטלה המקורית מבקשת, והן לא מוגבלות בכלל. שתי התשובות נכונות, ושווה לשמוע אותו מנמק.

### הסבר: למה אין `encode` / `decode` על `data`
- `encode` הופך **טקסט** לבתים. התמונה כבר בתים (`"rb"`), אין מה להפוך.
- `decode` על תמונה נכשל: `UnicodeDecodeError`, כי רוב צירופי הבתים בתמונה הם לא UTF-8 חוקי. ראה את הניסוי בפתיחה.
- **אבל** הכותרות (`"0006"`, `"365595"`) הן `str`, ולכן הן כן צריכות `encode` / `decode`.

### טעויות צפויות
| מה רואים | הסיבה |
|---|---|
| בדיקה 1: `can't concat str to bytes` | שכח `encode` על אחת הכותרות |
| בדיקה 1: `'bytes' object has no attribute 'encode'` | עשה `data.encode()` |
| בדיקה 1 נכשלת בלי שגיאה | `zfill` על הגודל עצמו (`"0005"` במקום `"0001"` + `"5"`), או `len(data)` במקום `len(size)` בשורה 2 |
| בדיקה 4: `UnicodeDecodeError` | `decode` בשורה 3 של `recv_file_bytes` |
| בדיקה 5 נכשלת והשאר עוברות | `sock.recv(size)` במקום `recv_exact(sock, size)`. עם 2MB, `recv` אחד מחזיר רק חלק |
| בדיקה 3: `invalid literal for int()` | בשורה 2 קרא `LENGTH_FIELD` בתים במקום `digits` |

## `server.py`

```python
def do_take_screenshot():
    import pyautogui
    image = pyautogui.screenshot()                                          # שורה 1
    image.convert("RGB").save(SCREENSHOT_PATH)                              # שורה 2
    return f"צילום המסך נשמר ({os.path.getsize(SCREENSHOT_PATH)} בתים)"     # שורה 3
```

```python
        elif name == "SEND_PHOTO":
            with open(SCREENSHOT_PATH, "rb") as f:                          # שורה 1
                data = f.read()                                             # שורה 2
            send_file_bytes(client_socket, data)                            # שורה 3
```

- `convert("RGB")`: צילום מסך ב-Mac הוא RGBA (יש שקיפות), ו-jpg לא תומך בזה. בלי ההמרה: `cannot write mode RGBA as JPEG`.
- `send_file_bytes` ולא `send_msg`: (1) `send_msg` עושה `encode`, ותמונה היא לא טקסט. (2) שדה של 4 ספרות.

## `client.py`

```python
            if command.upper() == "SEND_PHOTO":
                data = recv_file_bytes(my_socket)                           # שורה 1
                with open(OUTPUT_FILE, "wb") as f:                          # שורה 2
                    f.write(data)                                           # שורה 3
                print(f"התמונה נשמרה ב-{OUTPUT_FILE} ({len(data)} בתים)")   # שורה 4
                subprocess.run(["open", OUTPUT_FILE])                       # בונוס
```

**הטעות הנפוצה:** `recv_msg` במקום `recv_file_bytes`. הלקוח קורא `0006` כאורך, מקבל `365595` כטקסט ומדפיס אותו, ואז בפקודה הבאה ה"תשובה" היא הבתים של התמונה. הכול מתבלבל. זה מראה טוב למה **שני הצדדים חייבים להסכים** על הפורמט של כל תשובה.

## בדיקה מקצה לקצה (נבדק)
```
> TAKE_SCREENSHOT
צילום המסך נשמר (365595 בתים)
> SEND_PHOTO
התמונה נשמרה ב-screenshot.jpg (365595 בתים)
```
`screen.jpg` (של השרת) ו-`screenshot.jpg` (של הלקוח) זהים בית-בבית. אפשר להראות לו: `cmp screen.jpg screenshot.jpg` (אין פלט = זהים).

`SEND_PHOTO` לפני `TAKE_SCREENSHOT`: השרת מדפיס שגיאה וסוגר את החיבור, והלקוח מדפיס `שגיאה: החיבור נסגר`. זה המצב שמטלת הבית מתקנת.
