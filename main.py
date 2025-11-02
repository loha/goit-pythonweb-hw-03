from http.server import HTTPServer, BaseHTTPRequestHandler
import urllib.parse
import mimetypes
import pathlib
import json
from datetime import datetime
from jinja2 import Environment, FileSystemLoader


class HttpHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        pr_url = urllib.parse.urlparse(self.path)
        if pr_url.path == '/':
            self.send_html_file('index.html')
        elif pr_url.path == '/message':
            self.send_html_file('message.html')
        elif pr_url.path == '/read':
            self.send_messages_page()
        else:
            # Check if it's a static file
            if pathlib.Path().joinpath(pr_url.path[1:]).exists():
                self.send_static()
            else:
                self.send_html_file('error.html', 404)

    def do_POST(self):
        if self.path == '/message':
            # Read the form data
            data = self.rfile.read(int(self.headers['Content-Length']))
            data_parse = urllib.parse.unquote_plus(data.decode())
            data_dict = {key: value for key, value in [el.split('=') for el in data_parse.split('&')]}
            
            # Save to JSON file
            self.save_message(data_dict)
            
            # Redirect to home page
            self.send_response(302)
            self.send_header('Location', '/')
            self.end_headers()
        else:
            self.send_html_file('error.html', 404)

    def send_html_file(self, filename, status=200):
        self.send_response(status)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        with open(filename, 'rb') as fd:
            self.wfile.write(fd.read())

    def send_static(self):
        self.send_response(200)
        mt = mimetypes.guess_type(self.path)
        if mt:
            self.send_header("Content-type", mt[0])
        else:
            self.send_header("Content-type", 'text/plain')
        self.end_headers()
        with open(f'.{self.path}', 'rb') as file:
            self.wfile.write(file.read())

    def save_message(self, data_dict):
        # Read existing data
        data_file = pathlib.Path('storage/data.json')
        if data_file.exists():
            with open(data_file, 'r', encoding='utf-8') as f:
                try:
                    messages = json.load(f)
                except json.JSONDecodeError:
                    messages = {}
        else:
            messages = {}
        
        # Add new message with timestamp
        timestamp = str(datetime.now())
        messages[timestamp] = {
            'username': data_dict.get('username', ''),
            'message': data_dict.get('message', '')
        }
        
        # Write back to file
        with open(data_file, 'w', encoding='utf-8') as f:
            json.dump(messages, f, ensure_ascii=False, indent=2)

    def send_messages_page(self):
        # Read messages from JSON file
        data_file = pathlib.Path('storage/data.json')
        if data_file.exists():
            with open(data_file, 'r', encoding='utf-8') as f:
                try:
                    messages = json.load(f)
                except json.JSONDecodeError:
                    messages = {}
        else:
            messages = {}
        
        # Render the template
        env = Environment(loader=FileSystemLoader('.'))
        template = env.get_template('read.html')
        output = template.render(messages=messages)
        
        # Send response
        self.send_response(200)
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(output.encode('utf-8'))


def run(server_class=HTTPServer, handler_class=HttpHandler):
    server_address = ('', 3000)
    http = server_class(server_address, handler_class)
    print(f'Starting server on port 3000...')
    try:
        http.serve_forever()
    except KeyboardInterrupt:
        print('\nShutting down server...')
        http.server_close()


if __name__ == '__main__':
    run()
