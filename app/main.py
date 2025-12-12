from fastapi import FastAPI
from pydantic import BaseModel
import json, os
from typing import Optional
from app.tracer import PacketTracer

app = FastAPI(title="Packet Tracer API")

BASE_DIR = os.path.dirname(os.path.dirname(__file__))      # project root
CFG_DIR = os.path.join(BASE_DIR, "configs")                # configs folder

def load_json(path):
    with open(path, "r") as f:
        return json.load(f)

dns_cfg = load_json(os.path.join(CFG_DIR, "dns.json"))
routes_cfg = load_json(os.path.join(CFG_DIR, "routes.json"))
fw_cfg = load_json(os.path.join(CFG_DIR, "firewall.json"))

tracer = PacketTracer(dns_cfg, routes_cfg, fw_cfg)

class Endpoint(BaseModel):
    ip: Optional[str] = None
    hostname: Optional[str] = None

class Packet(BaseModel):
    source: Endpoint
    destination: Endpoint
    protocol: str
    dest_port: int
    ttl: int
    src_port: Optional[int] = None

@app.post("/trace")
def trace(packet: Packet):
    raw = packet.dict()
    result = tracer.trace(raw)

    numbered = []
    for i, step in enumerate(result, start=1):
        entry = step.copy()
        entry["step"] = i
        numbered.append(entry)

    return {"trace": numbered}
