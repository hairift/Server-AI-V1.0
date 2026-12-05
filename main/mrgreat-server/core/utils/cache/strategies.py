"""
CacheData
"""

import time
from enum import Enum
from typing import Any, Optional
from dataclasses import dataclass


class CacheStrategy(Enum):
    """Cache"""

    TTL = "ttl"  # Waktu
    LRU = "lru"  # 
    FIXED_SIZE = "fixed_size"  # 
    TTL_LRU = "ttl_lru"  # TTL + LRU


@dataclass
class CacheEntry:
    """CacheData"""

    value: Any
    timestamp: float
    ttl: Optional[float] = None  # Waktu()
    access_count: int = 0
    last_access: float = None

    def __post_init__(self):
        if self.last_access is None:
            self.last_access = self.timestamp

    def is_expired(self) -> bool:
        """"""
        if self.ttl is None:
            return False
        return time.time() - self.timestamp > self.ttl

    def touch(self):
        """PerbaruiWaktu"""
        self.last_access = time.time()
        self.access_count += 1
