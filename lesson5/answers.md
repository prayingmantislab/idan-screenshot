# דף תשובות למורה – פתרון בעיות בפייתון

מתאים לדף התרגילים [exercises.md](exercises.md). לכל תרגיל: מה הוא בודק, רמזים לתת בהדרגה, פתרון, טעויות נפוצות ושאלת המשך.

---

## איך להעביר את התרגול

**המטרה היא הדרך, לא רק הפתרון.** מה לחפש תוך כדי:

1. **לפני הקוד:** בקשו ממנו להגיד בקול מה נכנס ומה יוצא, ולכתוב 3 דוגמאות. אם הוא קופץ ישר לקוד – עצרו אותו.
2. **כשהוא תקוע:** לא לתת פתרון. לשאול לפי הסדר:
   - "איך היית עושה את זה ביד, על הדוגמה הראשונה?"
   - "מה חוזר על עצמו בצעדים שלך?" (→ לולאה)
   - "מתי עוצרים?" (→ תנאי הלולאה)
   - "מה צריך לזכור בין סיבוב לסיבוב?" (→ משתנה מחוץ ללולאה)
   - ורק אז – הרמזים המדורגים שבכל תרגיל.
3. **כשיש באג:** "תעבור איתי על הקוד שורה-שורה עם הדוגמה הזו. מה הערך של `i` עכשיו?" (הרצה יבשה / trace table).
4. **אחרי שעובד:** "מה יקרה אם הקלט ריק? אם הוא לא תקין?" – מקרי קצה הם ההבדל בין פתרון טוב לפתרון שעובד רק על הדוגמה.

### מחוון מוצע (לכל תרגיל)

| קריטריון | נקודות |
|---|---|
| כתב דוגמאות קלט/פלט לפני הקוד | 1 |
| עובד על הדוגמאות הרגילות | 2 |
| מטפל במקרי הקצה (ריק / לא תקין) | 1 |
| קוד קריא: שמות משתנים ברורים, בלי שורות מיותרות | 1 |

### טבלת זמנים מוערכת

| רמה | תרגילים | זמן |
|---|---|---|
| 1 | 1–4 | 20–30 דק' |
| 2 | 5–10 | 45–60 דק' |
| 3 | 11–14 | 45–60 דק' |
| 4 | 15–20 | 90–120 דק' |

לא חייבים הכול בפעם אחת. רמה 2 היא העיקר – היא הכי קרובה למה שהיה בעבודה.

---

## רמה 1

### תרגיל 1: `build_length_field`
**בודק:** `zfill`, המרה `int → str`, f-string.

**רמזים:** (1) מה מחזיר `len("abc")`? איזה סוג זה? (2) איך הופכים `3` ל-`"0003"`?

**פתרון:**
```python
def build_length_field(text):
    length = str(len(text)).zfill(4)
    return f"{length}{text}"
```

**טעויות נפוצות:**
```text
len(text).zfill(4)        ← AttributeError: ל-int אין zfill. קודם str()
str(len(text).zfill(4))   ← אותה טעות, הסוגריים במקום הלא נכון
```

**שאלת המשך:** "בפרויקט מודדים את האורך אחרי `encode()`. למה? מה `len("שלום")` לעומת `len("שלום".encode())`?" (4 מול 8 – אות עברית היא 2 בתים.)

---

### תרגיל 2: `parse_command`
**בודק:** `strip`, `split`, slicing של רשימה, החזרת tuple, טיפול בקלט ריק.

**רמזים:** (1) מה מחזיר `"   ".split()`? (2) איך לוקחים את כל הרשימה חוץ מהאיבר הראשון?

**פתרון:**
```python
def parse_command(line):
    parts = line.strip().split()
    if len(parts) == 0:
        return None
    name = parts[0].upper()
    args = parts[1:]
    return (name, args)
```

**טעויות נפוצות:**
```text
parts[0] לפני בדיקת ריק          ← IndexError על "   "
split(" ") במקום split()          ← "a  b".split(" ") נותן ['a', '', 'b']
```

**שאלת המשך:** "מה יקרה עם `COPY "my file.txt" b.txt` – קובץ עם רווח בשם?" (יפורק ל-3 פרמטרים. זו מגבלה אמיתית של הפרוטוקול בעבודה.)

---

### תרגיל 3: `safe_int`
**בודק:** `try` / `except`, וההבדל בין `isdigit` ל-`int`.

