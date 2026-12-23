# שיעור המשך – רעיונות שהמורה יכול לשאול עליהם

אחרי הגשה, מורה בודק בדרך כלל שני דברים:
1. **שהבנת את הקוד שלך** – "למה כתבת את זה ככה?", "מה יקרה אם...?"
2. **שאתה יכול להרחיב אותו** – "איך היית מוסיף פקודה?", "איך היית תומך בשני לקוחות?"

השיעור בנוי מרעיונות הרחבה. לכל אחד: מה השאלה, מה התשובה, וקוד קצר.

---

## 0. קודם כל – תשובות לשאלות מ-lesson.md

| שאלה | תשובה קצרה |
|---|---|
| למה `recv(1000)` לא מבטיח 1000 בתים? | TCP הוא זרם. הנתונים מגיעים בחתיכות, ו-`recv` מחזיר את מה שכבר הגיע. לכן יש את `recv_exact` עם לולאה. |
| `r"C:\new"` מול `"C:\new"`? | בלי `r`, הצירוף `\n` הוא ירידת שורה. עם `r` זה באמת לוכסן ואחריו `n`. |
| למה `"rb"`/`"wb"` לתמונה? | במצב טקסט פייתון מנסה לפענח את הבתים כתווים ונכשל. תמונה היא בתים, לא טקסט. |
| הודעה מעל 9999 בתים? | 4 ספרות לא מספיקות. אצלנו `send_msg` חותך את ההודעה, כלומר מאבדים מידע. |
| למה `accept()` מחזיר socket חדש? | ה-socket המקורי ממשיך להאזין ללקוחות חדשים. לכל לקוח יש "קו" משלו. |

---

## 1. שם קובץ עם חותמת זמן (`datetime`)

**השאלה:** "כל צילום דורס את הקודם. איך שומרים את כולם?"

```python
import datetime

def make_screenshot_name():
    now = datetime.datetime.now()
    return "screen_" + now.strftime("%Y%m%d_%H%M%S") + ".jpg"
    # למשל: screen_20261215_143005.jpg
```

- `%Y` שנה, `%m` חודש, `%d` יום, `%H` שעה, `%M` דקה, `%S` שנייה.
- **שאלת המשך:** "ואם מצלמים פעמיים באותה שנייה?" → מוסיפים `random`:
```python
import random
name = f"screen_{now.strftime('%H%M%S')}_{random.randint(1000, 9999)}.jpg"
```

---

## 2. מילון פקודות במקום `if/elif` ארוך

**השאלה:** "יש לך 7 `elif`. מה קורה כשיש 30 פקודות?"

ב-Python אפשר לשים **פונקציה** בתוך מילון, כמו כל ערך אחר:

```python
COMMANDS = {
    # שם הפקודה: (הפונקציה, כמה פרמטרים היא צריכה)
    "DIR": (do_dir, 1),
    "DELETE": (do_delete, 1),
    "COPY": (do_copy, 2),
}

def handle_command(client_socket, command):
    parts = command.split()
    name = parts[0].upper()
    args = parts[1:]

    if name in COMMANDS:
        func, needed = COMMANDS[name]
        if len(args) != needed:
            send_msg(client_socket, f"{name} צריכה {needed} פרמטרים")
        else:
            send_msg(client_socket, func(*args))
```

- `func, needed = COMMANDS[name]` – פירוק tuple לשני משתנים.
- `func(*args)` – הכוכבית "פורשת" את הרשימה: `do_copy(*["a.txt", "b.txt"])` זה בדיוק `do_copy("a.txt", "b.txt")`.
- **היתרון:** פקודה חדשה = שורה אחת במילון + פונקציה. לא נוגעים בלוגיקה.

---

## 3. פקודות חדשות שקל להוסיף

**השאלה:** "תוסיף פקודה ש..." – הנה המועמדות הסבירות, כולן מ-`os`:

| פקודה | קוד |
|---|---|
| `RENAME a b` | `os.rename(a, b)` |
| `MKDIR path` | `os.mkdir(path)` (או `os.makedirs(path)` לכמה רמות) |
| `SIZE file` | `os.path.getsize(file)` – מחזיר מספר בתים |
| `EXISTS path` | `os.path.exists(path)` – מחזיר `True`/`False` |
| `PWD` | `os.getcwd()` – התיקייה הנוכחית של השרת |
| `TIME` | `str(datetime.datetime.now())` |

דוגמה מלאה:
```python
def do_size(path):
    size = os.path.getsize(path)
    return f"{path}: {size} בתים ({size / 1024:.1f} KB)"
```
`:.1f` = מספר עשרוני עם ספרה אחת אחרי הנקודה.

