#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import atexit
import os
import subprocess
import sys
from pathlib import Path


def _start_tailwind(argv):
    """Auto-run Tailwind watch on runserver and minified build before collectstatic."""
    if len(argv) < 2:
        return

    cmd = argv[1]
    base_dir = Path(__file__).resolve().parent
    tailwind_bin = base_dir / 'tailwindcss'
    input_css = base_dir / 'tailwind_src' / 'input.css'
    output_css = base_dir / 'static' / 'css' / 'output.css'

    if not tailwind_bin.exists() or not input_css.exists():
        return

    if cmd == 'runserver' and os.environ.get('RUN_MAIN') != 'true':
        proc = subprocess.Popen(
            [str(tailwind_bin), '-i', str(input_css), '-o', str(output_css), '--watch'],
            cwd=str(base_dir),
        )
        atexit.register(lambda: proc.terminate() if proc.poll() is None else None)
    elif cmd == 'collectstatic':
        subprocess.run(
            [str(tailwind_bin), '-i', str(input_css), '-o', str(output_css), '--minify'],
            cwd=str(base_dir),
            check=True,
        )


def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
    _start_tailwind(sys.argv)
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
