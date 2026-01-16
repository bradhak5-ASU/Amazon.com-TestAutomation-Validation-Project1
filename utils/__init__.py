"""
Utilities Package

This package contains utility modules for the test automation framework:
- config_manager: Configuration file handling
- driver_factory: WebDriver creation and management
- wait_conditions: Custom Selenium wait conditions
- logger: Logging utilities
"""

from utils.config_manager import ConfigManager, config
from utils.driver_factory import DriverFactory
from utils.logger import get_logger, TestLogger

__all__ = [
    'ConfigManager',
    'config',
    'DriverFactory',
    'get_logger',
    'TestLogger',
]
