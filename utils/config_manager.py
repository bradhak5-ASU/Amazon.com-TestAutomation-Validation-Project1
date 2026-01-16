import os
import yaml
from typing import Any, Dict, Optional


class ConfigManager:
    _instance: Optional['ConfigManager'] = None
    _config: Dict[str, Any] = {}

    def __new__(cls) -> 'ConfigManager':
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._load_config()
        return cls._instance

    def _load_config(self) -> None:
        current_dir = os.path.dirname(os.path.abspath(__file__))
        project_root = os.path.dirname(current_dir)
        config_path = os.path.join(project_root, 'config', 'config.yaml')
        
        if not os.path.exists(config_path):
            raise FileNotFoundError(f"Configuration file not found: {config_path}")
        
        with open(config_path, 'r') as config_file:
            self._config = yaml.safe_load(config_file)

    def get(self, key: str, default: Any = None) -> Any:
        keys = key.split('.')
        value = self._config
        
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default
        return value

    def get_base_url(self) -> str:
        return self.get('environment.base_url', 'https://www.amazon.com')

    def get_environment_name(self) -> str:
        return self.get('environment.name', 'production')

    def get_browser_name(self) -> str:
        return os.environ.get('BROWSER', self.get('browser.name', 'chrome')).lower()

    def is_headless(self) -> bool:
        env_headless = os.environ.get('HEADLESS', '').lower()
        if env_headless:
            return env_headless == 'true'
        return self.get('browser.headless', False)

    def get_window_size(self) -> str:
        return self.get('browser.window_size', 'maximize')

    def get_default_timeout(self) -> int:
        return self.get('timeouts.default', 10)

    def get_short_timeout(self) -> int:
        return self.get('timeouts.short', 5)

    def get_long_timeout(self) -> int:
        return self.get('timeouts.long', 30)

    def get_page_load_timeout(self) -> int:
        return self.get('timeouts.page_load', 30)

    def get_screenshot_directory(self) -> str:
        return self.get('reports.screenshot_dir', 'reports/screenshots')

    def get_log_directory(self) -> str:
        return self.get('reports.log_dir', 'reports/logs')
