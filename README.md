# File Handling in Python

## 📖 Introduction

File handling is used to create, read, write, update, and delete files using Python.

Python provides the built-in `open()` function for working with files.

---

## Topics Covered

- Opening a File
- Reading a File
- Writing to a File
- Appending to a File
- `read()`
- `readline()`
- `readlines()`
- `with` Statement
- File Modes
- File Properties
- Closing a File
- Creating and Deleting Files

---

## Basic Syntax

```python
file = open("filename.txt", "mode")
```

Example:

```python
file = open("sample.txt", "r")
```

---

## File Modes

| Mode | Description |
|------|-------------|
| `r` | Read |
| `w` | Write |
| `a` | Append |
| `x` | Create |
| `rb` | Read binary |
| `wb` | Write binary |

---

## Important Methods

- `open()`
- `read()`
- `readline()`
- `readlines()`
- `write()`
- `writelines()`
- `close()`

---

## Best Practice

Use the `with` statement because it automatically closes the file.

```python
with open("sample.txt", "r") as file:
    data = file.read()
    print(data)
```

---

## Learning Outcomes

After completing this section, you will be able to:

- Work with text files.
- Read data from files.
- Write and append data.
- Use different file modes.
- Handle files safely using `with`.