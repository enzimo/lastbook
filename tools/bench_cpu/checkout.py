"""Which commit a measured checkout is at."""
import os
import subprocess
from pathlib import Path


def commit(folder):
    """The checkout's short commit, or None when the folder is not the top of a git checkout. Local changes, such as the
    test patch, do not change it."""
    folder = str(Path(folder).resolve())
    try:
        top = subprocess.run(['git', '-C', folder, 'rev-parse', '--show-toplevel'],
                             capture_output=True, text=True, encoding='utf-8')
    except OSError:
        return None
    if top.returncode or os.path.normcase(os.path.realpath(top.stdout.strip())) != os.path.normcase(os.path.realpath(folder)):
        return None
    try:
        head = subprocess.run(['git', '-C', folder, 'rev-parse', '--short=10', 'HEAD'],
                              capture_output=True, text=True, encoding='utf-8')
    except OSError:
        return None
    return head.stdout.strip() or None
