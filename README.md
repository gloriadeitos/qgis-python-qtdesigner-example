# PyQt5 Qt Designer Example

This is a complete example of how to create a PyQt5 desktop application using Qt Designer for UI design and PyInstaller for creating executable files.

## Project Structure

```
qgis-python-qtdesigner-example/
├── src/                    # Python source files
│   ├── main.py            # Main application entry point
│   ├── main_window.py     # Main window class
│   ├── error_dialog.py    # Error dialog class
│   └── utils.py           # Utility functions
├── ui/                     # Qt Designer UI files
│   ├── main_window.ui     # Main window UI design
│   └── error_dialog.ui    # Error dialog UI design
├── resources/              # Application resources
│   └── main.ico           # Application icon
├── requirements.txt        # Python dependencies
├── build.spec             # PyInstaller build configuration
└── README.md              # This file
```

## First Time Setup

### Prerequisites

1. **Python 3.11 or higher** - Download from [python.org](https://www.python.org/downloads/)
2. **Git** (optional) - For cloning the repository

### What is a Virtual Environment?

A **virtual environment** is an isolated Python environment that allows you to install packages for a specific project without affecting your system's Python installation or other projects. Think of it as a "sandbox" for your project.

**Why use virtual environments?**
- Keeps your project dependencies separate from other projects
- Prevents version conflicts between different projects
- Makes your project portable and reproducible
- Protects your system Python installation

### Installation Steps

1. **Clone or Download the Project:**
   ```bash
   git clone <repository-url>
   cd qgis-python-qtdesigner-example
   ```

2. **Open the Project in VS Code:**
   ```bash
   code .
   ```
   
   **Alternative:** Open VS Code → File → Open Folder → Select the project folder

3. **Open Terminal in VS Code:**
   - Press `Ctrl+` ` (backtick key) to open integrated terminal
   - **OR** go to Terminal → New Terminal
   - **Make sure you're in the project directory** - the terminal should show your project path

4. **Create a Virtual Environment:**
   
   **What we're doing:** Creating an isolated Python environment in a folder called `venv`
   
   **In the VS Code terminal, type:**
   ```bash
   # This creates a new folder called 'venv' with a fresh Python installation
   python -m venv venv
   ```
   
   **What happens:** Python creates a `venv` folder containing:
   - A copy of the Python interpreter
   - A `Scripts` folder (Windows) or `bin` folder (macOS/Linux) with activation scripts
   - A `Lib` folder for packages
   - A `pyvenv.cfg` configuration file
   
   **Important:** This `venv` folder will be quite large (100+ MB) because it contains a complete Python environment!

5. **Activate the Virtual Environment:**
   
   **What we're doing:** Telling your terminal to use the Python from the `venv` folder instead of the system Python
   
   **In the same VS Code terminal, type:**
   ```bash
   # On Windows:
   venv\Scripts\activate
   
   # On macOS/Linux:
   source venv/bin/activate
   ```
   
   **How to know it's working:** Your terminal prompt will change to show `(venv)` at the beginning:
   ```
   (venv) C:\xampp\htdocs\qgis-python-qtdesigner-example>
   ```

6. **Install Dependencies:**
   
   **What we're doing:** Installing PyQt5 and other required packages into our virtual environment
   
   **In the same terminal (with venv active), type:**
   ```bash
   pip install -r requirements.txt
   ```
   
   **What happens:** pip installs packages only in the `venv` folder, not globally

7. **Configure VS Code Python Interpreter:**
   
   **Now that we have a virtual environment, tell VS Code to use it:**
   
   - Press `Ctrl+Shift+P` to open command palette
   - Type "Python: Select Interpreter"
   - Choose the interpreter from your virtual environment:
     - **Windows:** `.\venv\Scripts\python.exe`
     - **macOS/Linux:** `./venv/bin/python`

8. **Verify Everything is Working:**
   ```bash
   # In the terminal (should still show (venv) at the beginning)
   python -c "from PyQt5.QtWidgets import QApplication; print('PyQt5 is installed correctly!')"
   ```

### Summary: What Order to Do Things

1. **Download/clone project** → Open in VS Code
2. **Open terminal in VS Code** → Create virtual environment
3. **Activate virtual environment** → Install packages
4. **Tell VS Code which Python to use** → Start coding!

### Important Notes About Virtual Environments

- **Always activate before working:** Every time you open a new terminal, you need to activate the virtual environment
- **One per project:** Each project should have its own virtual environment
- **Don't commit the venv folder:** The `venv` folder should be in your `.gitignore` (it already is in this project)
- **Recreating is easy:** If something goes wrong, delete the `venv` folder and create a new one

### About the venv Folder

**What's inside the venv folder:**
```
venv/
├── Scripts/          # Windows (or bin/ on macOS/Linux)
│   ├── python.exe    # Python interpreter for this project
│   ├── pip.exe       # Package installer for this project
│   └── activate.bat  # Script to activate the environment
├── Lib/              # All installed packages go here
│   └── site-packages/
└── pyvenv.cfg        # Configuration file
```

**Should I commit venv to Git?**
**NO!** The `venv` folder should **never** be committed to Git because:
- It's very large (100+ MB)
- Contains binary files specific to your operating system
- Can be easily recreated using `requirements.txt`
- Different developers might use different Python versions

**GitIgnore Configuration:**
This project already includes a `.gitignore` file that excludes the `venv` folder. If you're starting a new project, make sure your `.gitignore` contains:
```
venv/
.venv/
env/
.env/
```

### Virtual Environment Commands Cheat Sheet

```bash
# Create virtual environment (do this once per project)
python -m venv venv

# Activate (do this every time you open a new terminal)
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Deactivate (when you're done working)
deactivate

# Check if active (should show path to venv)
python -c "import sys; print(sys.prefix)"

# Install packages (only when venv is active)
pip install package_name

# Save current packages to requirements.txt
pip freeze > requirements.txt

# Install from requirements.txt
pip install -r requirements.txt

# Remove virtual environment (just delete the folder)
# Windows:
rmdir /s venv
# macOS/Linux:
rm -rf venv
```

## Setting Up VS Code

### Two Ways to Set Up Python Interpreter

**Option 1: Manual Selection (After creating venv)**
1. Press `Ctrl+Shift+P` → "Python: Select Interpreter"
2. Choose `.\venv\Scripts\python.exe` (Windows) or `./venv/bin/python` (macOS/Linux)

**Option 2: VS Code Auto-Detection**
- VS Code often automatically detects virtual environments
- Look at bottom-left corner - it should show the venv path
- If not, use Option 1

### Installing PyQt5 Tools for Development

For Qt Designer integration, install additional tools:

```bash
# Make sure your virtual environment is activated first!
pip install pyqt5-tools
```

## Running the Application

### Development Mode

**Method 1: Using VS Code with F5 (Recommended)**

1. **Make sure the correct Python interpreter is selected:**
   - Look at bottom-left corner of VS Code
   - Should show path to venv (like `.\venv\Scripts\python.exe`)
   - If not, press `Ctrl+Shift+P` → "Python: Select Interpreter" → Choose venv interpreter

2. **Press F5 to run:**
   - This will start the application with the debugger attached
   - **What F5 does:** Uses the launch configuration in `.vscode/launch.json`
   - **Why F5 is great:** Allows you to set breakpoints, inspect variables, and debug your code
   - **Alternative:** Go to Run → Start Debugging

3. **What you should see:**
   - The PyQt5 application window opens
   - A "Close" button that you can click to exit
   - VS Code shows debugging controls at the top

**What happens when you press F5:**
1. VS Code reads the `.vscode/launch.json` configuration
2. Uses the selected Python interpreter (from your venv)
3. Runs `src/main.py` with debugging enabled
4. Shows any print statements in the VS Code terminal
5. Allows you to set breakpoints and step through code

**Method 2: Using Terminal**

```bash
# Make sure you're in the project directory and venv is active
# You should see (venv) at the beginning of your prompt

# If not active, activate it:
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Run the application
python src/main.py
```

### Verifying Installation

To check if PyQt5 is properly installed:

```bash
# Make sure virtual environment is activated first (look for (venv) in prompt)
python -c "from PyQt5.QtWidgets import QApplication; print('PyQt5 is installed correctly')"
```

## Building the Executable

### Prerequisites for Building

- All dependencies from `requirements.txt` must be installed
- PyInstaller is included in the requirements

### Build Steps

1. **Navigate to the Project Directory:**
   ```bash
   cd qgis-python-qtdesigner-example
   ```

2. **Activate Virtual Environment:**
   ```bash
   # Windows:
   venv\Scripts\activate
   
   # macOS/Linux:
   source venv/bin/activate
   ```

3. **Run PyInstaller with the Spec File:**
   ```bash
   pyinstaller build.spec
   ```

4. **Locate the Output:**
   After the build process completes, you'll find the executable in the `dist` directory:
   - **Windows:** `dist/PyQt5App.exe`
   - **macOS:** `dist/PyQt5App.app`
   - **Linux:** `dist/PyQt5App`

### Build Configuration

The `build.spec` file contains the PyInstaller configuration:

- **Entry Point:** `src/main.py`
- **Included Data Files:** UI files and resources
- **Output Name:** `PyQt5App`
- **Console:** Disabled (windowed application)
- **Icon:** `resources/main.ico`

## Development Workflow

### Modifying the UI

1. **Install Qt Designer (if not already installed):**
   ```bash
   pip install pyqt5-tools
   ```

2. **Open UI Files:**
   ```bash
   # Open main window UI
   designer ui/main_window.ui
   
   # Open error dialog UI
   designer ui/error_dialog.ui
   ```

3. **After Making Changes:**
   - Save the `.ui` file
   - Run the application to see changes
   - No need to regenerate Python code (using `uic.loadUi()`)

### Adding New Windows/Dialogs

1. Create a new `.ui` file in the `ui/` directory using Qt Designer
2. Create a corresponding Python class in the `src/` directory
3. Use `uic.loadUi()` to load the UI file in the class constructor
4. Add the new UI file to the `datas` list in `build.spec`

### Project Customization

To customize this project for your own application:

1. **Update Application Details:**
   - Change window titles in `.ui` files
   - Update `QSettings` organization/application names in `main_window.py`
   - Modify the executable name in `build.spec`

2. **Add Your Functionality:**
   - Implement your business logic in the window classes
   - Add signal/slot connections for UI interactions
   - Create additional dialogs as needed

3. **Update Resources:**
   - Replace `resources/main.ico` with your application icon
   - Add other resources as needed

## Troubleshooting

### Common Issues

1. **"No module named 'PyQt5.QtWidgets'" Error:**
   
   **Problem:** PyQt5 is not installed or VS Code is using the wrong Python interpreter.
   
   **Solutions (in order):**
   
   **a) Check if virtual environment is activated in terminal:**
   ```bash
   # Look for (venv) at the beginning of your terminal prompt
   # If not there, activate it:
   
   # Windows:
   venv\Scripts\activate
   
   # macOS/Linux:
   source venv/bin/activate
   ```
   
   **b) Check Python interpreter in VS Code:**
   - Look at bottom-left corner of VS Code
   - Should show path to venv (like `.\venv\Scripts\python.exe`)
   - If not: Press `Ctrl+Shift+P` → "Python: Select Interpreter" → Choose venv interpreter
   
   **c) Install/reinstall PyQt5:**
   ```bash
   # Make sure (venv) is showing in terminal first!
   pip install -r requirements.txt
   ```
   
   **d) Verify installation:**
   ```bash
   python -c "from PyQt5.QtWidgets import QApplication; print('Success')"
   ```

2. **F5 Not Working / Wrong Python Version:**
   
   **Problem:** VS Code is using the wrong Python interpreter when you press F5.
   
   **Solutions:**
   - **Check interpreter selection:** Bottom-left corner should show venv path
   - **Manually select interpreter:** `Ctrl+Shift+P` → "Python: Select Interpreter"
   - **Choose the right one:** `.\venv\Scripts\python.exe` (Windows) or `./venv/bin/python` (macOS/Linux)
   - **Restart VS Code:** Sometimes needed after changing interpreters

3. **Virtual Environment Issues:**
   - **Can't find python command:** Make sure Python is installed and added to PATH
   - **venv module not found:** Use `python3 -m venv venv` on some systems
   - **Permission errors:** Run VS Code as administrator (Windows)
   - **Virtual environment corrupted:** Delete `venv` folder and start over from step 4
   - **venv folder very large:** This is normal! It contains a complete Python environment

4. **Git/Version Control Issues:**
   - **venv folder showing in Git:** Make sure `.gitignore` includes `venv/`
   - **Large repository:** Never commit the `venv` folder
   - **Sharing project:** Other developers should create their own `venv` using `requirements.txt`

5. **Import Errors:**
   - Ensure all dependencies are installed: `pip install -r requirements.txt`
   - Check that you're in the correct directory when running
   - Verify virtual environment is activated (look for `(venv)` in prompt)

6. **UI File Not Found:**
   - Verify the `.ui` files exist in the `ui/` directory
   - Check file paths in the Python code
   - Ensure you're running from the project root directory

7. **Build Errors:**
   - Ensure PyInstaller is installed
   - Try deleting `build/` and `dist/` directories before rebuilding
   - Check that all required files are listed in `build.spec`

### Environment Verification Commands

```bash
# Check Python version
python --version

# Check if virtual environment is active (should show path to venv)
python -c "import sys; print(sys.prefix)"

# List installed packages (should show PyQt5 and others)
pip list

# Check PyQt5 specifically
pip show PyQt5

# Check current working directory (should be your project folder)
pwd  # Linux/macOS
cd   # Windows

# Check venv folder exists
ls venv/     # Linux/macOS
dir venv\    # Windows
```

### Getting Help

- **PyQt5 Documentation:** [https://doc.qt.io/qtforpython/](https://doc.qt.io/qtforpython/)
- **PyInstaller Documentation:** [https://pyinstaller.readthedocs.io/](https://pyinstaller.readthedocs.io/)
- **Qt Designer Tutorial:** [https://realpython.com/qt-designer-python/](https://realpython.com/qt-designer-python/)
- **Python Virtual Environments Guide:** [https://docs.python.org/3/tutorial/venv.html](https://docs.python.org/3/tutorial/venv.html)

## License

This project is provided as an example and template. Feel free to use it as a starting point for your own PyQt5 applications.
