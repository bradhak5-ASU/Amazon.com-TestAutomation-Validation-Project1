import os
import logging
from datetime import datetime
from typing import Optional

from utils.config_manager import ConfigManager


def get_logger(name: str, level: Optional[str] = None) -> logging.Logger:
    config = ConfigManager()
    logger = logging.getLogger(name)
    
    log_level_str = level or config.get('logging.level', 'INFO')
    log_level = getattr(logging, log_level_str.upper(), logging.INFO)
    logger.setLevel(log_level)
    
    if logger.handlers:
        return logger
    
    log_format = config.get('logging.format', '%(asctime)s - %(levelname)s - %(name)s - %(message)s')
    formatter = logging.Formatter(log_format)
    
    console_handler = logging.StreamHandler()
    console_handler.setLevel(log_level)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)
    
    log_file = config.get('logging.file', 'reports/logs/test_execution.log')
    log_dir = os.path.dirname(log_file)
    if log_dir and not os.path.exists(log_dir):
        os.makedirs(log_dir, exist_ok=True)
    
    base_name, ext = os.path.splitext(log_file)
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    timestamped_log_file = f"{base_name}_{timestamp}{ext}"
    
    file_handler = logging.FileHandler(timestamped_log_file)
    file_handler.setLevel(log_level)
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)
    
    return logger


class TestLogger:
    def __init__(self, name: str):
        self.logger = get_logger(name)
        self.scenario_name = None

    def set_scenario(self, scenario_name: str) -> None:
        self.scenario_name = scenario_name

    def step(self, step_text: str) -> None:
        prefix = f"[{self.scenario_name}] " if self.scenario_name else ""
        self.logger.info(f"{prefix}STEP: {step_text}")

    def info(self, message: str) -> None:
        self.logger.info(message)

    def error(self, message: str) -> None:
        self.logger.error(message)

    def warning(self, message: str) -> None:
        self.logger.warning(message)

    def debug(self, message: str) -> None:
        self.logger.debug(message)
