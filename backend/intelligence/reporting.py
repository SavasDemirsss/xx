from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Optional, Any
from datetime import datetime
from faker import Faker
import random
import json

router = APIRouter()
fake = Faker()

class ReportCreateRequest(BaseModel):
    investigation_id: str
    report_type: str
    format: str = "pdf"
    include_sections: Optional[List[str]] = None

class Report(BaseModel):
    id: str
    investigation_id: str
    report_type: str
    format: str
    created_at: str
    file_size: str
    download_url: str

@router.post("/generate")
async def generate_report(request: ReportCreateRequest):
    """Generate intelligence report"""
    
    report_id = fake.uuid4()
    
    return {
        "id": report_id,
        "investigation_id": request.investigation_id,
        "report_type": request.report_type,
        "format": request.format,
        "status": "generated",
        "created_at": datetime.now().isoformat(),
        "file_size": f"{random.randint(1, 50)}MB",
        "download_url": f"/api/reports/download/{report_id}",
        "preview_url": f"/api/reports/preview/{report_id}",
        "sections_included": request.include_sections or [
            "Executive Summary",
            "Digital Footprint Analysis",
            "Social Media Intelligence",
            "Technical Reconnaissance",
            "Risk Assessment",
            "Recommendations"
        ]
    }

@router.get("/list")
async def list_reports(investigation_id: Optional[str] = None):
    """List generated reports"""
    
    return {
        "reports": [
            {
                "id": fake.uuid4(),
                "investigation_id": investigation_id or fake.uuid4(),
                "report_type": random.choice(["comprehensive", "executive", "technical", "legal"]),
                "format": random.choice(["pdf", "html", "json", "xlsx"]),
                "created_at": fake.date_time_this_month().isoformat(),
                "file_size": f"{random.randint(1, 50)}MB",
                "created_by": fake.email(),
                "download_count": random.randint(0, 50)
            }
            for _ in range(random.randint(5, 15))
        ],
        "total_reports": random.randint(50, 500)
    }

@router.get("/preview/{report_id}")
async def preview_report(report_id: str):
    """Preview report content"""
    
    return {
        "report_id": report_id,
        "content": {
            "executive_summary": {
                "title": "Executive Summary",
                "content": fake.text(max_nb_chars=500),
                "key_findings": [
                    fake.sentence() for _ in range(5)
                ],
                "risk_score": random.randint(30, 90),
                "confidence_level": f"{random.randint(75, 98)}%"
            },
            "digital_footprint": {
                "title": "Digital Footprint Analysis",
                "email_addresses_found": random.randint(2, 10),
                "social_media_accounts": random.randint(5, 20),
                "usernames_discovered": random.randint(10, 50),
                "data_breaches": random.randint(0, 5),
                "overall_exposure": random.choice(["Low", "Moderate", "High", "Very High"])
            },
            "social_media_intelligence": {
                "title": "Social Media Intelligence",
                "platforms_analyzed": random.randint(5, 15),
                "posts_analyzed": random.randint(100, 5000),
                "sentiment": {
                    "positive": random.randint(30, 70),
                    "neutral": random.randint(20, 40),
                    "negative": random.randint(5, 30)
                },
                "key_themes": [fake.word() for _ in range(8)],
                "network_size": random.randint(500, 50000)
            },
            "technical_reconnaissance": {
                "title": "Technical Reconnaissance",
                "domains_found": random.randint(1, 20),
                "subdomains_discovered": random.randint(5, 100),
                "open_ports": random.randint(3, 15),
                "vulnerabilities": random.randint(0, 10),
                "security_rating": random.choice(["A", "B", "C", "D", "F"])
            },
            "risk_assessment": {
                "title": "Risk Assessment",
                "overall_risk": random.randint(30, 90),
                "categories": {
                    "data_exposure": random.randint(20, 90),
                    "identity_theft": random.randint(20, 80),
                    "privacy_risk": random.randint(30, 85),
                    "security_vulnerabilities": random.randint(10, 70)
                },
                "critical_findings": random.randint(0, 5),
                "recommendations_count": random.randint(5, 20)
            },
            "recommendations": {
                "title": "Recommendations",
                "immediate_actions": [
                    fake.sentence() for _ in range(3)
                ],
                "short_term_actions": [
                    fake.sentence() for _ in range(5)
                ],
                "long_term_strategy": [
                    fake.sentence() for _ in range(3)
                ]
            }
        },
        "metadata": {
            "generated_at": fake.date_time_this_month().isoformat(),
            "sources_consulted": random.randint(50, 200),
            "data_points_analyzed": random.randint(1000, 50000),
            "analysis_duration": f"{random.randint(5, 60)} minutes"
        }
    }

@router.get("/download/{report_id}")
async def download_report(report_id: str, format: str = "pdf"):
    """Download report file"""
    
    return {
        "report_id": report_id,
        "format": format,
        "download_url": f"https://reports.osint-platform.com/{report_id}.{format}",
        "expires_at": fake.date_time_between(start_date='now', end_date='+7d').isoformat(),
        "file_size": f"{random.randint(1, 50)}MB"
    }

@router.get("/templates")
async def get_report_templates():
    """Get available report templates"""
    
    return {
        "templates": [
            {
                "id": "comprehensive",
                "name": "Comprehensive Intelligence Report",
                "description": "Full intelligence report with all modules",
                "sections": [
                    "Executive Summary", "Digital Footprint", "Social Media",
                    "Facial Recognition", "Person Search", "Technical Recon",
                    "Public Records", "Financial Intel", "Geospatial",
                    "Risk Assessment", "Recommendations"
                ],
                "estimated_pages": "50-100"
            },
            {
                "id": "executive",
                "name": "Executive Summary Report",
                "description": "High-level overview for executives",
                "sections": [
                    "Executive Summary", "Key Findings", "Risk Score",
                    "Critical Recommendations"
                ],
                "estimated_pages": "5-10"
            },
            {
                "id": "technical",
                "name": "Technical Analysis Report",
                "description": "Detailed technical reconnaissance",
                "sections": [
                    "Infrastructure Analysis", "Vulnerability Assessment",
                    "Network Mapping", "Security Posture", "Technical Recommendations"
                ],
                "estimated_pages": "20-40"
            },
            {
                "id": "legal",
                "name": "Legal Dossier",
                "description": "Report formatted for legal proceedings",
                "sections": [
                    "Subject Identity", "Public Records", "Court Records",
                    "Financial History", "Digital Evidence", "Chain of Custody"
                ],
                "estimated_pages": "30-60"
            }
        ],
        "formats": ["PDF", "HTML", "JSON", "CSV", "XLSX", "DOCX", "PPTX"]
    }

@router.get("/analytics")
async def get_report_analytics():
    """Get reporting analytics"""
    
    return {
        "total_reports_generated": random.randint(100, 10000),
        "reports_this_month": random.randint(50, 500),
        "most_popular_type": "comprehensive",
        "most_popular_format": "pdf",
        "average_generation_time": f"{random.randint(2, 10)} minutes",
        "by_type": {
            "comprehensive": random.randint(100, 5000),
            "executive": random.randint(50, 2000),
            "technical": random.randint(30, 1000),
            "legal": random.randint(20, 500)
        },
        "by_format": {
            "pdf": random.randint(200, 8000),
            "html": random.randint(50, 2000),
            "json": random.randint(30, 1000),
            "xlsx": random.randint(20, 500)
        }
    }
