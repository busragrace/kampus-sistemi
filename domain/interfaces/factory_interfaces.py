"""
Factory Pattern için Soyut (Abstract) Sınıflar
------------------------------------------------
IAnnouncement : Tüm duyuru tiplerinin ortak arayüzü.
INotification : Tüm bildirim kanallarının ortak arayüzü.

Factory, somut tipleri (ExamAnnouncement, EmailNotification vb.)
bu arayüzler arkasında üretir. Kullanan kod sadece IAnnouncement
ve INotification'ı bilir; somut tipi bilmez.
"""

from abc import ABC, abstractmethod
from datetime import datetime
from enum import Enum


class AnnouncementType(Enum):
    EXAM = "Sınav"
    EVENT = "Etkinlik"
    FOOD_MENU = "Yemekhane Menüsü"
    LIBRARY = "Kütüphane"


class NotificationChannel(Enum):
    EMAIL = "E-posta"
    SMS = "SMS"
    PUSH = "Mobil Bildirim"


class IAnnouncement(ABC):
    """Soyut duyuru — tüm duyuru tipleri bunu miras alır."""

    def __init__(self, title: str, content: str, author: str):
        self.title = title
        self.content = content
        self.author = author
        self.created_at: datetime = datetime.now()

    @property
    @abstractmethod
    def announcement_type(self) -> AnnouncementType:
        """Alt sınıf kendi tipini döndürür."""
        ...

    def __str__(self) -> str:
        return (
            f"[{self.announcement_type.value.upper()}] {self.title}\n"
            f"  Yazar : {self.author}\n"
            f"  İçerik: {self.content}\n"
            f"  Tarih : {self.created_at.strftime('%d.%m.%Y %H:%M')}"
        )


class INotification(ABC):
    """Soyut bildirim — tüm bildirim kanalları bunu miras alır."""

    @property
    @abstractmethod
    def channel(self) -> NotificationChannel:
        ...

    @abstractmethod
    def send(self, recipient: str, message: str) -> None:
        """Bildirimi gönder (konsola yaz)."""
        ...
