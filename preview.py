"""Preview the portfolio locally with Python 3. Run from any directory."""
import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import subprocess
import sys
import webbrowser

root = Path(__file__).resolve().parent
site = root / 'dist'

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--build', action='store_true', help='Regenerate HTML from src first')
    parser.add_argument('--no-browser', action='store_true', help='Skip opening a browser')
    parser.add_argument('--port', type=int, default=8000, help='Local port, default 8000')
    args = parser.parse_args()
    if args.build:
        subprocess.run([sys.executable, '-B', '-X', 'utf8', str(root / 'src' / 'build.py')], check=True)
    handler = partial(SimpleHTTPRequestHandler, directory=str(site))
    with ThreadingHTTPServer(('127.0.0.1', args.port), handler) as server:
        url = 'http://127.0.0.1:{}/'.format(server.server_port)
        print('Portfolio at', url, '  Press Ctrl+C to stop.', flush=True)
        if not args.no_browser:
            webbrowser.open(url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass

if __name__ == '__main__':
    main()
