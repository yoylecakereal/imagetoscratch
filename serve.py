from livereload import Server, shell
import os
import webbrowser
from urllib.parse import unquote

PORT = 5500

def spa_app():
    """
    A tiny WSGI app that rewrites all routes to index.html
    so /users/Tempo918 works correctly.
    """
    directory = os.path.dirname(os.path.abspath(__file__))
    index_path = os.path.join(directory, "index.html")

    def app(environ, start_response):
        path = unquote(environ.get("PATH_INFO", ""))

        # If the file exists, serve it normally
        full_path = os.path.join(directory, path.lstrip("/"))
        if os.path.isfile(full_path):
            with open(full_path, "rb") as f:
                data = f.read()
            start_response("200 OK", [("Content-Type", "text/html")])
            return [data]

        # Otherwise, serve index.html (SPA fallback)
        with open(index_path, "rb") as f:
            data = f.read()
        start_response("200 OK", [("Content-Type", "text/html")])
        return [data]

    return app


def main():
    directory = os.path.dirname(os.path.abspath(__file__))

    # Start livereload server with SPA fallback
    server = Server(spa_app())
    server.watch(directory)

    url = f"http://localhost:{PORT}/users/Tempo918"

    # Open Microsoft Edge
    try:
        webbrowser.get("windows-edge").open(url)
    except:
        # Fallback: try to open Edge manually
        edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
        if os.path.exists(edge_path):
            webbrowser.register("edge", None, webbrowser.BackgroundBrowser(edge_path))
            webbrowser.get("edge").open(url)
        else:
            print("Could not auto-open Edge. Open manually:", url)

    print(f"Serving on {url}")
    server.serve(port=PORT, host="0.0.0.0", root=directory)


if __name__ == "__main__":
    main()