**שימו לב:** `os.path.getsize` מחזיר `int`, ו-`send_msg` צריך `str`. תמיד להמיר לפני שליחה.

---

## 4. שליחת כל קובץ, לא רק תמונה

**השאלה:** "`SEND_PHOTO` שולחת רק את `screen.jpg`. איך שולחים קובץ כלשהו?"

```python
# שרת
elif name == "GET_FILE" and len(args) == 1:
    with open(args[0], "rb") as f:
        send_file_bytes(client_socket, f.read())
```
```python
# לקוח
if command.upper().startswith("GET_FILE"):
    data = recv_file_bytes(my_socket)
    filename = os.path.basename(command.split()[1])  # "C:\a\b.txt" -> "b.txt"
    with open(filename, "wb") as f:
        f.write(data)
```

**שאלת המשך חשובה:** "מה קורה אם הקובץ לא קיים?"
בגרסה שלנו השרת סוגר את החיבור, כי הלקוח מחכה לבתים ולא לטקסט. הפתרון: **קודם הודעת סטטוס, אחר כך הקובץ**:

```python
# שרת
try:
    with open(path, "rb") as f:
        data = f.read()
    send_msg(client_socket, "OK")
    send_file_bytes(client_socket, data)
except Exception as e:
    send_msg(client_socket, f"ERROR {e}")
```
```python
# לקוח
status = recv_msg(my_socket)
if status == "OK":
    data = recv_file_bytes(my_socket)
    ...
else:
    print(status)
```
זה עיקרון בעיצוב פרוטוקול: **שני הצדדים חייבים לדעת מה מגיע עכשיו.**

---

## 5. כמה לקוחות בו-זמנית (`threading`)

**השאלה:** "מה קורה אם לקוח שני מתחבר כשהראשון עוד מחובר?"

**תשובה:** הוא מחכה. השרת תקוע בלולאה הפנימית של הלקוח הראשון ולא חוזר ל-`accept()` עד שהראשון מתנתק.

**פתרון:** כל לקוח מקבל **thread** (תהליכון) משלו:

```python
import threading

def handle_client(client_socket, address):
    print("לקוח התחבר:", address)
    try:
        while True:
            command = recv_msg(client_socket)
            if not handle_command(client_socket, command):
                break
    except Exception as e:
        print("שגיאה:", e)
    finally:
        client_socket.close()

def main():
    ...
    while True:
        client_socket, address = server_socket.accept()
        t = threading.Thread(target=handle_client, args=(client_socket, address))
        t.start()   # רץ ברקע, והלולאה חוזרת מיד ל-accept
```

- `target=handle_client` – בלי סוגריים! מעבירים את הפונקציה עצמה, לא קוראים לה.
- `args=(...)` – חייב להיות tuple. לפרמטר אחד כותבים `(x,)` עם פסיק.
- **שאלת מלכודת:** "מה הבעיה אם שני לקוחות מצלמים מסך באותו רגע?" → שניהם כותבים ל-`screen.jpg`. פתרון: שם עם חותמת זמן (רעיון 1).

---

## 6. סיסמה לפני פקודות

**השאלה:** "כל אחד ברשת יכול להתחבר ולמחוק לך קבצים. איך מונעים?"

```python
PASSWORD = "1234"

def handle_client(client_socket, address):
    if recv_msg(client_socket) != PASSWORD:
        send_msg(client_socket, "סיסמה שגויה")
        client_socket.close()
        return
    send_msg(client_socket, "מחובר")
    # ... ממשיכים ללולאת הפקודות
```

בלקוח, לפני הלולאה:
```python
send_msg(my_socket, input("סיסמה: "))
print(recv_msg(my_socket))
```

**שאלת המשך:** "זה מאובטח?" → לא לגמרי. הסיסמה עוברת ברשת כטקסט רגיל, וכל מי שמסניף (Wireshark) רואה אותה. בעולם האמיתי מצפינים (TLS).

**עוד שכבת הגנה:** להרשות רק תיקייה מסוימת:
```python
ALLOWED = os.path.abspath("shared")

def is_allowed(path):
    return os.path.abspath(path).startswith(ALLOWED)
```

---

## 7. לוג – רישום כל הפקודות לקובץ

**השאלה:** "איך נדע מה הלקוח עשה אתמול?"