**רמז:** "מה קורה כשמריצים `int("abc")`? איך תופסים את זה?"

**פתרון:**
```python
def safe_int(text):
    try:
        return int(text)
    except Exception:
        return None
```

**תשובה לשאלה למחשבה:** `"-5".isdigit()` הוא `False` (מינוס הוא לא ספרה) ו-`" 7 ".isdigit()` הוא `False` (רווח), אבל `int` מצליח בשניהם. כלומר `isdigit` מחמיר יותר מ-`int`. בפרויקט זה דווקא מתאים: שדה אורך חייב להיות 4 ספרות בדיוק.

**שאלת המשך:** "איפה בפרויקט השתמשנו ב-`isdigit` ואיפה ב-`try`? למה?"

---

### תרגיל 4: `reverse_words`
**בודק:** `while` עם אינדקס שיורד, `join`.

**רמזים:** (1) מה האינדקס של המילה האחרונה? (`len(words) - 1`) (2) מתי עוצרים? (כשעוברים את 0)
** "מה משתנה בכל סיבוב, ומתי עוצרים?"**
**פתרון:**
```python
def reverse_words(text):
    words = text.split()
    result = []
    i = len(words) - 1
    while i >= 0:
        result.append(words[i])
        i = i - 1
    return " ".join(result)
```

**טעויות נפוצות:**
```text
i = len(words)          ← IndexError: האינדקס האחרון הוא len-1
while i > 0             ← המילה הראשונה (אינדקס 0) לא נכנסת
שכח i = i - 1           ← לולאה אינסופית
```

**שאלת המשך:** "איך היית עושה את זה עם `for`?" (`for word in words: result = [word] + result`)

---

## רמה 2

### תרגיל 5: `parse_message`
**בודק:** slicing בשני חלקים, `isdigit`, השוואת אורכים. זו בדיוק `recv_msg` מהפרויקט.

**רמזים:** (1) איך לוקחים את 4 התווים הראשונים? ואת כל השאר? (2) מתי ההודעה לא תקינה? יש שני מקרים.

**פתרון:**
```python
def parse_message(msg):
    length_text = msg[:4]
    if not length_text.isdigit():
        return None
    content = msg[4:]
    if len(content) != int(length_text):
        return None
    return content
```

**טעויות נפוצות:**
```text
int(msg[:4]) לפני isdigit     ← קורס על "00x5"
msg[4:int(length)]            ← טעות: הסוף צריך להיות 4+length, לא length
```

**שאלת המשך:** "בפרויקט `recv_msg` לא בודקת שהאורך מתאים. למה שם זה לא צריך?" (כי `recv_exact` קוראת **בדיוק** את מספר הבתים, כך שהאורך תמיד מתאים.)

---

### תרגיל 6: `check_params`
**בודק:** `if` / `elif` / `else` עם `or`, השוואות `==` ו-`>=`.

**רמז:** "תעשה קבוצות: אילו פקודות צריכות אותו מספר פרמטרים?"

**פתרון:**
```python
def check_params(name, args):
    if name == "DIR" or name == "DELETE":
        return len(args) == 1
    elif name == "COPY":
        return len(args) == 2
    elif name == "EXECUTE":
        return len(args) >= 1
    elif name == "TAKE_SCREENSHOT" or name == "SEND_PHOTO" or name == "EXIT":
        return len(args) == 0
    else:
        return False
```

**הטעות הכי חשובה לתפוס:**
```text
if name == "DIR" or "DELETE":
```
זה **תמיד** `True`. פייתון קורא את זה כ-`(name == "DIR") or ("DELETE")`, ומחרוזת לא ריקה נחשבת אמת. כדאי לתת לו להריץ `check_params("HELLO", ["x"])` ולראות בעצמו שמתקבל `True`.

**טעות נוספת:**
```text
if len(args) == 1: return True
else: return False        ← עובד, אבל ארוך. len(args) == 1 כבר מחזיר True/False
```

**שאלת המשך:** "איפה הלוגיקה הזו נמצאת בפרויקט?" (`handle_command` ב-[server.py](../submission/server.py), בתנאים כמו `name == "COPY" and len(args) == 2`.)

---

### תרגיל 7: `count_by_extension`
**בודק:** `for` על רשימה, `split`, אינדקס שלילי, מונה, השוואה בלי תלות באותיות.

**רמזים:** (1) `"a.tar.gz".split(".")` → `['a', 'tar', 'gz']`. (2) `list[-1]` הוא האיבר האחרון. (3) מה יוצא מ-`"README".split(".")`?

