import ipaddress

def port_in_range(port, rng):
    lo, hi = map(int, rng.split("-"))
    return lo <= port <= hi

class Firewall:
    def __init__(self, rules):
        self.rules = rules

    def check(self, packet):
        src_ip = ipaddress.ip_address(packet["source"]["ip"])
        proto = packet["protocol"].upper()
        dport = packet["dest_port"]

        for i, rule in enumerate(self.rules):
            # protocol match
            if rule["protocol"].upper() != proto:
                continue

            # source match
            if src_ip not in ipaddress.ip_network(rule["src"]):
                continue

            # port match
            if not port_in_range(dport, rule["dst_port"]):
                continue

            # rule matched
            return {
                "match": True,
                "action": rule["action"].lower(),
                "rule_index": i + 1,
                "rule": rule
            }

        # no rule matched
        return {"match": False}
