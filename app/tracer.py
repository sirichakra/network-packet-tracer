from app.dns_resolver import DNSResolver
from app.router import Router
from app.firewall import Firewall
import ipaddress

class PacketTracer:
    def __init__(self, dns_cfg, routes_cfg, fw_cfg):
        self.dns = DNSResolver(dns_cfg)
        self.router = Router(routes_cfg)
        self.firewall = Firewall(fw_cfg)

    def trace(self, packet):
        trace = []
        ttl = packet["ttl"]

        source_ip = packet["source"]["ip"]
        dest_ip = packet["destination"].get("ip")
        hostname = packet["destination"].get("hostname")

        # DNS lookup if needed
        if hostname and not dest_ip:
            trace.append(self._entry("DNS Resolver", f"Resolving {hostname}"))
            resolved = self.dns.resolve(hostname)

            if not resolved:
                trace.append(self._entry("DNS Resolver", f"NXDOMAIN: {hostname}"))
                return trace

            dest_ip = resolved["ip"]
            for note in resolved["notes"]:
                trace.append(self._entry("DNS Resolver", note))

            trace.append(self._entry("DNS Resolver", f"Resolved {hostname} -> {dest_ip}"))

        # Now routing simulation
        for _ in range(30):  # max hops
            ttl -= 1
            trace.append(self._entry("Router", f"TTL decreased to {ttl}"))

            if ttl < 0:
                trace.append(self._entry("Router", "Time to Live exceeded"))
                return trace

            route = self.router.longest_prefix_match(dest_ip)

            if not route:
                trace.append(self._entry("Router", "No route to host"))
                return trace

            trace.append(self._entry("Router", f"Route found: {route['dest']} via {route['gateway']} on {route['iface']}"))

            # Firewall check
            fw = self.firewall.check(packet)
            if fw["match"]:
                if fw["action"] == "deny":
                    trace.append(self._entry(
                        "Firewall", f"Packet blocked by rule #{fw['rule_index']}"
                    ))
                    return trace
                else:
                    trace.append(self._entry(
                        "Firewall", f"Packet allowed by rule #{fw['rule_index']}"
                    ))

            # Check if destination reached
            if ipaddress.ip_address(dest_ip) in route["network"]:
                trace.append(self._entry("Router", f"Packet delivered to {dest_ip} via {route['iface']}"))
                return trace

            # Otherwise simulate forwarding
            trace.append(self._entry("Router", f"Forwarding to next hop {route['gateway']}"))

        trace.append(self._entry("Router", "Exceeded max hops"))
        return trace

    def _entry(self, component, action):
        return {"component": component, "action": action}
