# דף תרגילים – פתרון בעיות בפייתון

בכל תרגיל כתוב **פונקציה**. ליד כל תרגיל רשומים הכלים שכדאי להשתמש בהם, ודוגמאות של מה נכנס ומה צריך לצאת.

**אסור:** `max`, `min`, `sum`, `reversed`, `text[::-1]`, `endswith`, `count`. את הדברים האלה אתה בונה לבד עם לולאות ותנאים.

---

## איך ניגשים לבעיה – 5 שלבים

**לפני שכותבים שורת קוד אחת:**

1. **להבין.** מה נכנס לפונקציה? מה יוצא ממנה? תכתוב את זה במשפט אחד.
2. **דוגמאות.** תכתוב ביד 3 דוגמאות: קלט → פלט. לפחות אחת מהן "מוזרה": ריקה, לא תקינה, גבולית.
3. **לפתור ביד.** איך אתה היית עושה את זה עם עיפרון, בלי מחשב? תכתוב את הצעדים בעברית.
4. **לבחור כלים.** תסתכל על הצעדים ותשאל:

   | אם בצעדים שלך יש... | הכלי |
   |---|---|
   | "לכל אחד מ..." / "לעבור על כל ה..." | `for item in list:` |
   | "כל עוד..." / "עד ש..." | `while תנאי:` |
   | "לחזור שוב ושוב עד שמשהו קורה" | `while True:` + `break` |
   | "אם... אחרת..." | `if` / `elif` / `else` |
   | "לספור" / "לצבור" | משתנה שמתחיל ב-`0` או `""` או `[]` ומתעדכן בלולאה |
   | "זה עלול להיכשל" (קובץ לא קיים, לא מספר) | `try` / `except` |
   | "לחתוך חלק מהטקסט" | slicing: `text[a:b]` |

5. **לכתוב ולבדוק.** תריץ את הפונקציה על הדוגמאות משלב 2 עם `print`. אם משהו לא יוצא נכון – תעבור על הקוד שורה-שורה ביד עם הדוגמה.

---

## רמה 1 – חימום

### תרגיל 1: `build_length_field(text)`
בונה הודעה בפרוטוקול שלנו: אורך ב-4 ספרות ואחריו הטקסט.

כלים: `len`, `str`, `zfill`, f-string

```
build_length_field("abc")       → "0003abc"
build_length_field("")          → "0000"
build_length_field("DIR C:\\x") → "0008DIR C:\x"
```

### תרגיל 2: `parse_command(line)`
מקבלת שורה שהמשתמש הקליד. מחזירה **tuple** של (שם הפקודה באותיות גדולות, רשימת הפרמטרים). שורה ריקה או רק רווחים → `None`.

כלים: `strip`, `split`, slicing, `if`

```
parse_command("copy a.txt b.txt")   → ("COPY", ["a.txt", "b.txt"])
parse_command("   EXIT  ")          → ("EXIT", [])
parse_command("   ")                → None
```

### תרגיל 3: `safe_int(text)`
ממירה טקסט למספר. אם אי אפשר – מחזירה `None` (ולא קורסת!).

כלים: `int`, `try` / `except`

```
safe_int("42")    → 42
safe_int("-5")    → -5
safe_int(" 7 ")   → 7
safe_int("abc")   → None
safe_int("")      → None
```
**שאלה למחשבה:** למה לא פשוט לבדוק `text.isdigit()`? נסה את `"-5"` ואת `" 7 "`.

### תרגיל 4: `reverse_words(text)`
הופכת את סדר המילים במשפט. **חובה** להשתמש בלולאת `while` שרצה מהסוף להתחלה.

כלים: `split`, `while`, `join`

```
reverse_words("one two three")   → "three two one"
reverse_words("hello")           → "hello"
reverse_words("")                → ""
```

---

## רמה 2 – בעיות אמיתיות מהפרויקט

### תרגיל 5: `parse_message(msg)`
ההפך מתרגיל 1. מקבלת הודעה שלמה ומחזירה רק את התוכן. אם 4 התווים הראשונים הם לא מספר, או שהאורך לא מתאים לתוכן – מחזירה `None`.

כלים: slicing, `isdigit`, `int`, `len`, `if`

```
parse_message("0005hello")   → "hello"
parse_message("0000")        → ""
parse_message("00x5hello")   → None
parse_message("0009hello")   → None    (אמור להיות 9 תווים, יש 5)
```

### תרגיל 6: `check_params(name, args)`
מקבלת שם פקודה ורשימת פרמטרים. מחזירה `True` אם מספר הפרמטרים נכון לפקודה, אחרת `False`:
- `DIR`, `DELETE` – בדיוק 1
- `COPY` – בדיוק 2
- `EXECUTE` – לפחות 1
- `TAKE_SCREENSHOT`, `SEND_PHOTO`, `EXIT` – 0
- כל פקודה אחרת – `False`

כלים: `if` / `elif` / `else`, `len`, `or`

```
check_params("COPY", ["a", "b"])       → True
check_params("COPY", ["a"])            → False
check_params("EXECUTE", ["x", "y"])    → True
check_params("EXIT", [])               → True
check_params("HELLO", [])              → False
```

### תרגיל 7: `count_by_extension(files, ext)`
מקבלת רשימת שמות קבצים (כמו מה ש-`glob` מחזיר) וסיומת בלי נקודה. מחזירה כמה קבצים עם הסיומת הזו. לא משנה אם אותיות גדולות או קטנות.

