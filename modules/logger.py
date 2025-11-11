"""
Enhanced Logging System
Provides better logging with formatted output and multiple log levels
"""
import logging
import pathlib
import sys
from datetime import datetime
from typing import Optional

class EnhancedLogger:
    """Enhanced logger with better formatting and multiple handlers"""
    
    def __init__(self, log_file_path: Optional[pathlib.Path] = None, log_level: int = logging.INFO):
        self.logger = logging.getLogger('ESETKEYMAKER')
        self.logger.setLevel(log_level)
        
        # Prevent duplicate handlers
        if self.logger.handlers:
            return
            
        # Console handler with better formatting
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(log_level)
        console_formatter = logging.Formatter(
            '%(asctime)s | %(levelname)-8s | %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        console_handler.setFormatter(console_formatter)
        self.logger.addHandler(console_handler)
        
        # File handler if log file path is provided
        if log_file_path:
            file_handler = logging.FileHandler(log_file_path, mode='w', encoding='utf-8')
            file_handler.setLevel(logging.DEBUG)
            file_formatter = logging.Formatter(
                '%(asctime)s | %(levelname)-8s | %(name)s | %(funcName)s:%(lineno)d | %(message)s',
                datefmt='%Y-%m-%d %H:%M:%S'
            )
            file_handler.setFormatter(file_formatter)
            self.logger.addHandler(file_handler)
    
    def debug(self, message: str):
        """Log debug message"""
        self.logger.debug(message)
    
    def info(self, message: str):
        """Log info message"""
        self.logger.info(message)
    
    def warning(self, message: str):
        """Log warning message"""
        self.logger.warning(message)
    
    def error(self, message: str, exc_info: bool = False):
        """Log error message"""
        self.logger.error(message, exc_info=exc_info)
    
    def critical(self, message: str, exc_info: bool = False):
        """Log critical message"""
        self.logger.critical(message, exc_info=exc_info)
    
    def success(self, message: str):
        """Log success message (info level with special formatting)"""
        self.logger.info(f"✓ {message}")
    
    def section(self, title: str):
        """Log section header"""
        self.logger.info(f"\n{'='*60}")
        self.logger.info(f"  {title}")
        self.logger.info(f"{'='*60}")

