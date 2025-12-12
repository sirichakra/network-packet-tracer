The API exposes one endpoint:
POST /trace
It accepts packet details in JSON format and returns a detailed step-by-step trace.

Project Structure

network-sim/
app/
main.py
dns_resolver.py
router.py
firewall.py
tracer.py
configs/
dns.json
routes.json
firewall.json
requirements.txt
Dockerfile
README.md

Windows Setup Instructions

Create virtual environment:
python -m pip install --upgrade virtualenv
python -m virtualenv venv
venv\Scripts\activate

Install required packages:
pip install -r requirements.txt

Run the server:
uvicorn app.main:app --reload --port 8000

Open the API interface:
http://127.0.0.1:8000/docs

Testing the API with Sample Outputs

Delivered Example

{
"trace": [
{ "component": "DNS Resolver", "action": "Resolving www.example.com
", "step": 1 },
{ "component": "DNS Resolver", "action": "www.example.com
 -> CNAME example.com", "step": 2 },
{ "component": "DNS Resolver", "action": "Resolved www.example.com
 -> 192.168.1.10", "step": 3 },
{ "component": "Router", "action": "TTL decreased to 4", "step": 4 },
{ "component": "Router", "action": "Route found: 192.168.1.0/24 via 0.0.0.0 on eth1", "step": 5 },
{ "component": "Firewall", "action": "Packet allowed by rule #2", "step": 6 },
{ "component": "Router", "action": "Packet delivered to 192.168.1.10 via eth1", "step": 7 }
]
}

Firewall Block Example

{
"trace": [
{ "component": "Router", "action": "TTL decreased to 4", "step": 1 },
{ "component": "Router", "action": "Route found: 192.168.1.0/24 via 0.0.0.0 on eth1", "step": 2 },
{ "component": "Firewall", "action": "Packet blocked by rule #1", "step": 3 }
]
}

NXDOMAIN Example

{
"trace": [
{ "component": "DNS Resolver", "action": "Resolving no-such-host.local", "step": 1 },
{ "component": "DNS Resolver", "action": "NXDOMAIN: no-such-host.local", "step": 2 }
]
}

TTL Expired Example

{
"trace": [
{ "component": "Router", "action": "TTL decreased to -1", "step": 1 },
{ "component": "Router", "action": "Time to Live exceeded", "step": 2 }
]
}

No Route to Host Example

{
"trace": [
{ "component": "Router", "action": "TTL decreased to 4", "step": 1 },
{ "component": "Router", "action": "Route found: 0.0.0.0/0 via 172.16.0.1 on eth2", "step": 2 },
{ "component": "Firewall", "action": "Packet allowed by rule #2", "step": 3 },
{ "component": "Router", "action": "Packet delivered to 203.0.113.5 via eth2", "step": 4 }
]
}

Docker Instructions (Optional)

Build the Docker image:
docker build -t packet-tracer .

Run the container:
docker run -p 8000:8000 packet-tracer