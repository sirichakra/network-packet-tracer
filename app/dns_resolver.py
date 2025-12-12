class DNSResolver:
    def __init__(self, cfg):
        self.a = cfg.get("A", {})
        self.cname = cfg.get("CNAME", {})

    def resolve(self, hostname, max_cname_follow=5):
        notes = []
        current = hostname

        for _ in range(max_cname_follow):
            # Direct A record
            if current in self.a:
                return {"ip": self.a[current], "notes": notes}

            # CNAME forwarding
            if current in self.cname:
                target = self.cname[current]
                notes.append(f"{current} -> CNAME {target}")
                current = target
                continue

            # No match
            return None

        # Too many CNAME loops
        return None
