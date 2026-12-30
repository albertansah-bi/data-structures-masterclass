# Setup guide: Python and the editor

For Episode 2, "Your First Program". Steps checked against the official Python and Visual Studio Code documents on 30 December 2026.

You need three things. All of them are free.

1. **Python**, which runs your programs
2. **Visual Studio Code**, the editor where you write them
3. **The Python extension**, the add-on that connects the two

This course uses **Python 3**. Any version from 3.13 onwards is fine.

## Step 1: Install Python

### Windows

1. Go to <https://www.python.org/downloads/>.
2. Select the download button for Windows. You may get a file called the **Python install manager**. That is correct.
3. Open the file and select **Install**.
4. Open the Start menu, type `terminal` and press Enter.
5. Type this and press Enter:

   ```
   python --version
   ```

6. The first time, Windows may need a minute to download Python. If it asks a question, the suggested answer is fine.
7. You should see the word `Python` and a number, such as `Python 3.15.3`.

**If nothing happens, or the Store opens:**

- Try `py --version`.
- If Python is still missing, type `py install default` and press Enter. Then try step 5 again.
- Open the Start menu, search for **Manage app execution aliases**, and check that "Python (default)" is on.

### Mac

1. Go to <https://www.python.org/downloads/> and download Python for macOS.
2. Open the file and follow the steps. The standard choices are fine. You need your Mac password.
3. Open the app called **Terminal**.
4. Type this and press Return:

   ```
   python3 --version
   ```

5. You should see the word `Python` and a number.

### Linux

Python 3 is usually there already. Open a terminal and type `python3 --version`.

## Step 2: Install the editor

1. Go to <https://code.visualstudio.com/>.
2. Download Visual Studio Code for your computer, then install it.

If the editor was already open while you installed Python, close it and open it again.

## Step 3: Add the Python extension

1. Open Visual Studio Code.
2. Select the **Extensions** button on the left. It looks like small squares.
3. Search for `Python`.
4. Choose the one made by **Microsoft** and select **Install**.

## Step 4: Write and run your first program

1. Make a new folder for this course.
2. In the editor, choose **File**, then **Open Folder**, and choose your folder.
3. Make a new file and call it `first_program.py`.
4. Type this line:

   ```python
   print("Hello!")
   ```

5. Select the small triangle at the top right (**Run Python File**).
6. `Hello!` appears at the bottom of the window.

If the editor asks which Python to use, choose the newest version in the list.

## Common problems

| What you see | What to do |
|---|---|
| `SyntaxError: unterminated string literal` | A quotation mark is missing at the end of some text |
| `NameError: name 'Print' is not defined` | Use a small p: `print` |
| No triangle at the top right | Check that the file name ends in `.py` and the Python extension is installed |
| You changed the program but the result is the same | Save the file, then run it again |