**פתרון:**
```python
def count_by_extension(files, ext):
    count = 0
    for name in files:
        parts = name.split(".")
        if len(parts) > 1 and parts[-1].lower() == ext.lower():
            count = count + 1
    return count
```

**טעויות נפוצות:**
```text
parts[1] במקום parts[-1]       ← "backup.tar.gz" נותן "tar"
בלי len(parts) > 1             ← קובץ בשם "txt" (בלי נקודה) ייספר
בלי lower()                    ← "c.TXT" לא נספר
count = 0 בתוך הלולאה          ← מתאפס בכל סיבוב, התוצאה תמיד 0 או 1
```

**שאלת המשך:** "איך היית משנה את זה כך שתחזיר את **רשימת** הקבצים ולא את הכמות?"

---

### תרגיל 8: `largest_file`
**בודק:** אלגוריתם "מציאת מקסימום" – הקלאסי. שתי רשימות מקבילות עם אותו אינדקס.

**רמזים:** (1) "אם הייתי מראה לך כרטיסים אחד-אחד, מה היית זוכר בראש?" (את הגדול עד עכשיו) (2) "עם מי מתחילים?" (עם הראשון) (3) "צריך לזכור את הגודל או את המיקום?" (המיקום – ממנו מקבלים גם את השם)

**פתרון:**
```python
def largest_file(names, sizes):
    if len(names) == 0:
        return None
    best = 0
    i = 1
    while i < len(sizes):
        if sizes[i] > sizes[best]:
            best = i
        i = i + 1
    return names[best]
```

**טעויות נפוצות:**
```text
biggest = 0 ומשווים ערכים      ← עובד לגדלים, אבל נכשל אם כל המספרים שליליים.
                                   עדיף להתחיל מהאיבר הראשון
שומר רק את הגודל                ← ואז לא יודע איזה שם להחזיר
```

**שאלת המשך:** "מה מוחזר כששני קבצים באותו גודל? ואם תשנה `>` ל-`>=`?" (עם `>` – הראשון מביניהם. עם `>=` – האחרון.)

---

### תרגיל 9: `count_errors`
**בודק:** קריאת קובץ טקסט, `for line in f`, `strip`, `startswith`, `try` סביב פתיחת קובץ.

**רמזים:** (1) מה יש בסוף כל `line`? (`\n`) ובהתחלה של השורה השלישית? (רווחים) (2) איזו שגיאה זורק `open` על קובץ שלא קיים?

**פתרון:**
```python
def count_errors(path):
    try:
        count = 0
        with open(path, "r") as f:
            for line in f:
                if line.strip().startswith("ERROR"):
                    count = count + 1
        return count
    except Exception:
        return -1
```

**טעויות נפוצות:**
```text
if "ERROR" in line        ← סופר גם את "this is not an ERROR line"
בלי strip()               ← "  ERROR permission denied" לא נספר
f.read() ואז for c in ... ← עובר על תווים, לא על שורות
```

**שאלת המשך:** "שנה כך שתחזיר רשימה של הודעות השגיאה עצמן, בלי המילה ERROR." (`line.strip()[6:]` – slicing.)

---

### תרגיל 10: `make_backup_name`
**בודק:** `split` ו-`join` כפעולות הפוכות, slicing של רשימה, `strftime`, f-string.

**רמזים:** (1) איך מפרידים את הסיומת? (2) ב-`"a.tar.gz"`, מה צריך לחבר בחזרה? (`["a", "tar"]` עם נקודה) (3) `%Y%m%d_%H%M`.

**פתרון:**
```python
def make_backup_name(filename, now):
    stamp = now.strftime("%Y%m%d_%H%M")
    parts = filename.split(".")
    if len(parts) == 1:
        return f"{filename}_{stamp}"
    base = ".".join(parts[:-1])
    return f"{base}_{stamp}.{parts[-1]}"
```

**טעויות נפוצות:**
```text
parts[0] + "_" + stamp + "." + parts[1]   ← "a.tar.gz" הופך ל-"a_..._.tar" (ה-gz נעלם)
%m ו-%M מתבלבלים                          ← %m חודש, %M דקות
```

**שאלת המשך:** "למה הפונקציה מקבלת את `now` כפרמטר ולא קוראת בעצמה ל-`datetime.now()`?" (כדי שאפשר יהיה לבדוק אותה – התוצאה תמיד אותה תוצאה. עם `now()` בתוך הפונקציה, כל הרצה נותנת משהו אחר.)

