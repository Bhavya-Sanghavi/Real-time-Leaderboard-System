import fakeredis
import os
from dotenv import load_dotenv

load_dotenv()

# Use fakeredis for development (in-memory Redis mock)
redis_client = fakeredis.FakeStrictRedis(
    host=os.getenv("REDIS_HOST", "localhost"),
    port=int(os.getenv("REDIS_PORT", 6379)),
    db=int(os.getenv("REDIS_DB", 0)),
    decode_responses=True,
)