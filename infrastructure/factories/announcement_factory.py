"""
Factory Pattern — AnnouncementFactory & NotificationFactory
------------------------------------------------------------
Neden Factory?
  Nesne oluşturma mantığı TEK bir yerde olsun.
  Yeni duyuru/bildirim tipi eklemek için sadece bu dosyayı değiştirirsin;
  geri kalan hiçbir kod değişmez (Açık/Kapalı Prensibi — Open/Closed Principle).

AnnouncementFactory : duyuru tip adına göre somut duyuru nesnesi üretir.
NotificationFactory : kanal adına göre somut bildirim nesnesi üretir.
"""

from typing import Any
from domain.interfaces.factory_interfaces import IAnnouncement, INotification
from domain.models.announcement import (
    ExamAnnouncement,
    EventAnnouncement,
    FoodMenuAnnouncement,
    LibraryAnnouncement,
)
from infrastructure.notifications.notification_types import (
    EmailNotification,
    SMSNotification,
    PushNotification,
)


class AnnouncementFactory:
    """
    Duyuru Fabrikası.

    Kullanım:
        duyuru = AnnouncementFactory.create(
            "exam",
            title="Vize Tarihi Değişti",
            content="BİL3204 vizesi ertelendi.",
            author="Admin",
            exam_date="15.06.2025",
            location="D-102"
        )
    """

    # Desteklenen tipler — yeni tip eklemek için sadece buraya ekle
    _registry: dict[str, type] = {
        "exam":      ExamAnnouncement,
        "event":     EventAnnouncement,
        "food_menu": FoodMenuAnnouncement,
        "library":   LibraryAnnouncement,
    }

    @classmethod
    def create(cls, announcement_type: str, **kwargs: Any) -> IAnnouncement:
        """
        Tip adına göre duyuru nesnesi üretir.

        Args:
            announcement_type: "exam" | "event" | "food_menu" | "library"
            **kwargs: Somut sınıfın __init__ parametreleri
        Raises:
            ValueError: Bilinmeyen tip girilirse
        """
        key = announcement_type.lower()
        if key not in cls._registry:
            supported = list(cls._registry.keys())
            raise ValueError(
                f"Bilinmeyen duyuru tipi: '{announcement_type}'. "
                f"Desteklenenler: {supported}"
            )
        return cls._registry[key](**kwargs)

    @classmethod
    def supported_types(cls) -> list[str]:
        return list(cls._registry.keys())


class NotificationFactory:
    """
    Bildirim Fabrikası.

    Kullanım:
        notif = NotificationFactory.create("email")
        notif.send("ali@uni.edu.tr", "Yeni duyuru var!")
    """

    _registry: dict[str, type] = {
        "email": EmailNotification,
        "sms":   SMSNotification,
        "push":  PushNotification,
    }

    @classmethod
    def create(cls, channel: str) -> INotification:
        """
        Kanal adına göre bildirim nesnesi üretir.

        Args:
            channel: "email" | "sms" | "push"
        Raises:
            ValueError: Bilinmeyen kanal girilirse
        """
        key = channel.lower()
        if key not in cls._registry:
            supported = list(cls._registry.keys())
            raise ValueError(
                f"Bilinmeyen bildirim kanalı: '{channel}'. "
                f"Desteklenenler: {supported}"
            )
        return cls._registry[key]()

    @classmethod
    def supported_channels(cls) -> list[str]:
        return list(cls._registry.keys())
