import subprocess

# 打开记事本
def open_notepad(path):
    try:
        subprocess.Popen(['notepad', path])
    except Exception as e:
        print(e)