
from scanner import NetworkScanner

scanner = NetworkScanner()

print("Memulai pemindaian localhost...")

results = scanner.scan_host("127.0.0.1", ports="1-1000")

print("\nHasil Pemindaian:")

if isinstance(results, dict) and "error" in results:
    print("Error:", results["error"])
elif results:
    for item in results:
        print(item)
else:
    print("Tidak ditemukan port terbuka pada rentang yang dipindai.")
