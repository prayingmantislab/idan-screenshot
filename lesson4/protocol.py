"""פרוטוקול ההודעות - שיעור 4. בודקים עם: python3 test_protocol.py

חלק א (מוכן, מה שכתבת בשיעור 3): הודעות טקסט.
    [אורך ב-4 ספרות][התוכן]         "DIR ."  ->  b"0005DIR ."

חלק ב (אתה כותב היום): קובץ בינארי, למשל תמונה. שתי שכבות:
    [כמה ספרות בגודל - 4 בתים][הגודל][הבתים של הקובץ]
    קובץ של 1500000 בתים  ->  b"0007" + b"1500000" + <1500000 הבתים>

סדר מומלץ: TODO 1 (send_file_bytes), ואחר כך TODO 2 (recv_file_bytes).
"""

LENGTH_FIELD = 4  # אורך שדה האורך בבתים


# ---------- חלק א: טקסט (מוכן) ----------

def recv_exact(sock, size):
    """מקבל בדיוק size בתים ומחזיר אותם."""
    received_data = b""
    while len(received_data) < size:
        chunk = sock.recv(size - len(received_data))
        if not chunk:  # recv החזיר b"" = הצד השני סגר את החיבור
            raise ConnectionError("החיבור נסגר")
        received_data += chunk
    return received_data


def send_msg(sock, text):
    """שולח הודעת טקסט עם שדה אורך של 4 ספרות."""
    data = text.encode()
    if len(data) > 9999:
        raise ValueError("ההודעה ארוכה מדי לשדה של 4 ספרות")
    sock.sendall(str(len(data)).zfill(LENGTH_FIELD).encode() + data)


def recv_msg(sock):
    """מקבל הודעת טקסט אחת ומחזיר אותה כמחרוזת."""
    length = int(recv_exact(sock, LENGTH_FIELD).decode())
    return recv_exact(sock, length).decode()


# ---------- חלק ב: קובץ (אתה כותב) ----------

def send_file_bytes(sock, data):
    """שולח קובץ בינארי. data הוא כבר bytes (קראנו אותו עם "rb"), אז אין encode."""
    # TODO 1: כל שורה כאן היא שורת קוד אחת שאתה כותב.
    data_len = str(len(data))
    # שורה 1: הפוך את הגודל של data למחרוזת ושמור במשתנה.
    #         1500000 -> "1500000"
    #         (רמז: len, str)
    sock.send_all(str(len(data_len)).zfill(LENGTH_FIELD).encode + data_len.encode)
    # שורה 2: כמה ספרות יש במחרוזת הזו? רפד את המספר ל-4 ספרות.
    #         "1500000" -> 7 ספרות -> "0007"
    #         (רמז: len של המחרוזת משורה 1, str, zfill(LENGTH_FIELD))
    # שורה 3: שלח את שתי הכותרות ואחריהן את הקובץ, בפעולה אחת.
    #         "0007" ו-"1500000" הן str, ו-data הוא bytes. מה חסר?
    #         (רמז: sendall, encode, +)
    pass


def recv_file_bytes(sock):
    """מקבל קובץ בינארי ומחזיר אותו כ-bytes (בלי decode! זו תמונה, לא טקסט)."""
    # TODO 2: כל שורה כאן היא שורת קוד אחת שאתה כותב.
    digits = int(recv_exact(sock,LENGTH_FIELD).decode())
    # שורה 1: קבל 4 בתים והפוך למספר: כמה ספרות יש בגודל.
    #         b"0007" -> 7
    #         (רמז: recv_exact, LENGTH_FIELD, decode, int. בדיוק כמו ב-recv_msg)
    size = int(recv_exact(sock, digits).decode())
    # שורה 2: קבל בדיוק כמה בתים שהמספר משורה 1 אומר, והפוך למספר: הגודל.
    #         b"1500000" -> 1500000
    return (sock, size)
    # שורה 3: קבל בדיוק "גודל" בתים והחזר אותם כמו שהם.
    #         (רמז: recv_exact. ולמה *לא* decode?)