---

## רמה 3

### תרגיל 11: `receive_exact`
**בודק:** בדיוק הלולאה מ-`recv_exact` בפרויקט. זה הרעיון הכי חשוב בעבודה – אם הוא פותר את זה לבד, הוא הבין את הפרויקט.

**רמזים:** (1) מה התנאי להמשיך לקבל? (2) מה עושים כשנגמרו החתיכות? (3) מה אם קיבלנו יותר מדי?

**פתרון:**
```python
def receive_exact(chunks, size):
    received = ""
    i = 0
    while len(received) < size:
        if i >= len(chunks):
            return None
        received = received + chunks[i]
        i = i + 1
    return received[:size]
```

**טעויות נפוצות:**
```text
for chunk in chunks: received += chunk   ← לוקח הכול, לא עוצר ב-size
בלי בדיקת i >= len(chunks)              ← IndexError במקום None
מחזיר received בלי [:size]               ← "abcde" במקום "abcd"
```

**שאלת המשך:** "בפרויקט אין `[:size]` בסוף. למה שם לא מקבלים יותר מדי?" (כי שם מבקשים `recv(size - len(received_data))` – רק את מה שחסר.)

---

### תרגיל 12: `split_stream`
**בודק:** `while` עם אינדקס שקופץ בגדלים משתנים – התרגיל הכי קשה בדף. מראה למה צריך שדה אורך ב-TCP.

**רמזים:** (1) "בדוגמה הראשונה, איפה מתחילה ההודעה השנייה?" (באינדקס 7 = 4 + 3) (2) "אז כמה מוסיפים ל-`i` אחרי כל הודעה?" (4 + האורך) (3) "איך יודעים שההודעה לא שלמה?"

**פתרון:**
```python
def split_stream(stream):
    messages = []
    i = 0
    while i + 4 <= len(stream):
        length_text = stream[i:i + 4]
        if not length_text.isdigit():
            break
        length = int(length_text)
        if i + 4 + length > len(stream):
            break
        messages.append(stream[i + 4:i + 4 + length])
        i = i + 4 + length
    return messages
```

**טעויות נפוצות:**
```text
i = i + length             ← שוכח את 4 התווים של שדה האורך, קורא זבל
while i < len(stream)      ← על "00" יקרא "00" כשדה אורך (=0) למרות שזה רק חצי שדה
בלי בדיקת "הודעה שלמה"     ← "0003abc0005hel" נותן ["abc", "hel"] – ו-hel זה לא מה שנשלח
```

**כדאי לעשות טבלת מעקב** על `"0003abc0002hi"`:

| סיבוב | i | `stream[i:i+4]` | length | הודעה | i חדש |
|---|---|---|---|---|---|
| 1 | 0 | `"0003"` | 3 | `"abc"` | 7 |
| 2 | 7 | `"0002"` | 2 | `"hi"` | 13 |
| – | 13 | עצירה: `13 + 4 > 13` | | | |

**שאלת המשך:** "מה עושים עם ההודעה החלקית בעולם האמיתי?" (שומרים אותה בצד ומחכים להמשך מה-`recv` הבא.)

---

### תרגיל 13: `is_jpg`
**בודק:** קובץ בינארי, `bytes` לעומת `str`, `try`.

**רמזים:** (1) `f.read(2)` קורא רק 2 בתים. (2) עם מה משווים? (`b"\xff\xd8"` – שימו לב ל-`b`)

**פתרון:**
```python
def is_jpg(path):
    try:
        with open(path, "rb") as f:
            start = f.read(2)
        return start == b"\xff\xd8"
    except Exception:
        return False
```

**טעויות נפוצות:**
```text
start == "\xff\xd8"      ← משווה bytes ל-str, תמיד False
open(path, "r")          ← UnicodeDecodeError, כי הבתים של JPG הם לא טקסט תקין
```

**תשובה לשאלה למחשבה:** ב-`"r"` פייתון מנסה לפענח את הבתים כטקסט (UTF-8), ו-`\xff` לא תקין שם – תתקבל שגיאה. וגם אם לא, הוא היה מחזיר `str` ולא `bytes`.

**שאלת המשך:** "איך הלקוח בפרויקט יכול לבדוק שהתמונה הגיעה תקינה?" (לקרוא ל-`is_jpg("screenshot.jpg")` אחרי השמירה.)

---

