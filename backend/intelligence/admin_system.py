from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Optional
from datetime import datetime, timezone
import os
from faker import Faker
import random

router = APIRouter()
fake = Faker()

class APIKeyCreate(BaseModel):
    service_name: str
    api_key: str
    
class APIKeyResponse(BaseModel):
    id: str
    service_name: str
    api_key_preview: str
    created_at: str
    status: str

class SystemStats(BaseModel):
    total_investigations: int
    active_users: int
    api_calls_today: int
    system_health: str

@router.get("/api-keys")
async def list_api_keys():
    """List configured API keys"""
    
    services = [
        "Hunter.io", "Shodan", "VirusTotal", "PimEyes", "Google CSE",
        "Twitter API", "Facebook Graph", "LinkedIn API", "Instagram API",
        "Censys", "Chainalysis", "Sentinel Hub", "Maxar"
    ]
    
    return {
        "api_keys": [
            {
                "id": fake.uuid4(),
                "service_name": service,
                "api_key_preview": f"{fake.sha256()[:8]}...{fake.sha256()[-4:]}",
                "status": random.choice(["active", "ready_for_key", "not_configured"]),
                "created_at": fake.date_time_this_year().isoformat(),
                "last_used": fake.date_time_this_month().isoformat() if random.choice([True, False]) else None,
                "usage_count": random.randint(0, 10000),
                "rate_limit": f"{random.randint(100, 10000)}/day"
            }
            for service in services
        ],
        "configured": 3,
        "total_services": len(services)
    }

@router.post("/api-keys")
async def add_api_key(key_data: APIKeyCreate):
    """Add or update API key"""
    
    return {
        "id": fake.uuid4(),
        "service_name": key_data.service_name,
        "api_key_preview": f"{key_data.api_key[:8]}...{key_data.api_key[-4:]}",
        "status": "active",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "message": f"API key for {key_data.service_name} configured successfully"
    }

@router.delete("/api-keys/{key_id}")
async def delete_api_key(key_id: str):
    """Delete API key"""
    return {"message": "API key deleted successfully"}

@router.get("/system-stats")
async def get_system_stats():
    """System statistics and health"""
    
    return {
        "overview": {
            "total_investigations": random.randint(100, 10000),
            "active_users": random.randint(10, 500),
            "investigations_today": random.randint(5, 100),
            "api_calls_today": random.randint(1000, 50000),
            "data_sources_active": random.randint(150, 200)
        },
        "system_health": {
            "status": "operational",
            "uptime": f"{random.randint(1, 365)} days",
            "cpu_usage": f"{random.randint(20, 70)}%",
            "memory_usage": f"{random.randint(40, 80)}%",
            "database_size": f"{random.randint(1, 500)}GB",
            "response_time_avg": f"{random.randint(50, 300)}ms"
        },
        "module_status": {
            "digital_footprint": "operational",
            "social_media": "operational",
            "facial_recognition": "operational",
            "person_search": "operational",
            "technical_recon": "operational",
            "public_records": "operational",
            "financial_intel": "operational",
            "geospatial": "operational",
            "ai_analysis": "operational",
            "dark_web": "operational",
            "reporting": "operational"
        },
        "api_usage": {
            "today": random.randint(1000, 10000),
            "this_week": random.randint(5000, 50000),
            "this_month": random.randint(20000, 200000),
            "top_endpoints": [
                {"endpoint": "/intelligence/social-media/search", "calls": random.randint(500, 5000)},
                {"endpoint": "/intelligence/person-search/comprehensive", "calls": random.randint(400, 4000)},
                {"endpoint": "/intelligence/facial-recognition/analyze", "calls": random.randint(300, 3000)}
            ]
        },
        "recent_errors": [
            {
                "timestamp": fake.date_time_this_week().isoformat(),
                "endpoint": f"/api/intelligence/{random.choice(['social-media', 'facial', 'person'])}",
                "error": "API rate limit exceeded",
                "severity": "warning"
            }
            for _ in range(random.randint(0, 3))
        ]
    }

@router.get("/users")
async def list_users():
    """List platform users"""
    
    return {
        "users": [
            {
                "id": fake.uuid4(),
                "email": fake.email(),
                "full_name": fake.name(),
                "role": random.choice(["super_admin", "analyst", "viewer"]),
                "created_at": fake.date_time_this_year().isoformat(),
                "last_login": fake.date_time_this_month().isoformat(),
                "investigations_count": random.randint(5, 500),
                "status": random.choice(["active", "inactive"])
            }
            for _ in range(random.randint(5, 20))
        ],
        "total_users": random.randint(20, 100),
        "active_users": random.randint(10, 50)
    }

@router.get("/audit-logs")
async def get_audit_logs(limit: int = 50):
    """Get system audit logs"""
    
    actions = [
        "Investigation created", "Report generated", "API key added",
        "User logged in", "Search performed", "Data exported",
        "Settings updated", "User created", "Investigation deleted"
    ]
    
    return {
        "logs": [
            {
                "id": fake.uuid4(),
                "timestamp": fake.date_time_this_month().isoformat(),
                "user": fake.email(),
                "action": random.choice(actions),
                "resource": random.choice(["investigation", "user", "api_key", "report"]),
                "details": fake.sentence(),
                "ip_address": fake.ipv4(),
                "user_agent": fake.user_agent()
            }
            for _ in range(limit)
        ],
        "total_logs": random.randint(1000, 100000)
    }

@router.get("/system-settings")
async def get_system_settings():
    """Get system configuration"""
    
    return {
        "general": {
            "platform_name": "OSINT Intelligence Platform",
            "timezone": "UTC",
            "language": "English",
            "data_retention_days": 365
        },
        "security": {
            "two_factor_auth": True,
            "session_timeout_minutes": 30,
            "password_policy": "Strong",
            "api_rate_limiting": True
        },
        "notifications": {
            "email_alerts": True,
            "investigation_completed": True,
            "system_health_alerts": True,
            "api_key_expiration": True
        },
        "data_sources": {
            "auto_refresh_interval": "24 hours",
            "cache_duration": "1 hour",
            "concurrent_requests": 10
        }
    }

@router.post("/system-settings")
async def update_system_settings(settings: Dict):
    """Update system settings"""
    return {"message": "Settings updated successfully", "settings": settings}
