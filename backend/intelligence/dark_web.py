from fastapi import APIRouter
from pydantic import BaseModel
from typing import List, Dict
from faker import Faker
import random

router = APIRouter()
fake = Faker()

class DarkWebSearchRequest(BaseModel):
    query: str
    search_type: str = "all"

@router.post("/search")
async def dark_web_search(request: DarkWebSearchRequest):
    """Dark web and alternative source monitoring"""
    
    return {
        "query": request.query,
        "marketplace_findings": [
            {
                "marketplace": random.choice(["AlphaBay", "Dream Market", "Empire Market", "White House Market"]),
                "listing_type": random.choice(["Data", "Services", "Digital goods", "Information"]),
                "relevance_score": random.randint(70, 99),
                "date_found": fake.date_time_this_year().isoformat(),
                "description": fake.text(max_nb_chars=200),
                "vendor": f"vendor_{fake.user_name()}",
                "vendor_reputation": f"{random.randint(60, 100)}/100"
            }
            for _ in range(random.randint(0, 5))
        ],
        "forum_mentions": [
            {
                "forum": random.choice(["Dread", "RaidForums", "BreachForums", "XSS", "Exploit.in"]),
                "thread_title": fake.sentence(),
                "post_date": fake.date_time_this_year().isoformat(),
                "author": fake.user_name(),
                "excerpt": fake.text(max_nb_chars=150),
                "relevance": random.randint(65, 95)
            }
            for _ in range(random.randint(2, 10))
        ],
        "paste_sites": [
            {
                "site": site,
                "paste_id": fake.sha256()[:16],
                "date": fake.date_time_this_month().isoformat(),
                "content_preview": fake.text(max_nb_chars=100),
                "matches": random.randint(1, 10),
                "url": f"https://{site.lower()}.com/{fake.sha256()[:8]}"
            }
            for site in random.sample(["Pastebin", "Ghostbin", "Rentry", "JustPaste.it"], 3)
        ],
        "breach_databases": [
            {
                "database_name": fake.company() + " Breach",
                "breach_date": fake.date_between(start_date='-3y', end_date='today').isoformat(),
                "records_count": f"{random.randint(1, 500)}M records",
                "data_types": random.sample(["emails", "passwords", "names", "addresses", "phones", "SSN"], random.randint(2, 4)),
                "availability": random.choice(["Public", "Private sale", "Restricted"])
            }
            for _ in range(random.randint(1, 5))
        ],
        "encrypted_communications": {
            "telegram_channels": random.randint(0, 5),
            "discord_servers": random.randint(0, 3),
            "encrypted_forums": random.randint(0, 4)
        }
    }

@router.get("/archive-search")
async def archive_search(url: str):
    """Web archives and historical data"""
    
    return {
        "url": url,
        "wayback_machine": {
            "total_snapshots": random.randint(50, 5000),
            "first_snapshot": fake.date_between(start_date='-15y', end_date='-10y').isoformat(),
            "last_snapshot": fake.date_this_month().isoformat(),
            "availability": "Available"
        },
        "archive_is": {
            "snapshots": random.randint(10, 500),
            "oldest": fake.date_between(start_date='-8y', end_date='-5y').isoformat(),
            "newest": fake.date_this_month().isoformat()
        },
        "significant_changes": [
            {
                "date": fake.date_between(start_date='-5y', end_date='today').isoformat(),
                "change_type": random.choice(["Content update", "Design change", "Major revision", "Complete redesign"]),
                "description": fake.text(max_nb_chars=100)
            }
            for _ in range(random.randint(3, 10))
        ],
        "deleted_content": [
            {
                "snapshot_date": fake.date_between(start_date='-3y', end_date='-1y').isoformat(),
                "content_type": random.choice(["Page", "Image", "Document", "Video"]),
                "description": fake.sentence()
            }
            for _ in range(random.randint(2, 8))
        ]
    }

@router.get("/monitoring-sources")
async def get_monitoring_sources():
    return {
        "dark_web_markets": ["AlphaBay", "Dream", "Empire", "White House", "Tor Market"],
        "forums": ["Dread", "RaidForums", "BreachForums", "XSS", "Exploit.in", "HackForums"],
        "paste_sites": ["Pastebin", "Ghostbin", "Rentry", "JustPaste.it", "Hastebin"],
        "archives": ["Wayback Machine", "Archive.is", "Archive.today", "Library of Congress"],
        "breach_databases": ["Have I Been Pwned", "Dehashed", "Leak-Lookup", "Intelligence X"],
        "total_sources": 200
    }
