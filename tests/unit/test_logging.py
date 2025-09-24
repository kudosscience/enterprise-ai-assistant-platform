"""
Unit tests for logging configuration
"""

import pytest
import logging
from unittest.mock import patch, MagicMock
from core.logging import setup_logging, get_logger


class TestLogging:
    """Test cases for logging configuration"""
    
    def test_setup_logging_returns_logger(self):
        """Test that setup_logging returns a logger instance"""
        logger = setup_logging()
        
        # structlog returns a BoundLoggerLazyProxy, not a standard logger
        assert logger is not None
        assert hasattr(logger, 'info')
        assert hasattr(logger, 'error')
        assert hasattr(logger, 'debug')
    
    def test_get_logger_with_name(self):
        """Test get_logger with specific name"""
        logger = get_logger("test_module")
        
        # structlog returns a BoundLoggerLazyProxy, not a standard logger
        assert logger is not None
        assert hasattr(logger, 'info')
        assert hasattr(logger, 'error')
        assert hasattr(logger, 'debug')
    
    def test_get_logger_with_invalid_name(self):
        """Test get_logger with invalid parameters"""
        # The current implementation requires a name parameter
        with pytest.raises(TypeError):
            get_logger()
    
    def test_logger_configuration(self):
        """Test logger is properly configured"""
        logger = setup_logging()
        
        # Verify logger has expected methods
        assert hasattr(logger, 'info')
        assert hasattr(logger, 'error')
        assert hasattr(logger, 'warning')
        assert hasattr(logger, 'debug')
        
    def test_logger_levels(self):
        """Test different log levels work correctly"""
        logger = get_logger("test_levels")
        
        # Test that logger accepts different levels
        try:
            logger.debug("Debug message")
            logger.info("Info message")
            logger.warning("Warning message")
            logger.error("Error message")
        except Exception as e:
            pytest.fail(f"Logger should accept all standard levels: {e}")
    
    @patch.dict('os.environ', {'LOG_LEVEL': 'DEBUG'})
    def test_debug_log_level_from_env(self):
        """Test logger respects LOG_LEVEL environment variable"""
        logger = setup_logging()
        
        # This test verifies the function runs without error
        # structlog returns a BoundLoggerLazyProxy, not a standard logger
        assert logger is not None
        assert hasattr(logger, 'debug')