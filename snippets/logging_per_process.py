"""
Per-Process Logging with Rotation

Best practice: separate log files per process/service.

Why separate files:
- Easier to tail/debug one thing without noise
- Independent rotation and retention policies
- If one service goes crazy logging, it doesn't bury the others
- Simpler permissions if needed

Standard structure:
    /var/log/myapp/
    ├── agent-portfolio.log
    ├── agent-research.log
    ├── scheduler.log
    └── api.log

Or for home directory workflows:
    ~/logs/
    ├── alphaops-crm.log
    ├── attribution-agent.log
    └── scraper.log

When one file makes sense:
- Tiny scripts that run occasionally
- You specifically need to see cross-service event ordering
- You're aggregating into a central system anyway
"""

import logging
import os
from logging.handlers import RotatingFileHandler


def setup_logger(name: str, log_dir: str = "logs") -> logging.Logger:
    """
    Create a rotating file logger for a specific process/service.
    
    Args:
        name: Logger name (also used as filename)
        log_dir: Directory for log files (created if doesn't exist)
    
    Returns:
        Configured logger instance
    
    Example:
        log = setup_logger("attribution-agent")
        log.info("Started processing")
    """
    # Ensure log directory exists
    os.makedirs(log_dir, exist_ok=True)
    
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    
    # Avoid duplicate handlers if called multiple times
    if not logger.handlers:
        handler = RotatingFileHandler(
            f"{log_dir}/{name}.log",
            maxBytes=10_000_000,  # 10MB
            backupCount=5
        )
        handler.setFormatter(logging.Formatter(
            '%(asctime)s | %(levelname)s | %(message)s'
        ))
        logger.addHandler(handler)
    
    return logger


# Usage example
if __name__ == "__main__":
    log = setup_logger("example-service")
    log.info("Started processing")
    log.warning("Something to note")
    log.error("Something went wrong")
