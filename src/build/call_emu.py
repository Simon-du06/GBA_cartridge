import subprocess

def call_emu():
    try:
        subprocess.run(["make", "emu"], check=True)
    except:
        print(f"Emulator launch command failed with error: {e}")
