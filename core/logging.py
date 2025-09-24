"""
Logging configuration for Enterprise AI Assistant Platform
"""

import logging
import structlog
import sys
from typing import Any, Dict
from core.config import settings

def setup_logging() -> structlog.stdlib.BoundLogger:
    """Setup structured logging with correlation IDs"""
    
    # Configure standard library logging
    logging.basicConfig(
        format="%(message)s",
        stream=sys.stdout,
        level=getattr(logging, settings.LOG_LEVEL.upper())
    )
    
    # Configure structlog
    structlog.configure(
        processors=[
            structlog.processors.TimeStamper(fmt="iso"),
            structlog.processors.add_log_level,
            structlog.processors.JSONRenderer()
        ],
        wrapper_class=structlog.stdlib.BoundLogger,
        logger_factory=structlog.stdlib.LoggerFactory(),
        cache_logger_on_first_use=True,
    )
    
    return structlog.get_logger("enterprise_ai")

def get_logger(name: str) -> structlog.stdlib.BoundLogger:
    """Get a logger instance with the given name"""
    return structlog.get_logger(name)

class CorrelationIdFilter(logging.Filter):
    """Add correlation ID to log records"""
    
    def __init__(self, correlation_id: str = None):
        super().__init__()
        self.correlation_id = correlation_id or "N/A"
    
    def filter(self, record: logging.LogRecord) -> bool:
        record.correlation_id = self.correlation_id
        return True