### תרגיל 14: משחק ניחוש
**בודק:** הכול ביחד – `while True` + `break`, `random`, `input`, אימות קלט, מונה.

**רמזים:** (1) "מתי המשחק נגמר?" (כשניחש נכון → `break`) (2) "מה עושים עם קלט לא תקין?" (`continue` – חוזרים לתחילת הלולאה, או `if/else` שעוטף את השאר) (3) "איפה מעלים את המונה – לפני או אחרי בדיקת הקלט?"

**פתרון:**
```python
import random

def play():
    secret = random.randint(1, 100)
    tries = 0
    while True:
        guess = input("נחש מספר: ").strip()
        if not guess.isdigit():
            print("זה לא מספר")
        else:
            tries = tries + 1
            number = int(guess)
            if number < secret:
                print("גדול יותר")
            elif number > secret:
                print("קטן יותר")
            else:
                print(f"נכון! הצלחת ב-{tries} ניסיונות")
                break
```

**טעויות נפוצות:**
```text
secret = random.randint(...) בתוך הלולאה   ← מספר חדש בכל ניחוש, אי אפשר לנצח
int(input(...)) ישר                         ← קורס על "abc"
tries += 1 לפני בדיקת isdigit               ← "abc" נספר כניסיון
if guess < secret                           ← TypeError: משווה str ל-int
```

**שאלת המשך:** "מה הכי מעט ניסיונות שמבטיחים ניצחון? מה האסטרטגיה?" (תמיד לנחש באמצע הטווח – 50, ואז 25 או 75... – מקסימום 7 ניסיונות. זה **חיפוש בינארי**, ונושא מצוין לשיחה על אלגוריתמים.)

---

## רמה 4

### תרגיל 15: `compress`
**בודק:** לולאה בתוך לולאה (או מונה שמתאפס), וטיפול ברצף האחרון.

**רמזים:** (1) "ביד, איך אתה סופר רצף? מתי הוא נגמר?" (2) "מאיפה מתחילים את הרצף הבא?"

**פתרון:**
```python
def compress(text):
    result = ""
    i = 0
    while i < len(text):
        length = 1
        while i + length < len(text) and text[i + length] == text[i]:
            length = length + 1
        result = result + str(length) + text[i]
        i = i + length
    return result
```

**טעויות נפוצות:**
```text
מוסיפים לתוצאה רק כשהתו משתנה      ← הרצף האחרון הולך לאיבוד
text[i + length] לפני בדיקת הגבול   ← IndexError
```

**שאלת המשך:** "מתי הדחיסה הזו דווקא **מגדילה** את הטקסט?" (כשאין רצפים: `"abc"` → `"1a1b1c"`.)

---

### תרגיל 16: `decompress`
**בודק:** צבירה של מספר רב-ספרתי, ואימות קלט.

**רמזים:** (1) "כשאתה רואה ספרה, אתה כבר יודע את המספר המלא?" (2) "איפה שומרים את הספרות עד שמגיע תו?" (3) "מה צריך להיות במשתנה הזה בסוף?" (ריק)

**פתרון:**
```python
def decompress(code):
    result = ""
    digits = ""
    for ch in code:
        if ch.isdigit():
            digits = digits + ch
        elif digits == "":
            return None
        else:
            result = result + ch * int(digits)
            digits = ""
    if digits != "":
        return None
    return result
```

**טעויות נפוצות:**
```text
int(ch) לכל ספרה בנפרד          ← "12x" נכשל
שכח digits = "" אחרי תו         ← המספרים נדבקים זה לזה
בלי בדיקה אחרי הלולאה           ← "3a5" מחזיר "aaa" במקום None
```

**שאלת המשך:** "האם תמיד `decompress(compress(x)) == x`?" (לא, אם יש ספרות בטקסט המקורי.)

---

### תרגיל 17: `group_by_extension`
**בודק:** מילון של רשימות. אם עוד לא למדתם מילון, להסביר קודם: `d = {}`, `d[key] = []`, `key in d`.

**רמזים:** (1) "מה המפתח ומה הערך?" (2) "מה עושים בפעם הראשונה שרואים סיומת?"

**פתרון:**
```python
def group_by_extension(files):
    groups = {}
    for name in files:
        parts = name.split(".")
        ext = ""
        if len(parts) > 1:
            ext = parts[-1].lower()
        if ext not in groups:
            groups[ext] = []
        groups[ext].append(name)
    return groups
```

