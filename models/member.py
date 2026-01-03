from dataclasses import dataclass, field
from datetime import datetime
from typing import List
import uuid

@dataclass
class Member:
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    name: str = ""
    email: str = ""
    phone: str = ""
    registration_date: datetime = field(default_factory=datetime.now)
    borrowed_book_ids: List[str] = field(default_factory=list)
    
    def can_borrow(self) -> bool:
        return len(self.borrowed_book_ids) < 5
    
    def __str__(self) -> str:
        return f"{self.name} ({self.email}) - Позичено книг: {len(self.borrowed_book_ids)}"