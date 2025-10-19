from fastapi import APIRouter
from pydantic import BaseModel
from typing import List, Dict
from faker import Faker
import random

router = APIRouter()
fake = Faker()

class PublicRecordSearchRequest(BaseModel):
    query: str
    record_type: str = "all"

@router.post("/search")
async def public_records_search(request: PublicRecordSearchRequest):
    """Search public records and government data"""
    
    return {
        "query": request.query,
        "corporate_records": {
            "companies": [
                {
                    "name": fake.company(),
                    "registration_number": f"REG-{random.randint(100000, 999999)}",
                    "incorporation_date": fake.date_between(start_date='-20y', end_date='-1y').isoformat(),
                    "status": random.choice(["Active", "Inactive", "Dissolved"]),
                    "business_type": fake.random_element(["LLC", "Corporation", "Partnership", "Sole Proprietorship"]),
                    "registered_address": fake.address(),
                    "directors": [fake.name() for _ in range(random.randint(1, 5))],
                    "shareholders": [
                        {"name": fake.name(), "shares": f"{random.randint(10, 50)}%"}
                        for _ in range(random.randint(1, 3))
                    ],
                    "annual_revenue": f"${random.randint(100, 10000)}K"
                }
                for _ in range(random.randint(1, 5))
            ]
        },
        "court_records": {
            "civil_cases": [
                {
                    "case_number": f"CIV-{random.randint(100000, 999999)}",
                    "case_type": random.choice(["Contract Dispute", "Personal Injury", "Property", "Debt Collection"]),
                    "filing_date": fake.date_between(start_date='-5y', end_date='today').isoformat(),
                    "parties": [fake.name() for _ in range(2)],
                    "status": random.choice(["Active", "Settled", "Dismissed", "Judgment"]),
                    "amount": f"${random.randint(5000, 500000)}"
                }
                for _ in range(random.randint(0, 3))
            ],
            "criminal_cases": [
                {
                    "case_number": f"CR-{random.randint(100000, 999999)}",
                    "charge": random.choice(["DUI", "Theft", "Assault", "Fraud"]),
                    "filing_date": fake.date_between(start_date='-10y', end_date='-1y').isoformat(),
                    "disposition": random.choice(["Convicted", "Acquitted", "Dismissed", "Pending"]),
                    "sentence": random.choice(["Probation", "Fine", "Community Service", "Suspended"])
                }
                for _ in range(random.randint(0, 2))
            ]
        },
        "property_records": {
            "properties": [
                {
                    "address": fake.address(),
                    "owner": fake.name(),
                    "property_type": random.choice(["Residential", "Commercial", "Land"]),
                    "purchase_date": fake.date_between(start_date='-15y', end_date='today').isoformat(),
                    "purchase_price": f"${random.randint(100000, 2000000):,}",
                    "assessed_value": f"${random.randint(100000, 2000000):,}",
                    "lot_size": f"{random.randint(1000, 50000)} sq ft",
                    "year_built": random.randint(1950, 2023)
                }
                for _ in range(random.randint(1, 3))
            ]
        },
        "professional_licenses": [
            {
                "license_type": fake.random_element(["Medical", "Legal", "Real Estate", "Contractor"]),
                "license_number": f"LIC-{random.randint(10000, 99999)}",
                "issue_date": fake.date_between(start_date='-10y', end_date='-1y').isoformat(),
                "expiration_date": fake.date_between(start_date='today', end_date='+5y').isoformat(),
                "status": random.choice(["Active", "Expired", "Suspended"]),
                "issuing_authority": fake.company()
            }
            for _ in range(random.randint(0, 3))
        ],
        "government_contracts": [
            {
                "contract_number": f"GC-{random.randint(100000, 999999)}",
                "agency": fake.company(),
                "description": fake.text(),
                "award_date": fake.date_between(start_date='-3y', end_date='today').isoformat(),
                "value": f"${random.randint(50000, 5000000):,}",
                "status": random.choice(["Completed", "In Progress", "Cancelled"])
            }
            for _ in range(random.randint(0, 2))
        ],
        "voter_registration": {
            "registered": random.choice([True, False]),
            "party_affiliation": random.choice(["Democrat", "Republican", "Independent", "Not Registered"]),
            "voting_history": [str(year) for year in range(2016, 2025, 2)]
        }
    }

@router.get("/sources")
async def get_public_record_sources():
    return {
        "us_federal": [
            "SEC Edgar", "Federal Court Records (PACER)", "USPTO",
            "Federal Contracts (SAM.gov)", "FAA Registry"
        ],
        "us_state": [
            "Secretary of State Registries", "State Court Systems",
            "Professional Licensing Boards", "Property Assessor Offices"
        ],
        "international": [
            "Companies House (UK)", "OpenCorporates (Global)",
            "Trade Registries (EU)", "Resmi Gazete (Turkey)"
        ],
        "total_sources": 500
    }
