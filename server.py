import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONTACTS_PATH = os.path.join(BASE_DIR, 'templates', 'contacts.html')

HOST = 'localhost'
PORT = 8000


class MyServer(BaseHTTPRequestHandler):

    def do_GET(self):
        # На ЛЮБОЙ GET-запрос возвращаем страницу «Контакты»
        try:
            with open(CONTACTS_PATH, 'r', encoding='utf-8') as f:
                content = f.read()
        except FileNotFoundError:
            self.send_error(404, 'contacts.html not found')
            return

        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(content.encode('utf-8'))

    def do_POST(self):
        # Читаем тело запроса
        length = int(self.headers.get('Content-Length', 0))
        raw = self.rfile.read(length).decode('utf-8', errors='replace')
        parsed = parse_qs(raw)

        # Печатаем в консоль
        print('=== POST-запрос ===')
        print('Путь:', self.path)
        print('Сырые данные:', raw)
        print('Разобранные данные:', parsed)
        print('===================')

        # Отвечаем простой страницей
        body = '<h1>POST получен</h1><p>Данные выведены в консоль сервера.</p>'
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(body.encode('utf-8'))


if __name__ == '__main__':
    server = HTTPServer((HOST, PORT), MyServer)
    print(f'Сервер запущен: http://{HOST}:{PORT}')
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print('\nОстановка сервера...')
    finally:
        server.server_close()