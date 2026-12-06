#!/usr/bin/env python3
import subprocess
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HOST = "127.0.0.1"
PORT = 8080

STATIONS = {
    "/metropolitana.mp3": "https://ice.fabricahost.com.br/metropolitana985sp",
    "/hunterlofi.mp3": "https://live.hunter.fm/lofi_normal",
    "/jovempan_florianopolis.mp3": "https://stream.zeno.fm/43860g0v0uhvv",
    "/kissfm.mp3": "https://26593.live.streamtheworld.com/RADIO_KISSFM_ADP.aac",
    "/kissfm.aac": "https://26593.live.streamtheworld.com/RADIO_KISSFM_ADP.aac",
    # Adicione outras se quiser:
    # "/radio2.mp3": "URL_DE_OUTRA_RADIO",
    # "/radio2.aac": "URL_DE_OUTRA_RADIO_AAC",
}


class RadioHandler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, format, *args):
        # Evita poluir o terminal a cada requisição
        pass

    def do_GET(self):
        path = self.path.split("?", 1)[0]
        stream_url = STATIONS.get(path)

        if not stream_url:
            self.send_response(404)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"Estacao nao encontrada.\n")
            return

        wants_aac = path.lower().endswith(".aac")
        content_type = "audio/aac" if wants_aac else "audio/mpeg"

        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Cache-Control", "no-cache, no-store, must-revalidate")
        self.send_header("Connection", "close")
        self.end_headers()

        if wants_aac:
            audio_args = [
                "-c:a", "aac",
                "-b:a", "128k",
                "-ar", "44100",
                "-ac", "2",
                "-f", "adts",
            ]
        else:
            audio_args = [
                "-c:a", "libmp3lame",
                "-b:a", "128k",
                "-ar", "44100",
                "-ac", "2",
                "-write_xing", "0",
                "-flush_packets", "1",
                "-f", "mp3",
            ]

        cmd = [
            "ffmpeg",
            "-loglevel", "error",
            "-fflags", "+genpts+discardcorrupt",
            "-reconnect", "1",
            "-reconnect_streamed", "1",
            "-reconnect_on_network_error", "1",
            "-reconnect_delay_max", "5",
            "-i", stream_url,
            "-vn",
            *audio_args,
            "pipe:1",
        ]

        proc = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            bufsize=4096,
        )

        try:
            while True:
                chunk = proc.stdout.read(4096)
                if not chunk:
                    break
                self.wfile.write(chunk)
                self.wfile.flush()
        except (BrokenPipeError, ConnectionResetError, OSError):
            pass
        finally:
            if proc.poll() is None:
                proc.terminate()
                try:
                    proc.wait(timeout=2)
                except subprocess.TimeoutExpired:
                    proc.kill()


class ReusableThreadingHTTPServer(ThreadingHTTPServer):
    allow_reuse_address = True
    daemon_threads = True


def main():
    server = ReusableThreadingHTTPServer((HOST, PORT), RadioHandler)
    print(f"Servidor rodando em http://{HOST}:{PORT}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    sys.exit(main())
