# 0.3 — Development Environment 
A development environment provides the tools required to write, execute, test, version, and share code.

## Setting Up a New Data Science Workspace
### Step 1 — Create the project folder
Example:
E:\Data-Science-Role-Preparation\Phase-1-python
Open this folder in VS Code.

### Step 2 — Open the VS Code terminal
Use: Terminal → New Terminal
Verify Python: python --version
Verify pip: python -m pip --version

### Step 3 — Create a virtual environment
From the project directory: python -m venv .venv
This creates:
project/
└── .venv/
The environment isolates the project's Python packages from other projects.

### Step 4 — Activate the environment
On Windows PowerShell: .\.venv\Scripts\Activate.ps1
Successful activation should show:
     (.venv) PS E:\...
If PowerShell blocks activation, don't randomly change security settings. Check the error first.

### Step 5 — Verify the environment
Run: python -c "import sys; print(sys.executable)"
Expected: E:\...\your-project\.venv\Scripts\python.exe
This confirms that you're using the project's Python environment.

### Step 6 — Upgrade pip
python -m pip install --upgrade pip

### Step 7 — Install required packages
Only install packages that the project actually needs.
Example: python -m pip install pandas numpy matplotlib
For a project requiring Jupyter: python -m pip install jupyter
Don't install every data-science library at the beginning.

### Step 8 — Configure VS Code interpreter
In VS Code:
     Ctrl + Shift + P
          ↓
     Python: Select Interpreter
          ↓
     Choose: .venv\Scripts\python.exe
This tells VS Code to use the project's environment.

### Step 9 — Configure Jupyter
Open/create: notebook.ipynb
Select the kernel corresponding to: .venv
Verify with:
     import sys
     print(sys.executable)
It should point to: ...\project\.venv\Scripts\python.exe

### Step 10 — Setting Up Git for a New Workspace
Initialize Git from the project directory: git init

### Step 11 — Create .gitignore
Create: .gitignore
At minimum:
     .venv/
A more useful Python .gitignore can eventually include:
     .venv/
     __pycache__/
     *.pyc
     .env
     .ipynb_checkpoints/

### Step 12 — Check Git
Run: git status
Make sure .venv is not being tracked.
You can explicitly verify ignored files with: git status --ignored

### Step 13 — Create GitHub repository
Create a repository on GitHub.
For a new local repository, if you're connecting it yourself:
create the GitHub repository
don't initialize it with another README if you already have local files
don't create a second .gitignore unnecessarily

### Step 14 — Connect local repository to GitHub
Run: git remote add origin <github-repository-url>
Verify: git remote -v

### Step 15 — First commit
Run: git add .
Check: git status
Then: git commit -m "Initial project setup"

### Step 16 — Push to GitHub
For the first push: git push -u origin main
After that, usually: git push

