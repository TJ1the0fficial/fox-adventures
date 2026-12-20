import subprocess
import os

if 'VIRTUAL_ENV' in os.environ:
    print("Inside venv.")
    subprocess.run("python ./scripts/back/main.py", shell=True)
else:
    print("Not in venv. Also download webview module if haven't!")
