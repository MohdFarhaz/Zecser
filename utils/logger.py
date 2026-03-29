from loguru import logger
import sys

# This creates a folder called 'logs' and a file to track the AI
logger.add("logs/ai_recruiter.log", rotation="10 MB", level="INFO")

def get_env_logger():
    return logger