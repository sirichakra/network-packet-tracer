import ipaddress

class Router:
    def __init__(self, routes):
        self.routes = []
        for r in routes:
            network = ipaddress.ip_network(r["dest"])
            self.routes.append({
                "dest": r["dest"],
                "gateway": r["gateway"],
                "iface": r["iface"],
                "network": network,
                "prefixlen": network.prefixlen
            })

    def longest_prefix_match(self, ip_str):
        ip = ipaddress.ip_address(ip_str)
        best = None

        for route in self.routes:
            if ip in route["network"]:
                if best is None or route["prefixlen"] > best["prefixlen"]:
                    best = route

        return best
