import subprocess

def call_make():
    try:
        subprocess.run(["make"], check=True)
    except subprocess.CalledProcessError as e:
        print(f"Make command failed with error: {e}")
