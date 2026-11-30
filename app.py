
import psutil
import socket
import time
import ipaddress
import re

from flask import Flask, render_template, request, jsonify
from scanner import NetworkScanner

app = Flask(__name__)

# Inisialisasi Nmap Scanner
scanner = NetworkScanner()


# Mendapatkan IP Address server
def get_server_ip():
    try:
        connection = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        connection.connect(("1.1.1.1", 80))
        ip_address = connection.getsockname()[0]
        connection.close()
        return ip_address
    except OSError:
        return "Unknown"


# Mengambil informasi kesehatan sistem dan jaringan
def get_network_status():
    hostname = socket.gethostname()
    ip_address = get_server_ip()

    cpu_usage = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage("/")
    network = psutil.net_io_counters()

    return {
        "hostname": hostname,
        "ip_address": ip_address,
        "cpu_usage": cpu_usage,
        "memory_usage": memory.percent,
        "memory_total": round(memory.total / (1024 ** 3), 2),
        "disk_usage": disk.percent,
        "bytes_sent": network.bytes_sent,
        "bytes_received": network.bytes_recv,
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
    }


# Dashboard utama
@app.route("/")
def dashboard():
    status = get_network_status()
    return render_template("index.html", status=status)

# API untuk mengambil data network traffic
@app.route("/api/network-traffic")
def network_traffic():
    network = psutil.net_io_counters()

    return jsonify({
        "bytes_sent": network.bytes_sent,
        "bytes_received": network.bytes_recv,
        "timestamp": time.time()
    })

# Halaman Port Scanner
@app.route("/scanner", methods=["GET", "POST"])
def port_scanner():
    results = []
    error = None
    target = ""
    ports = "1-1000"

    if request.method == "POST":
        target = request.form.get("target", "").strip()
        ports = request.form.get("ports", "1-1000").strip()

        try:
            # Validasi alamat IP
            ip = ipaddress.ip_address(target)

            # Batasi pemindaian ke localhost atau jaringan privat
            if not (ip.is_private or ip.is_loopback):
                raise ValueError(
                    "Target harus berupa IP localhost atau jaringan privat."
                )

            # Validasi rentang port
            if not re.fullmatch(r"\d+-\d+", ports):
                raise ValueError(
                    "Format port harus seperti 1-1000."
                )

            start, end = map(int, ports.split("-"))

            if not (1 <= start <= end <= 65535):
                raise ValueError("Rentang port tidak valid.")

            # Jalankan Nmap
            scan_results = scanner.scan_host(target, ports)

            if isinstance(scan_results, dict) and "error" in scan_results:
                error = scan_results["error"]
            else:
                results = scan_results

        except ValueError as e:
            error = str(e)

    return render_template(
        "scanner.html",
        results=results,
        error=error,
        target=target,
        ports=ports
    )


# Menjalankan Flask
if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )
