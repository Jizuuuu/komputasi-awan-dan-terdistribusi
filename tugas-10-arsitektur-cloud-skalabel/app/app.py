
import os
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

INSTANCE_ID = os.environ.get("INSTANCE_ID", "unknown")


class Handler(BaseHTTPRequestHandler):

    def do_GET(self):
        time.sleep(0.05)

        response = f"Ditangani oleh instance: {INSTANCE_ID}\n"

        self.send_response(200)
        self.send_header(
            "Content-Type",
            "text/plain; charset=utf-8"
        )
        self.end_headers()
        self.wfile.write(response.encode("utf-8"))

    def log_message(self, format, *args):
        print(
            f"[{INSTANCE_ID}] "
            f"{self.address_string()} - {format % args}"
        )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))

    server = ThreadingHTTPServer(
        ("0.0.0.0", port),
        Handler
    )

    print(f"Instance {INSTANCE_ID} berjalan di port {port}")
    server.serve_forever()

//fadhilrizqiadiyatma
