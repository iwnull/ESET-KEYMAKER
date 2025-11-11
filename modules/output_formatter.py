"""
Enhanced Output Formatter
Provides beautiful, formatted output for console display
"""
import colorama
from colorama import Fore, Back, Style
from typing import Optional
from datetime import datetime

colorama.init(autoreset=True)

class OutputFormatter:
    """Enhanced output formatter with beautiful formatting"""
    
    # Color schemes
    COLORS = {
        'success': Fore.GREEN,
        'error': Fore.RED,
        'warning': Fore.YELLOW,
        'info': Fore.CYAN,
        'debug': Fore.LIGHTBLACK_EX,
        'header': Fore.LIGHTMAGENTA_EX,
        'highlight': Fore.LIGHTYELLOW_EX,
        'reset': Style.RESET_ALL
    }
    
    # Box drawing characters
    BOX = {
        'single': {
            'top_left': '┌',
            'top_right': '┐',
            'bottom_left': '└',
            'bottom_right': '┘',
            'horizontal': '─',
            'vertical': '│',
            'cross': '┼',
            't_left': '├',
            't_right': '┤',
            't_top': '┬',
            't_bottom': '┴'
        },
        'double': {
            'top_left': '╔',
            'top_right': '╗',
            'bottom_left': '╚',
            'bottom_right': '╝',
            'horizontal': '═',
            'vertical': '║',
            'cross': '╬',
            't_left': '╠',
            't_right': '╣',
            't_top': '╦',
            't_bottom': '╩'
        }
    }
    
    @staticmethod
    def format_success(message: str) -> str:
        """Format success message"""
        return f"{OutputFormatter.COLORS['success']}✓{OutputFormatter.COLORS['reset']} {OutputFormatter.COLORS['success']}{message}{OutputFormatter.COLORS['reset']}"
    
    @staticmethod
    def format_error(message: str) -> str:
        """Format error message"""
        return f"{OutputFormatter.COLORS['error']}✗{OutputFormatter.COLORS['reset']} {OutputFormatter.COLORS['error']}{message}{OutputFormatter.COLORS['reset']}"
    
    @staticmethod
    def format_warning(message: str) -> str:
        """Format warning message"""
        return f"{OutputFormatter.COLORS['warning']}⚠{OutputFormatter.COLORS['reset']} {OutputFormatter.COLORS['warning']}{message}{OutputFormatter.COLORS['reset']}"
    
    @staticmethod
    def format_info(message: str) -> str:
        """Format info message"""
        return f"{OutputFormatter.COLORS['info']}ℹ{OutputFormatter.COLORS['reset']} {OutputFormatter.COLORS['info']}{message}{OutputFormatter.COLORS['reset']}"
    
    @staticmethod
    def format_header(title: str, width: int = 60, style: str = 'double') -> str:
        """Format section header"""
        box = OutputFormatter.BOX[style]
        border = box['horizontal'] * (width - 2)
        return f"\n{box['top_left']}{border}{box['top_right']}\n{box['vertical']} {OutputFormatter.COLORS['header']}{title.center(width - 4)}{OutputFormatter.COLORS['reset']} {box['vertical']}\n{box['bottom_left']}{border}{box['bottom_right']}"
    
    @staticmethod
    def format_box(content: list, title: Optional[str] = None, width: int = 60, style: str = 'single') -> str:
        """Format content in a box"""
        box = OutputFormatter.BOX[style]
        lines = []
        
        if title:
            border = box['horizontal'] * (width - 2)
            lines.append(f"{box['top_left']}{border}{box['top_right']}")
            lines.append(f"{box['vertical']} {OutputFormatter.COLORS['header']}{title.center(width - 4)}{OutputFormatter.COLORS['reset']} {box['vertical']}")
            lines.append(f"{box['t_left']}{border}{box['t_right']}")
        else:
            border = box['horizontal'] * (width - 2)
            lines.append(f"{box['top_left']}{border}{box['top_right']}")
        
        for item in content:
            if isinstance(item, tuple):
                key, value = item
                padding = width - len(key) - len(str(value)) - 5
                lines.append(f"{box['vertical']} {OutputFormatter.COLORS['highlight']}{key}{OutputFormatter.COLORS['reset']}:{' ' * padding}{value} {box['vertical']}")
            else:
                padding = width - len(str(item)) - 4
                lines.append(f"{box['vertical']} {item}{' ' * padding}{box['vertical']}")
        
        border = box['horizontal'] * (width - 2)
        lines.append(f"{box['bottom_left']}{border}{box['bottom_right']}")
        
        return '\n'.join(lines)
    
    @staticmethod
    def format_key_value(key: str, value: str, separator: str = ':') -> str:
        """Format key-value pair"""
        return f"{OutputFormatter.COLORS['highlight']}{key}{OutputFormatter.COLORS['reset']} {separator} {OutputFormatter.COLORS['info']}{value}{OutputFormatter.COLORS['reset']}"
    
    @staticmethod
    def format_separator(char: str = '─', length: int = 60) -> str:
        """Format separator line"""
        return f"{OutputFormatter.COLORS['debug']}{char * length}{OutputFormatter.COLORS['reset']}"
    
    @staticmethod
    def format_timestamp() -> str:
        """Format current timestamp"""
        return datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    @staticmethod
    def format_progress(current: int, total: int, prefix: str = '') -> str:
        """Format progress indicator"""
        percentage = int((current / total) * 100) if total > 0 else 0
        bar_length = 30
        filled = int(bar_length * current / total) if total > 0 else 0
        bar = '█' * filled + '░' * (bar_length - filled)
        return f"{prefix}[{OutputFormatter.COLORS['success']}{bar}{OutputFormatter.COLORS['reset']}] {percentage}% ({current}/{total})"

