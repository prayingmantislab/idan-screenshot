"""כאן כותבים את הפתרונות. אחרי כל פונקציה לוחצים Run ומקבלים חיווי מיד."""

# תרגיל 1
def build_length_field(text):
    length = str(len(text)).zfill(4)
    return f"{length}{text}"
        

#     build_length_field("abc")       → "0003abc"
# build_length_field("")          → "0000"
# build_length_field("DIR C:\\x") → "0008DIR C:\x"


# תרגיל 2
def parse_command(line):
    text = line.strip().split()
    if (len(text) == 0):
        return None
    command = text[0].upper()
    variables = text[1:]
    return (command, variables)
    
#     parse_command("copy a.txt b.txt")   → ("COPY", a.txt", "b.txt"])
# parse_command("   EXIT  ")          → ("EXIT", [])
# parse_command("   ")                → None



# תרגיל 3
def safe_int(text):
    try:
        num = int(text)
        return num
    except:
        return None
#     safe_int("42")    → 42
# safe_int("-5")    → -5
# safe_int(" 7 ")   → 7
# safe_int("abc")   → None
# safe_int("")      → None



# תרגיל 4
# def reverse_words(text):
#     parts = text.split()
#     final_list = []
#     index = len(parts) - 1
#     while (text != ""):
        
        # split, while, join
#     reverse_words("one two three")   → "three two one"
# reverse_words("hello")           → "hello"
# reverse_words("")                → ""



# תרגיל 5
def parse_message(msg):
    raise NotImplementedError


# תרגיל 6
def check_params(name, args):
    raise NotImplementedError


# תרגיל 7
def count_by_extension(files, ext):
    raise NotImplementedError


# תרגיל 8
def largest_file(names, sizes):
    raise NotImplementedError


# תרגיל 9
def count_errors(path):
    raise NotImplementedError


# תרגיל 10
def make_backup_name(filename, now):
    raise NotImplementedError


# תרגיל 11
def receive_exact(chunks, size):
    raise NotImplementedError


# תרגיל 12
def split_stream(stream):
    raise NotImplementedError


# תרגיל 13
def is_jpg(path):
    raise NotImplementedError


# תרגיל 15
def compress(text):
    raise NotImplementedError


# תרגיל 16
def decompress(code):
    raise NotImplementedError


# תרגיל 17
def group_by_extension(files):
    raise NotImplementedError


# תרגיל 18
def split_args(line):
    raise NotImplementedError


# תרגיל 19
def feed(buffer, chunk):
    raise NotImplementedError


# תרגיל 20
def run_server(files, commands):
    raise NotImplementedError


if __name__ == "__main__":
    import check
    check.main()
