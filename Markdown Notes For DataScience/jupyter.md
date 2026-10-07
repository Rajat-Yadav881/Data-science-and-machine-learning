# Jupyter Notebook/Lab Setup — Notes (with Details)

## Why Use a Virtual Environment?
- A **virtual environment (venv)** is an isolated Python setup — separate from your system-wide Python installation.
- Packages installed inside it (like `jupyterlab`) don't affect other projects or your global Python.
- Keeps each project's dependencies clean, version-controlled, and conflict-free.
- Especially useful when different projects need different versions of the same package.

---

## 1. Create a Project Folder
```bash
mkdir my_project
cd my_project
```
- Keeps all project-related files (notebooks, scripts, venv folder, data) in one dedicated place.
- Good practice: one folder = one project = one isolated environment.

---

## 2. Create a Virtual Environment
```bash
python3 -m venv venv
```
- `venv` is Python's **built-in** module for creating lightweight virtual environments (no extra install needed).
- `python3 -m venv venv` → the **second** `venv` is just the *name* of the folder that will be created (you could call it anything, e.g. `env`, `.venv`).
- This creates a folder containing a private copy of the Python interpreter + a `site-packages` directory for installed libraries.

---

## 3. Activate the Environment
- **Mac/Linux:**
  ```bash
  source venv/bin/activate
  ```
- **Windows:**
  ```bash
  venv\Scripts\activate
  ```
- Once activated, your terminal prompt usually changes to show `(venv)` at the start — confirming you're inside the isolated environment.
- Any `pip install` command now installs packages **only inside this venv**, not globally.
- To exit the environment anytime: `deactivate`.

---

## 4. Manage Dependencies
```bash
pip install --upgrade pip
pip install jupyterlab      # modern, flexible interface
# OR
pip install notebook         # classic Jupyter Notebook interface
```
- Upgrading `pip` first avoids installation errors from an outdated package manager.
- **JupyterLab** → newer, IDE-like interface (multiple tabs, file browser, extensions).
- **Notebook** → simpler, classic single-notebook interface.
- You can install both if you want to switch between them.

---

## 5. Launch Jupyter
```bash
jupyter lab
```
- Starts a local web server and opens JupyterLab in your browser (usually at `http://localhost:8888`).
- For classic Notebook interface, use `jupyter notebook` instead.
- Press `Ctrl + C` in the terminal to stop the server when done.

---

## Pro-Tip: VS Code Integration
- Open the project folder in **VS Code**.
- When running a `.ipynb` file or Python script, VS Code will prompt you to **select a kernel** — choose the one from your `venv` folder.
- This lets you run notebook cells directly inside VS Code using the same isolated environment, without needing the browser-based Jupyter interface.

---

## Quick Recall Table
| Step | Command | Purpose |
|---|---|---|
| Create folder | `mkdir`, `cd` | Organize project files |
| Create venv | `python3 -m venv venv` | Isolated Python environment |
| Activate (Mac/Linux) | `source venv/bin/activate` | Enter the environment |
| Activate (Windows) | `venv\Scripts\activate` | Enter the environment |
| Upgrade pip | `pip install --upgrade pip` | Avoid install errors |
| Install Jupyter | `pip install jupyterlab` | Get the notebook interface |
| Launch | `jupyter lab` | Start the server & open in browser |
| Exit env | `deactivate` | Leave the virtual environment |

## Why This Matters
- Avoids the common issue of "it works on my machine" due to mismatched package versions.
- Keeps your global Python installation clean.
- Makes projects portable — anyone can recreate the same environment using a `requirements.txt` (generated via `pip freeze > requirements.txt`).