```python
def log(text):
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("server.log", "a", encoding="utf-8") as f:
        f.write(f"[{now}] {text}\n")
```
- מצב `"a"` (append) – מוסיף לסוף הקובץ ולא דורס.
- `encoding="utf-8"` – כדי שעברית תישמר נכון (בעיקר ב-Windows).

---

## 8. שדה האורך – לשבור את מגבלת 9999

**השאלה:** "תוצאת `DIR` נחתכה. איך מתקנים?"

שלוש אפשרויות, מהפשוטה למתקדמת:
1. **להגדיל את השדה:** `LENGTH_FIELD = 8` → עד כ-100 מיליון בתים. שינוי של מספר אחד, כי כתבנו קבוע ולא `4` בכל מקום. (זו גם תשובה טובה ל"למה כתבת קבוע?")
2. **להשתמש ב-`send_file_bytes` גם לטקסט** – כבר יש לנו פרוטוקול לגודל לא מוגבל.
3. **`struct`** – אורך כמספר בינארי של 4 בתים, עד כ-4 מיליארד:
```python
import struct
sock.sendall(struct.pack("!I", len(data)) + data)           # שליחה
size = struct.unpack("!I", recv_exact(sock, 4))[0]           # קבלה
```

**מלכודת עברית:** בעברית כל אות היא 2 בתים ב-UTF-8. `len("שלום")` הוא 4, אבל `len("שלום".encode())` הוא 8. לכן מודדים אורך **אחרי** `encode()`, כמו שעשינו.

---

## 9. שאלות קצרות שכדאי לדעת לענות עליהן בעל-פה

| שאלה | תשובה |
|---|---|
| מה ההבדל בין `send` ל-`sendall`? | `send` עלול לשלוח רק חלק ומחזיר כמה נשלח. `sendall` ממשיך עד שהכול נשלח. |
| מה זה `0.0.0.0` בשרת? | האזנה על כל כרטיסי הרשת. `127.0.0.1` = רק מאותו מחשב. |
| למה פורט 8820 ולא 80? | פורטים מתחת ל-1024 שמורים ודורשים הרשאות מנהל. |
| מה עושה `SO_REUSEADDR`? | מאפשר להריץ את השרת שוב מיד אחרי שנסגר, בלי לחכות שמערכת ההפעלה תשחרר את הפורט. |
| למה `import pyautogui` בתוך הפונקציה? | כדי שהשרת יעבוד גם במחשב בלי הספרייה. רק הפקודה הזו תיכשל. |
| מה עושה `finally`? | רץ תמיד, גם אחרי שגיאה. לכן שם סוגרים את ה-socket. |
| `recv` מחזיר `b""` – מה זה אומר? | הצד השני סגר את החיבור. בלי הבדיקה הזו הלולאה ב-`recv_exact` הייתה רצה לנצח. |
| למה `protocol.py` נפרד? | שני הצדדים חייבים לדבר **בדיוק** באותו פורמט. קוד משותף = אין סיכוי לאי-התאמה. |
| מה ההבדל בין TCP ל-UDP? | TCP: חיבור, סדר מובטח, בלי אובדן. UDP: בלי חיבור, מהיר, חבילות יכולות ללכת לאיבוד. לקבצים צריך TCP. |
| `subprocess.call` מול `subprocess.Popen`? | `call` מחכה שהתוכנה תיסגר (השרת תקוע!). `Popen` מפעיל וממשיך מיד. |

השורה האחרונה היא שאלה טובה במיוחד: אם מריצים `EXECUTE notepad.exe`, השרת שלנו **לא עונה ללקוח** עד שסוגרים את ה-Notepad. התיקון:
```python
subprocess.Popen(program)   # במקום subprocess.call
```

---

## 10. תרגילים לבד (מהקל לקשה)

1. הוסף פקודה `PWD` שמחזירה את התיקייה הנוכחית של השרת.
2. הוסף פקודה `HELP` שהשרת מחזיר את רשימת הפקודות שלו.
3. שנה את `TAKE_SCREENSHOT` כך שכל צילום יישמר בשם עם חותמת זמן, ו-`SEND_PHOTO` ישלח את האחרון.
4. העבר את `handle_command` למילון פקודות (רעיון 2).
5. תקן את `EXECUTE` כך שהשרת לא ייתקע (`Popen`).
6. הוסף סיסמה (רעיון 6).
7. הוסף לוג לקובץ (רעיון 7).
8. תמוך בשני לקוחות במקביל (רעיון 5) ובדוק עם שני טרמינלים של `client.py`.
9. **אתגר:** פקודת `UPLOAD file` – הפוך מ-`GET_FILE`: הלקוח שולח קובץ לשרת.
