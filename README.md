# Tkinter practice: two desktop UI layouts

A working notebook of Tkinter layouts, kept in one file. It holds two complete, runnable programs: a login form and a data entry form. They are commented out so one file can carry both; uncomment one block and run it.

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/Tkinter-GUI-3776AB)

## What is in the file

**1. Login form.** Two labels, two entries (the password entry with `show='*'`), a button, and a `messagebox` that reports success or failure against a hardcoded user and password. The lesson is layout: `grid` inside a `Frame`, and the frame placed with `anchor='center'`.

**2. Data entry form.** The bigger layout, and the real lesson: six widget types arranged in one grid.

| Widget | Used for |
|---|---|
| `Entry` | first name, last name |
| `ttk.Combobox` | day, month, year (ranges generated with `list(range(...))`), country |
| `Radiobutton` | gender, all three bound to one `StringVar` so only one can be selected |
| `Text` | multi-line address |
| `Label` | field captions, with `sticky='w'` to align them left |
| `grid` options | `columnspan`, `padx`, `pady`, `sticky` for the row alignment |

The variable binding is the part worth copying: `StringVar` plus `variable=gender_` is what keeps a radio group mutually exclusive without any callback code.

## How to run one

The file runs as a Python script, but both blocks are commented, so running it as-is exits immediately. Pick one, remove the `#` from its block, and run:

```bash
git clone https://github.com/mostafa-3bdelaal/sample_project_with_tkinter.git
cd "sample_project_with_tkinter/sample_project_with_tkinter"
python sample_project_with_tkinter.py
```

Each block creates its own `Tk()` root and ends with `root.mainloop()`, so they are not meant to run together. One at a time.

The `.sln` and `.pyproj` files are Visual Studio leftovers; plain Python needs neither.

## Why it is kept this way

It is a practice file, and the value is in the layouts: the widget combinations, the `grid` geometry, and the variable binding that keeps a radio group in sync. Splitting it into two scripts would tidy the repo and lose the record of what was tried. If this grows past a couple of exercises, that split is the right move.

## Limitations

- **Nothing runs as committed.** That is deliberate, but a fresh clone shows no window until a block is uncommented.
- **Hardcoded credentials** in the login example, and no real authentication anywhere.
- No validation on the form fields: the widgets collect input and nothing checks it. No submit handler either, so the data entry form is layout only.
- Tkinter's default look, which is dated on all three platforms.

## Author

Mostafa Ahmed, AI engineer.
