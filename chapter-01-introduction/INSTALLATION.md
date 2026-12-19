# Installation commands from Chapter 1

Run these in a terminal, not in a Python script.

Windows (Command Prompt):

```bat
python --version
python -m venv .venv
.venv\Scripts\activate
python -m pip install pandas==2.2.3 numpy==1.26.4 notebook
jupyter notebook
```

macOS/Linux:

```bash
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pandas==2.2.3 numpy==1.26.4 notebook
jupyter notebook
```

If Jupyter does not launch, try `python -m notebook`. Verify the library versions using examples.ipynb. For the full book, install from the root requirements.txt.
