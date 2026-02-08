"""Small helper to run commands safely across shells.

Usage:
    python tools/shell_helper.py -- <command> [args...]

Example:
    python tools/shell_helper.py -- "D:/Ecu Hacking/HondaECU_2.0/.venv/Scripts/python.exe" -m compileall -q src
"""
import sys
import subprocess
import shlex
import os

def run_command(cmd_args, cwd=None, timeout=None):
    # If passed a single string, split it safely; prefer list input
    if isinstance(cmd_args, str):
        cmd_list = shlex.split(cmd_args)
    else:
        cmd_list = list(cmd_args)

    try:
        completed = subprocess.run(cmd_list, cwd=cwd, capture_output=True, text=True, timeout=timeout)
        return completed.returncode, completed.stdout, completed.stderr
    except Exception as e:
        return 255, '', str(e)

if __name__ == '__main__':
    if '--' in sys.argv:
        idx = sys.argv.index('--')
        cmd = sys.argv[idx+1:]
    else:
        # all args treated as the command
        cmd = sys.argv[1:]

    if not cmd:
        print('No command provided', file=sys.stderr)
        sys.exit(2)

    rc, out, err = run_command(cmd)
    if out:
        print(out, end='')
    if err:
        print(err, file=sys.stderr, end='')
    sys.exit(rc)