כלים: `for`, `split`, `if`, מונה

```
count_by_extension(["a.txt", "b.jpg", "c.TXT"], "txt")         → 2
count_by_extension(["README", "x.txt"], "txt")                 → 1
count_by_extension(["backup.tar.gz", "data.gz"], "gz")         → 2
count_by_extension([], "txt")                                  → 0
```
רמז: מה מחזיר `"backup.tar.gz".split(".")`? ואיך מגיעים לאיבר **האחרון** ברשימה?

### תרגיל 8: `largest_file(names, sizes)`
שתי רשימות באותו אורך: שמות קבצים וגדלים. מחזירה את **שם** הקובץ הגדול ביותר. רשימות ריקות → `None`. **בלי `max`!**

כלים: `while` עם אינדקס, `if`

```
largest_file(["a.txt", "b.jpg", "c.png"], [100, 5000, 300])   → "b.jpg"
largest_file(["only.txt"], [7])                                → "only.txt"
largest_file([], [])                                           → None
```

### תרגיל 9: `count_errors(path)`
מקבלת נתיב לקובץ לוג. סופרת כמה שורות **מתחילות** ב-`ERROR` (גם אם יש רווחים לפני). אם הקובץ לא קיים – מחזירה `-1`.

כלים: `with open(..., "r")`, `for line in f`, `strip`, `startswith`, `try` / `except`

קובץ לדוגמה `server.log`:
```
INFO server started
ERROR file not found
  ERROR permission denied
INFO client connected
this is not an ERROR line
```
```
count_errors("server.log")      → 2
count_errors("no_such.log")     → -1
```

### תרגיל 10: `make_backup_name(filename, now)`
בונה שם לקובץ גיבוי עם תאריך ושעה לפני הסיומת. `now` הוא אובייקט `datetime`.

כלים: `split`, `join`, slicing, f-string, `strftime`

```python
import datetime
now = datetime.datetime(2026, 12, 15, 14, 30)

make_backup_name("report.txt", now)      → "report_20261215_1430.txt"
make_backup_name("a.tar.gz", now)        → "a.tar_20261215_1430.gz"
make_backup_name("README", now)          → "README_20261215_1430"
```

---

## רמה 3 – אתגר

### תרגיל 11: `receive_exact(chunks, size)`
סימולציה של `recv_exact` בלי רשת. `chunks` היא רשימה של חתיכות טקסט שמגיעות אחת אחרי השנייה (כמו `recv`). צריך לאסוף חתיכות עד שיש **לפחות** `size` תווים, ולהחזיר בדיוק `size` תווים. אם נגמרו החתיכות לפני זה (החיבור נסגר) – `None`.

כלים: `while len(received) < size`, אינדקס, slicing

```
receive_exact(["ab", "cde", "f"], 4)    → "abcd"
receive_exact(["hello"], 5)             → "hello"
receive_exact(["ab", "c"], 10)          → None
receive_exact([], 0)                    → ""
```

### תרגיל 12: `split_stream(stream)`
ב-TCP כמה הודעות יכולות להגיע **דבוקות** אחת לשנייה. מקבלת טקסט עם כמה הודעות בפרוטוקול שלנו ומחזירה רשימה של התכנים. אם ההודעה האחרונה לא הגיעה בשלמותה – לא מכניסים אותה.

כלים: `while`, אינדקס שזז קדימה, slicing, `isdigit`, `int`

```
split_stream("0003abc0002hi")          → ["abc", "hi"]
split_stream("0000")                   → [""]
split_stream("0003abc0005hel")         → ["abc"]       (ההודעה השנייה חסרה)
split_stream("")                       → []
```
רמז: תחזיק משתנה `i` שמצביע איפה אתה נמצא בטקסט. אחרי כל הודעה – בכמה צריך לקדם אותו?

### תרגיל 13: `is_jpg(path)`
כל קובץ JPG מתחיל בשני הבתים `b"\xff\xd8"`. מחזירה `True` אם הקובץ הוא JPG, אחרת `False`. קובץ שלא קיים → `False`.

כלים: `with open(..., "rb")`, `read`, slicing של bytes, `try` / `except`

```
is_jpg("../submission/screen.jpg") → True
is_jpg("lesson.md")     → False
is_jpg("nothing.jpg")   → False
```
**שאלה למחשבה:** מה היה קורה עם `"r"` במקום `"rb"`?

### תרגיל 14: משחק ניחוש
תוכנית (לא פונקציה שמחזירה ערך): המחשב בוחר מספר אקראי בין 1 ל-100. המשתמש מנחש, והמחשב עונה "גדול יותר" / "קטן יותר" / "נכון!". בסוף מדפיסים בכמה ניסיונות הצליח. אם המשתמש מקליד משהו שהוא לא מספר – מדפיסים "זה לא מספר" וממשיכים (וזה לא נספר כניסיון).

כלים: `random.randint`, `while True`, `break`, `input`, `isdigit` או `try`, `if` / `elif` / `else`, מונה

```
נחש מספר: 50
גדול יותר
נחש מספר: abc
זה לא מספר
נחש מספר: 75
קטן יותר
נחש מספר: 63
נכון! הצלחת ב-3 ניסיונות
```
