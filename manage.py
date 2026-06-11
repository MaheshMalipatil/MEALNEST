#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys
import subprocess
import shutil
import webbrowser


def _find_chrome_executable():
    candidates = [
        shutil.which('chrome'),
        shutil.which('chrome.exe'),
        shutil.which('google-chrome'),
        shutil.which('google-chrome-stable'),
        os.path.join(os.environ.get('PROGRAMFILES', ''), 'Google', 'Chrome', 'Application', 'chrome.exe'),
        os.path.join(os.environ.get('PROGRAMFILES(X86)', ''), 'Google', 'Chrome', 'Application', 'chrome.exe'),
    ]
    return next((path for path in candidates if path and os.path.exists(path)), None)


def _open_in_chrome(url):
    chrome_path = _find_chrome_executable()
    if chrome_path:
        try:
            subprocess.Popen([chrome_path, url], shell=False)
            return
        except OSError:
            pass
    try:
        webbrowser.get('chrome').open(url)
    except Exception:
        webbrowser.open(url)


def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'MealNest.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc

    if len(sys.argv) > 1 and sys.argv[1] == 'runserver' and '--nobrowser' not in sys.argv:
        host_port = '127.0.0.1:8000'
        if len(sys.argv) > 2 and ':' in sys.argv[2]:
            host_port = sys.argv[2]
        elif len(sys.argv) > 2 and sys.argv[2].isdigit():
            host_port = f'127.0.0.1:{sys.argv[2]}'
        url = f'http://{host_port}/'
        _open_in_chrome(url)

    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
