"""Typed Grailed client for the Crawlora hosted API."""

from .platform import GrailedClient, AsyncGrailedClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = GrailedClient
AsyncClient = AsyncGrailedClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Grailed'
PLATFORM = 'grailed'
CONTRACT_REVISION = 'sha256:b3c636cf9040c6f29797a12677e82b15f1806137e2859c5443573bb74f17bdaa'

__all__ = [
    "GrailedClient", "AsyncGrailedClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
