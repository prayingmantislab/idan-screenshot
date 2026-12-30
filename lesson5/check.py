"""בודק את הפונקציות ב-solutions.py מול הדוגמאות מדף התרגילים."""
import datetime
import os
import tempfile

import solutions as s

NOW = datetime.datetime(2026, 12, 15, 14, 30)

# (שם פונקציה, ארגומנטים, תוצאה צפויה)
CASES = [
    ("build_length_field", ("abc",), "0003abc"),
    ("build_length_field", ("",), "0000"),
    ("build_length_field", ("DIR C:\\x",), "0008DIR C:\\x"),
    ("parse_command", ("copy a.txt b.txt",), ("COPY", ["a.txt", "b.txt"])),
    ("parse_command", ("   EXIT  ",), ("EXIT", [])),
    ("parse_command", ("   ",), None),
    ("safe_int", ("42",), 42),
    ("safe_int", ("-5",), -5),
    ("safe_int", (" 7 ",), 7),
    ("safe_int", ("abc",), None),
    ("safe_int", ("",), None),
    ("reverse_words", ("one two three",), "three two one"),
    ("reverse_words", ("hello",), "hello"),
    ("reverse_words", ("",), ""),
    ("parse_message", ("0005hello",), "hello"),
    ("parse_message", ("0000",), ""),
    ("parse_message", ("00x5hello",), None),
    ("parse_message", ("0009hello",), None),
    ("check_params", ("COPY", ["a", "b"]), True),
    ("check_params", ("COPY", ["a"]), False),
    ("check_params", ("EXECUTE", ["x", "y"]), True),
    ("check_params", ("EXIT", []), True),
    ("check_params", ("HELLO", []), False),
    ("count_by_extension", (["a.txt", "b.jpg", "c.TXT"], "txt"), 2),
    ("count_by_extension", (["README", "x.txt"], "txt"), 1),
    ("count_by_extension", (["backup.tar.gz", "data.gz"], "gz"), 2),
    ("count_by_extension", ([], "txt"), 0),
    ("largest_file", (["a.txt", "b.jpg", "c.png"], [100, 5000, 300]), "b.jpg"),
    ("largest_file", (["only.txt"], [7]), "only.txt"),
    ("largest_file", ([], []), None),
    ("make_backup_name", ("report.txt", NOW), "report_20261215_1430.txt"),
    ("make_backup_name", ("a.tar.gz", NOW), "a.tar_20261215_1430.gz"),
    ("make_backup_name", ("README", NOW), "README_20261215_1430"),
    ("receive_exact", (["ab", "cde", "f"], 4), "abcd"),
    ("receive_exact", (["hello"], 5), "hello"),
    ("receive_exact", (["ab", "c"], 10), None),
    ("receive_exact", ([], 0), ""),
    ("split_stream", ("0003abc0002hi",), ["abc", "hi"]),
    ("split_stream", ("0000",), [""]),
    ("split_stream", ("0003abc0005hel",), ["abc"]),
    ("split_stream", ("",), []),
    ("compress", ("aaabcc",), "3a1b2c"),
    ("compress", ("abab",), "1a1b1a1b"),
    ("compress", ("aaaaaaaaaaaa",), "12a"),
    ("compress", ("",), ""),
    ("decompress", ("3a1b2c",), "aaabcc"),
    ("decompress", ("12x",), "xxxxxxxxxxxx"),
    ("decompress", ("",), ""),
    ("decompress", ("a3",), None),
    ("decompress", ("3a5",), None),
    ("group_by_extension", (["a.txt", "b.JPG", "c.TXT", "README"],),
     {"txt": ["a.txt", "c.TXT"], "jpg": ["b.JPG"], "": ["README"]}),
    ("group_by_extension", ([],), {}),
    ("split_args", ('COPY "my file.txt" b.txt',), ["COPY", "my file.txt", "b.txt"]),
    ("split_args", ("  DIR    C:  ",), ["DIR", "C:"]),
    ("split_args", ('a ""',), ["a", ""]),
    ("split_args", ("",), []),
    ("split_args", ('DIR "abc',), None),
    ("feed", ("", "0003abc00"), (["abc"], "00")),
    ("feed", ("00", "02hi"), (["hi"], "")),
    ("feed", ("", "0005he"), ([], "0005he")),
    ("feed", ("0005he", "llo0000"), (["hello", ""], "")),
    ("run_server", (["a.txt", "b.jpg"],
                    ["dir txt", "COPY a.txt c.txt", "DIR TXT", "delete a.txt",
                     "DELETE a.txt", "", "HELLO", "COPY c.txt", "EXIT", "DIR txt"]),
     ["a.txt", "OK", "a.txt c.txt", "OK", "NOT FOUND", "ERROR", "ERROR", "BYE"]),
    ("run_server", (["a.txt"], ["DIR png", "COPY x y", "EXECUTE calc"]),
     ["EMPTY", "NOT FOUND", "ERROR"]),
]


def file_cases(tmp):
    """תרגילים 9 ו-13 צריכים קבצים אמיתיים, אז יוצרים אותם זמנית."""
    log = os.path.join(tmp, "server.log")
    with open(log, "w") as f:
        f.write("INFO server started\nERROR file not found\n"
                "  ERROR permission denied\nINFO client connected\n"
                "this is not an ERROR line\n")
    jpg = os.path.join(tmp, "screen.jpg")
    with open(jpg, "wb") as f:
        f.write(b"\xff\xd8\xff\xe0data")
    txt = os.path.join(tmp, "lesson.md")
    with open(txt, "wb") as f:
        f.write(b"# hello")
    missing = os.path.join(tmp, "nothing.jpg")
    return [
        ("count_errors", (log,), 2),
        ("count_errors", (os.path.join(tmp, "no_such.log"),), -1),
        ("is_jpg", (jpg,), True),
        ("is_jpg", (txt,), False),
        ("is_jpg", (missing,), False),
    ]


def main():
    with tempfile.TemporaryDirectory() as tmp:
        cases = CASES + file_cases(tmp)
        passed = failed = todo = 0
        todo_names = set()
        for name, args, expected in cases:
            func = getattr(s, name, None)
            shown = f"{name}({', '.join(repr(a) for a in args)})"
            if func is None:
                continue
            try:
                result = func(*args)
            except NotImplementedError:
                todo += 1
                todo_names.add(name)
                continue
            except Exception as e:
                failed += 1
                print(f"❌ {shown}\n     קרס: {type(e).__name__}: {e}")
                continue
            if result == expected:
                passed += 1
                print(f"✅ {shown}")
            else:
                failed += 1
                print(f"❌ {shown}\n     קיבלתי {result!r}, ציפיתי ל-{expected!r}")
        print()
        if todo_names:
            print(f"⏳ עוד לא נכתבו: {', '.join(sorted(todo_names))}")
        print(f"עברו {passed} | נכשלו {failed} | עוד לא נכתבו {todo}")


if __name__ == "__main__":
    main()
