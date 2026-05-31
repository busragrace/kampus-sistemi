"""
Kullanıcı Modelleri
--------------------
User     : Ortak özellikler (id, ad, bildirim tercihleri).
Student  : Sadece sınav + etkinlik duyurularıyla ilgilenir.
Teacher  : Tüm duyurularla ilgilenir.
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import List


class UserRole(Enum):
    STUDENT = "Öğrenci"
    TEACHER = "Öğretmen"


@dataclass
class User:
    user_id: str
    name: str
    email: str
    phone: str
    role: UserRole
    # Hangi kanallardan bildirim almak istediği
    preferred_channels: List[str] = field(default_factory=lambda: ["email"])

    def __str__(self) -> str:
        return f"{self.role.value}: {self.name} <{self.email}>"


@dataclass
class Student(User):
    student_number: str = ""
    department: str = ""
    role: UserRole = field(default=UserRole.STUDENT, init=False)

    def __post_init__(self):
        self.role = UserRole.STUDENT


@dataclass
class Teacher(User):
    title: str = "Dr."
    department: str = ""
    role: UserRole = field(default=UserRole.TEACHER, init=False)

    def __post_init__(self):
        self.role = UserRole.TEACHER
