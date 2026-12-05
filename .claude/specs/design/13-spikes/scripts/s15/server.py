"""S15 stand-in server: reads and writes its own PostgreSQL and writes a file into the bind mount.
GET /health -> 200 {"seed": <row read from the database>}; POST /write?v=X -> inserts X and writes it to /data/out;
GET /rows -> all values.
"""
import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

import psycopg

DSN = os.environ["DB_DSN"]

with psycopg.connect(DSN, autocommit=True) as c:
    c.execute("CREATE TABLE IF NOT EXISTS items (id serial PRIMARY KEY, v text NOT NULL)")
    if c.execute("SELECT count(*) FROM items").fetchone()[0] == 0:
        c.execute("INSERT INTO items (v) VALUES ('seed')")


class H(BaseHTTPRequestHandler):
    def reply(self, code, body):
        data = json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        with psycopg.connect(DSN) as c:
            if self.path == "/health":
                return self.reply(200, {"seed": c.execute("SELECT v FROM items ORDER BY id LIMIT 1").fetchone()[0]})
            if self.path == "/rows":
                return self.reply(200, {"rows": [r[0] for r in c.execute("SELECT v FROM items ORDER BY id")]})
        self.reply(404, {})

    def do_POST(self):
        u = urlparse(self.path)
        if u.path != "/write":
            return self.reply(404, {})
        v = parse_qs(u.query)["v"][0]
        with psycopg.connect(DSN, autocommit=True) as c:
            c.execute("INSERT INTO items (v) VALUES (%s)", (v,))
        with open(f"/data/out/{v}.txt", "w") as f:
            f.write(v)
        self.reply(200, {"written": v})


HTTPServer(("0.0.0.0", 8080), H).serve_forever()
