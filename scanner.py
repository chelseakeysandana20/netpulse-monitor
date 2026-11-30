
import nmap


class NetworkScanner:
    def __init__(self):
        self.scanner = nmap.PortScanner()

    def scan_host(self, target, ports="1-1000"):
        try:
            self.scanner.scan(
                hosts=target,
                ports=ports,
                arguments="-sV"
            )

            results = []

            for host in self.scanner.all_hosts():
                for protocol in self.scanner[host].all_protocols():
                    for port in self.scanner[host][protocol]:
                        port_info = self.scanner[host][protocol][port]

                        results.append({
                            "host": host,
                            "protocol": protocol,
                            "port": port,
                            "state": port_info["state"],
                            "service": port_info.get("name", "unknown")
                        })

            return results

        except Exception as error:
            return {"error": str(error)}
