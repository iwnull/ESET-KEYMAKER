"""
Configuration Management Module
Provides centralized configuration management with flexibility
"""
import json
import pathlib
import sys
from typing import Dict, Any, Optional

class ConfigManager:
    """Centralized configuration manager with enhanced flexibility"""
    
    def __init__(self, config_path: Optional[pathlib.Path] = None):
        self.config_path = config_path or pathlib.Path(__file__).parent.parent / 'eset-keymaker-config.json'
        self.config = {}
        self.load()
    
    def load(self) -> Dict[str, Any]:
        """Load configuration from file"""
        if self.config_path.exists():
            try:
                with open(self.config_path, 'r', encoding='utf-8') as f:
                    self.config = json.load(f)
            except (json.JSONDecodeError, IOError) as e:
                self.config = {}
        return self.config
    
    def save(self, config: Optional[Dict[str, Any]] = None) -> bool:
        """Save configuration to file"""
        if config:
            self.config.update(config)
        try:
            with open(self.config_path, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=4, ensure_ascii=False)
            return True
        except IOError:
            return False
    
    def get(self, key: str, default: Any = None) -> Any:
        """Get configuration value"""
        return self.config.get(key, default)
    
    def set(self, key: str, value: Any) -> None:
        """Set configuration value"""
        self.config[key] = value
    
    def has(self, key: str) -> bool:
        """Check if configuration key exists"""
        return key in self.config
    
    def remove(self, key: str) -> bool:
        """Remove configuration key"""
        if key in self.config:
            del self.config[key]
            return True
        return False
    
    def clear(self) -> None:
        """Clear all configuration"""
        self.config = {}
    
    def get_all(self) -> Dict[str, Any]:
        """Get all configuration"""
        return self.config.copy()