**טעויות נפוצות:**
```text
groups[ext].append(...) בלי ליצור רשימה   ← KeyError
groups[ext] = [name]                      ← דורס את הקבצים הקודמים
שומר את name.lower()                      ← רק המפתח באותיות קטנות, לא שם הקובץ
```

**שאלת המשך:** "איך מדפיסים לכל סיומת כמה קבצים יש?" (`for ext in groups: print(ext, len(groups[ext]))`)

---

### תרגיל 18: `split_args`
**בודק:** מעבר תו-תו עם "מצב" (בתוך מרכאות או לא). זה הפתרון למגבלה מתרגיל 2.

**רמזים:** (1) "אילו שלושה סוגי תווים יש?" (מרכאה, רווח, כל השאר) (2) "מה עושים עם רווח בתוך מרכאות?" (3) "איך מבדילים בין `\"\"` לבין כלום?"

**פתרון:**
```python
def split_args(line):
    args = []
    current = ""
    started = False
    inside_quotes = False
    for ch in line:
        if ch == '"':
            inside_quotes = not inside_quotes
            started = True
        elif ch == " " and not inside_quotes:
            if started:
                args.append(current)
            current = ""
            started = False
        else:
            current = current + ch
            started = True
    if inside_quotes:
        return None
    if started:
        args.append(current)
    return args
```

**טעויות נפוצות:**
```text
בודק current != "" במקום started    ← 'a ""' מאבד את הפרמטר הריק
שכח להוסיף את current אחרי הלולאה   ← הפרמטר האחרון נעלם
```

**שאלת המשך:** "איך היית מאפשר מרכאה בתוך שם קובץ?"

---

### תרגיל 19: `feed`
**בודק:** פירוק זרם כשההודעות נחתכות בין `recv` ל-`recv`.

**רמזים:** (1) "מה עושים קודם עם `buffer` ו-`chunk`?" (מחברים) (2) "כשאין הודעה שלמה, מה מחזירים כשארית?"

**פתרון:**
```python
def feed(buffer, chunk):
    data = buffer + chunk
    messages = []
    while len(data) >= 4:
        end = 4 + int(data[:4])
        if len(data) < end:
            break
        messages.append(data[4:end])
        data = data[end:]
    return (messages, data)
```

**טעויות נפוצות:**
```text
מפרק רק את chunk                ← ההתחלה שנשמרה ב-buffer הולכת לאיבוד
חותך את שדה האורך לפני הבדיקה   ← בשארית חסרות 4 הספרות
```

**תשובה לשאלה למחשבה:** ההמשך של ההודעה יגיע ב-`recv` הבא. אם זורקים את ההתחלה, גם כל ההודעות שאחריה ייקראו לא נכון.

---

### תרגיל 20: `run_server`
**בודק:** חיבור של פונקציות קיימות, ניהול מצב, ופירוק בעיה גדולה לצעדים. תלוי בתרגילים 2 ו-6.

**רמזים:** (1) "מה השלבים לכל שורה?" (לפרק → לבדוק → לבצע → לענות) (2) "מה משתנה בין פקודה לפקודה?" (רשימת הקבצים)

**פתרון:**
```python
def run_server(files, commands):
    folder = list(files)
    replies = []
    for line in commands:
        parsed = parse_command(line)
        if parsed is None:
            continue
        name, args = parsed
        if not check_params(name, args):
            replies.append("ERROR")
        elif name == "EXIT":
            replies.append("BYE")
            break
        elif name == "DIR":
            found = []
            for file in folder:
                parts = file.split(".")
                if len(parts) > 1 and parts[-1].lower() == args[0].lower():
                    found.append(file)
            if len(found) == 0:
                replies.append("EMPTY")
            else:
                replies.append(" ".join(found))
        elif name == "COPY" or name == "DELETE":
            if args[0] not in folder:
                replies.append("NOT FOUND")
            else:
                if name == "DELETE":
                    folder.remove(args[0])
                elif args[1] not in folder:
                    folder.append(args[1])
                replies.append("OK")
        else:
            replies.append("ERROR")
    return replies
```

**טעויות נפוצות:**
```text
folder = files                ← לא עותק, הרשימה המקורית משתנה
בלי else בסוף                 ← EXECUTE תקין לפי check_params ולא מקבל תשובה
```

**שאלת המשך:** "איך היית מחבר את זה לשרת האמיתי?" (לכל `recv_msg` – להריץ פקודה אחת ולשלוח את התשובה עם `send_msg`.)
