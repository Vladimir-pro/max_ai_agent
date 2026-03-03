"""MaxBot - A Python package for creating bots for Max messenger"""

__version__ = '0.1.0'
__author__ = 'Your Name'

from .core.bot import MaxBot
from .api.client import MaxClient

__all__ = ['MaxBot', 'MaxClient']