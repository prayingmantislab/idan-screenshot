"""בדיקות ל-protocol.py של שיעור 4. הרצה: python3 test_protocol.py

משתמש ב-socketpair: שני socket מחוברים זה לזה בתוך המחשב, בלי שרת ובלי פורט.
"""
import socket
import threading

import protocol

BIG = 2_000_000  # בערך בגודל של צילום מסך


def run(name, test):
    """מריץ בדיקה אחת. כל תקלה (שגיאה, timeout, תוצאה שגויה) נחשבת כשלון."""
    a, b = socket.socketpair()
    a.settimeout(3)  # בלי timeout, פונקציה לא מוכנה תגרום לתוכנית להיתקע
    b.settimeout(3)
    try:
        ok = test(a, b)
        reason = ""
    except socket.timeout:
        ok, reason = False, "  (נתקע - אולי הפונקציה עדיין לא ממומשת?)"
    except Exception as e:
        ok, reason = False, f"  ({type(e).__name__}: {e})"
    finally:
        a.close()
        b.close()
    print(("עבר  " if ok else "נכשל ") + name + reason)
    return ok


def send_in_background(func, *args):
    """מריץ שליחה ברקע (thread).

    קובץ גדול לא נכנס כולו לחוצץ של ה-socket, ולכן sendall מחכה
    עד שמישהו בצד השני קורא. בלי thread, השולח והמקבל היו מחכים זה לזה לנצח.
    """
    errors = []

    def job():
        try:
            func(*args)
        except Exception as e:
            errors.append(e)

    t = threading.Thread(target=job, daemon=True)
    t.start()
    return t, errors


def recv_all_now(sock, size):
    """קורא בדיוק size בתים בלי להשתמש בקוד של התלמיד."""
    data = b""
    while len(data) < size:
        chunk = sock.recv(size - len(data))
        if not chunk:
            break
        data += chunk
    return data


def test_send_format(a, b):
    protocol.send_file_bytes(a, b"hello")
    expected = b"0001" + b"5" + b"hello"
    return recv_all_now(b, len(expected)) == expected


def test_send_format_big(a, b):
    data = b"x" * 12345
    expected = b"0005" + b"12345" + data
    t, errors = send_in_background(protocol.send_file_bytes, a, data)
    got = recv_all_now(b, len(expected))
    t.join(2)
    if errors:
        raise errors[0]
    return got == expected


def test_recv(a, b):
    a.sendall(b"0001" + b"5" + b"hello")
    return protocol.recv_file_bytes(b) == b"hello"


def test_binary(a, b):
    # כל 256 הערכים האפשריים של בית. רובם בכלל לא טקסט, ו-decode היה נכשל.
    data = bytes(range(256)) * 4
    protocol.send_file_bytes(a, data)
    return protocol.recv_file_bytes(b) == data


def test_big_then_text(a, b):
    # קובץ של 2MB ומיד אחריו הודעת טקסט. שניהם צריכים להגיע שלמים ובנפרד.
    data = bytes(range(256)) * (BIG // 256)

    def send_both():
        protocol.send_file_bytes(a, data)
        protocol.send_msg(a, "נשמר")

    t, errors = send_in_background(send_both)
    got_file = protocol.recv_file_bytes(b)
    got_text = protocol.recv_msg(b)
    t.join(2)
    if errors:
        raise errors[0]
    return got_file == data and got_text == "נשמר"


def main():
    tests = [
        ('send_file_bytes(b"hello") שולח b"0001" + b"5" + b"hello"', test_send_format),
        ('קובץ של 12345 בתים נשלח עם b"0005" + b"12345"', test_send_format_big),
        ('recv_file_bytes מחזיר b"hello"', test_recv),
        ("קובץ בינארי (לא טקסט) מגיע בלי שינוי", test_binary),
        ("קובץ של 2MB ואחריו הודעת טקסט מגיעים שלמים", test_big_then_text),
    ]
    results = [run(name, test) for name, test in tests]
    print(f"\n{sum(results)} מתוך {len(results)} בדיקות עברו")


if __name__ == "__main__":
    main()
