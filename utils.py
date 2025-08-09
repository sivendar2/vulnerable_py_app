import os

def run_custom_command(cmd):
    # ❌ vulnerable to command injection
    os.system(cmd)
