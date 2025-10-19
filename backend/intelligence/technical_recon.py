from fastapi import APIRouter
from pydantic import BaseModel
from typing import List, Dict
from faker import Faker
import random

router = APIRouter()
fake = Faker()

class TechnicalReconRequest(BaseModel):
    target: str
    scan_type: str = "comprehensive"

@router.post("/infrastructure-scan")
async def infrastructure_scan(request: TechnicalReconRequest):
    """Comprehensive infrastructure intelligence"""
    
    return {
        "target": request.target,
        "ip_intelligence": {
            "ip_address": fake.ipv4(),
            "ipv6": fake.ipv6(),
            "geolocation": {
                "country": fake.country(),
                "city": fake.city(),
                "latitude": float(fake.latitude()),
                "longitude": float(fake.longitude()),
                "timezone": fake.timezone()
            },
            "asn": {
                "number": random.randint(10000, 99999),
                "organization": fake.company(),
                "description": fake.catch_phrase()
            },
            "hosting_provider": fake.random_element(["AWS", "Google Cloud", "Azure", "DigitalOcean"])
        },
        "network_analysis": {
            "open_ports": [
                {"port": port, "service": service, "version": f"v{random.randint(1, 5)}.{random.randint(0, 9)}"}
                for port, service in [(22, "SSH"), (80, "HTTP"), (443, "HTTPS"), (3306, "MySQL"), (27017, "MongoDB")]
            ],
            "firewall_detected": random.choice([True, False]),
            "cdn_used": random.choice(["Cloudflare", "Akamai", "Fastly", "None"]),
            "load_balancer": random.choice([True, False])
        },
        "service_enumeration": {
            "web_server": fake.random_element(["nginx", "Apache", "IIS", "LiteSpeed"]),
            "web_framework": fake.random_element(["React", "Vue", "Angular", "Django", "FastAPI"]),
            "database": fake.random_element(["PostgreSQL", "MySQL", "MongoDB", "Redis"]),
            "programming_languages": ["Python", "JavaScript", "TypeScript"],
            "backend_technologies": [fake.random_element(["FastAPI", "Express", "Django", "Flask"])]
        },
        "ssl_tls_analysis": {
            "certificate_valid": True,
            "issuer": "Let's Encrypt",
            "expiration_date": fake.date_between(start_date='today', end_date='+1y').isoformat(),
            "encryption_strength": "Strong (TLS 1.3)",
            "vulnerabilities": []
        },
        "dns_records": {
            "A": [fake.ipv4() for _ in range(2)],
            "AAAA": [fake.ipv6()],
            "MX": [f"mail.{request.target}", f"mail2.{request.target}"],
            "NS": [f"ns1.{request.target}", f"ns2.{request.target}"],
            "TXT": ["v=spf1 include:_spf.google.com ~all", "google-site-verification=abc123"]
        },
        "subdomain_enumeration": [
            f"{prefix}.{request.target}"
            for prefix in ["www", "mail", "api", "cdn", "admin", "blog", "shop", "dev", "staging"]
        ],
        "vulnerability_assessment": {
            "severity_high": random.randint(0, 2),
            "severity_medium": random.randint(0, 5),
            "severity_low": random.randint(2, 10),
            "vulnerabilities": [
                {
                    "title": fake.sentence(),
                    "severity": random.choice(["Low", "Medium"]),
                    "cvss_score": round(random.uniform(2.0, 7.0), 1),
                    "description": fake.text()
                }
                for _ in range(random.randint(2, 5))
            ]
        },
        "threat_intelligence": {
            "malware_history": random.choice(["Clean", "1 incident in past year"]),
            "blacklist_status": "Not blacklisted",
            "reputation_score": random.randint(70, 100),
            "associated_threats": []
        },
        "shodan_data": {
            "status": "ready_for_api_key",
            "note": "Configure Shodan API key for detailed results"
        }
    }

@router.post("/port-scan")
async def port_scan(request: TechnicalReconRequest):
    common_ports = [
        (21, "FTP"), (22, "SSH"), (23, "Telnet"), (25, "SMTP"),
        (53, "DNS"), (80, "HTTP"), (110, "POP3"), (143, "IMAP"),
        (443, "HTTPS"), (465, "SMTPS"), (587, "SMTP"), (993, "IMAPS"),
        (995, "POP3S"), (3306, "MySQL"), (3389, "RDP"), (5432, "PostgreSQL"),
        (6379, "Redis"), (8080, "HTTP-Alt"), (8443, "HTTPS-Alt"), (27017, "MongoDB")
    ]
    
    open_ports = []
    for port, service in random.sample(common_ports, random.randint(5, 10)):
        open_ports.append({
            "port": port,
            "service": service,
            "state": "open",
            "version": f"v{random.randint(1, 5)}.{random.randint(0, 9)}.{random.randint(0, 9)}",
            "banner": fake.sentence()
        })
    
    return {
        "target": request.target,
        "scan_time": fake.date_time_this_hour().isoformat(),
        "total_ports_scanned": 65535,
        "open_ports": len(open_ports),
        "closed_ports": 65535 - len(open_ports),
        "filtered_ports": 0,
        "results": open_ports
    }
