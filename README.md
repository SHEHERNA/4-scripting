
# Task 4 - Scripting

## Project Description

This project contains two programs written in Bash and Python.

Both programs accept a name as a command-line argument and display a greeting along with the current date, time, and timezone.

The timezone used in both programs is Asia/Kolkata (IST).

## 1. Bash Script

**Filename:** hello.sh

### About Bash

Bash is an interpreted scripting language. It is not compiled into a standalone executable. The Bash interpreter reads and executes the commands in the script.

### How to Run

1. Open the terminal.
2. Navigate to the project directory.
3. Give execution permission:

```bash
chmod +x hello.sh
```

4. Execute the script:

```bash
./hello.sh Sheherna
```

### Example Output

```text
Hello Sheherna, right now the time is 2026-12-17 09:29:32 IST
```

## 2. Python Script

**Filename:** hello.py

### About Python

Python is generally described as an interpreted programming language. The Python interpreter executes the source code. Manual compilation is not required to run this script.

### How to Run

1. Open the terminal.
2. Navigate to the project directory.
3. Execute the script:

```bash
python3 hello.py Sheherna
```

### Example Output

```text
Hello Sheherna, right now the time is 2026-12-17 09:37:37 IST
```

## 3. Timezone Information

Both programs use the Asia/Kolkata timezone (IST).

- Bash uses the TZ environment variable.
- Python uses the ZoneInfo module with astimezone().

The actual date, time, and timezone displayed depend on the execution time and timezone configuration.

## Author

Sheherna Shajahan
