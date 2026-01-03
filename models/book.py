from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional
import uuid

@dataclass
class Book:
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    title: str = ""
    author: str = ""
    isbn: str = ""
    year: int = 0
    genre: str = ""
    is_available: bool = True
    borrowed_by: Optional[str] = None
    borrowed_date: Optional[datetime] = None
    due_date: Optional[datetime] = None
    
    def __str__(self) -> str:
        status = "Доступна" if self.is_available else f"Позичена (ID читача: {self.borrowed_by})"
        return f"{self.title} - {self.author} ({self.year}) [{status}]"