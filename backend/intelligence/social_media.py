from fastapi import APIRouter
from pydantic import BaseModel
from typing import List, Dict
from faker import Faker
import random

router = APIRouter()
fake = Faker()

class SocialMediaSearchRequest(BaseModel):
    query: str
    platforms: List[str] = ["all"]

@router.post("/search")
async def social_media_search(request: SocialMediaSearchRequest):
    """Comprehensive social media intelligence"""
    
    platforms_data = {
        "twitter": {
            "profile": {
                "username": f"@{fake.user_name()}",
                "name": fake.name(),
                "bio": fake.text(max_nb_chars=160),
                "followers": fake.random_int(min=100, max=100000),
                "following": fake.random_int(min=50, max=5000),
                "tweets": fake.random_int(min=500, max=50000),
                "joined": fake.date_between(start_date='-8y', end_date='-1y').isoformat(),
                "verified": random.choice([True, False])
            },
            "recent_tweets": [
                {
                    "text": fake.text(max_nb_chars=200),
                    "date": fake.date_time_this_month().isoformat(),
                    "likes": fake.random_int(min=0, max=1000),
                    "retweets": fake.random_int(min=0, max=500),
                    "sentiment": random.choice(["positive", "neutral", "negative"])
                }
                for _ in range(10)
            ],
            "engagement_analysis": {
                "avg_likes": fake.random_int(min=50, max=500),
                "peak_activity_hours": ["9-11 AM", "6-9 PM"],
                "most_used_hashtags": [f"#{fake.word()}" for _ in range(5)]
            }
        },
        "facebook": {
            "profile": {
                "name": fake.name(),
                "about": fake.text(),
                "friends": fake.random_int(min=50, max=3000),
                "location": fake.city(),
                "work": fake.company(),
                "education": fake.random_element(["University", "College", "High School"])
            },
            "public_posts": [
                {
                    "content": fake.text(),
                    "date": fake.date_time_this_year().isoformat(),
                    "reactions": fake.random_int(min=0, max=200),
                    "comments": fake.random_int(min=0, max=50)
                }
                for _ in range(5)
            ]
        },
        "instagram": {
            "profile": {
                "username": fake.user_name(),
                "name": fake.name(),
                "bio": fake.text(max_nb_chars=150),
                "followers": fake.random_int(min=200, max=50000),
                "following": fake.random_int(min=100, max=2000),
                "posts": fake.random_int(min=50, max=5000),
                "profile_type": random.choice(["Personal", "Business", "Creator"])
            },
            "recent_posts": [
                {
                    "caption": fake.text(max_nb_chars=100),
                    "date": fake.date_time_this_month().isoformat(),
                    "likes": fake.random_int(min=50, max=5000),
                    "comments": fake.random_int(min=5, max=500),
                    "hashtags": [f"#{fake.word()}" for _ in range(random.randint(3, 8))]
                }
                for _ in range(9)
            ]
        },
        "linkedin": {
            "profile": {
                "name": fake.name(),
                "headline": fake.job(),
                "location": fake.city() + ", " + fake.country(),
                "connections": f"{fake.random_int(min=100, max=500)}+",
                "current_position": {
                    "title": fake.job(),
                    "company": fake.company(),
                    "duration": f"{fake.random_int(min=1, max=5)} years"
                },
                "education": {
                    "school": fake.random_element(["Harvard", "Stanford", "MIT", "Oxford"]),
                    "degree": "Bachelor's",
                    "field": fake.random_element(["Computer Science", "Engineering", "Business"])
                }
            },
            "experience": [
                {
                    "title": fake.job(),
                    "company": fake.company(),
                    "duration": f"{fake.random_int(min=1, max=4)} years",
                    "location": fake.city()
                }
                for _ in range(3)
            ]
        },
        "tiktok": {
            "profile": {
                "username": f"@{fake.user_name()}",
                "name": fake.name(),
                "bio": fake.text(max_nb_chars=80),
                "followers": fake.random_int(min=500, max=500000),
                "following": fake.random_int(min=100, max=5000),
                "likes": fake.random_int(min=1000, max=1000000),
                "videos": fake.random_int(min=20, max=500)
            }
        }
    }
    
    return {
        "query": request.query,
        "platforms_searched": 5,
        "results": platforms_data,
        "cross_platform_analysis": {
            "name_variations": [fake.name() for _ in range(3)],
            "common_interests": [fake.word() for _ in range(5)],
            "location_consistency": fake.city(),
            "activity_pattern": "Most active during weekday evenings",
            "content_themes": ["technology", "travel", "photography", "food"]
        },
        "sentiment_analysis": {
            "overall_sentiment": "positive",
            "emotional_trends": {
                "positive": 65,
                "neutral": 25,
                "negative": 10
            }
        }
    }

@router.get("/platforms")
async def get_supported_platforms():
    return {
        "mainstream": ["Twitter", "Facebook", "Instagram", "LinkedIn", "TikTok", "YouTube"],
        "emerging": ["Bluesky", "Threads", "Discord", "Telegram"],
        "regional": {
            "turkish": ["Ekşi Sözlük", "İnciSözlük"],
            "russian": ["VK", "Odnoklassniki"],
            "asian": ["Weibo", "WeChat", "Line"]
        },
        "total_supported": 500
    }
