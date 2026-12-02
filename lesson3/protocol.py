"""פרוטוקול ההודעות - תרגיל. ממלאים את ה-TODO ובודקים עם: python3 test_protocol.py

כל הודעת טקסט נשלחת כך:  [אורך ב-4 ספרות][התוכן]
למשל: "DIR ."  ->  b"0005DIR ."

סדר מומלץ: TODO 2 (send_msg), אחר כך TODO 1 (recv_exact), ואחר כך TODO 3 (recv_msg).
"""

LENGTH_FIELD = 4  # אורך שדה האורך בבתים


def recv_exact(sock, size):
    """מקבל בדיוק size בתים ומחזיר אותם.

    הבעיה: recv(n) מחזיר *עד* n בתים. אם ביקשת 6 והגיעו רק 3,
    תקבל 3. לכן צריך לבקש שוב ושוב עד שיש size בתים בסך הכול.
    """
    # TODO 1: כל שורה כאן היא שורת קוד אחת שאתה כותב.
    #
    # שורה 1: צור משתנה ריק שיאסוף את הבתים שהגיעו.
    #         (רמז: מחרוזת בתים ריקה נכתבת b"")
    recv_byte = b""
    # שורה 2: לולאת while שממשיכה כל עוד אספת פחות מ-size בתים.
    #         (רמז: len של המשתנה מול size)
    while len(recv_byte) < size:
        chunk = sock.recv(size - len(recv_byte))
        if (not chunk):
            print ("connection error")
        recv_byte += chunk
    return recv_byte

    # שורה 3 (בתוך הלולאה): קבל עוד בתים מה-socket והוסף אותם למשתנה.
    #         כמה לבקש? לא size, אלא רק כמה שעוד *חסר*.
    #         (רמז: sock.recv(...) ו- +=)
    #
    # שורה 4 (אחרי הלולאה): החזר את מה שאספת.
    b""
    pass


def send_msg(sock, text):
    """שולח הודעת טקסט עם שדה אורך של 4 ספרות."""
    # TODO 2: כל שורה כאן היא שורת קוד אחת שאתה כותב.
    #
    # שורה 1: הפוך את text לבתים ושמור במשתנה.
    #         (רמז: encode)
    msg = text.encode()
    # שורה 2: חשב את אורך ההודעה *בבתים*, הפוך למחרוזת, ורפד ל-4 ספרות.
    #         5 צריך להפוך ל-"0005".
    #         (רמז: len, str, zfill. ושים לב: len של הבתים, לא של text. למה?)
    if (len(msg)> 9999):
        msg = msg[:9999]
    sock.sendall(str(len(msg).zfill(LENGTH_FIELD).encode() + msg))
    # שורה 3: שלח את שדה האורך ואחריו את ההודעה, בפעולה אחת.
    #         שדה האורך הוא str וההודעה היא bytes. אי אפשר לחבר ביניהם. מה חסר?
    #         (רמז: sendall, encode, +)
    pass


def recv_msg(sock):
    """מקבל הודעת טקסט אחת ומחזיר אותה כמחרוזת."""
    # TODO 3: כל שורה כאן היא שורת קוד אחת שאתה כותב.
    #
    # שורה 1: קבל בדיוק 4 בתים (שדה האורך), הפוך לטקסט ואז למספר.
    #         b"0005" -> "0005" -> 5
    #         (רמז: recv_exact שכתבת, LENGTH_FIELD, decode, int)
    recieved = recv_exact(sock, LENGTH_FIELD).decode()
    if (not recieved.isdigit()):
        print ("length field error")
    return recieved
    # שורה 2: קבל בדיוק כמה בתים שהמספר אומר, הפוך לטקסט והחזר.
    #         (רמז: שוב recv_exact, ואז decode)
    pass
