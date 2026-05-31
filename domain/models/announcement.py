"""
Somut Duyuru Sınıfları
-----------------------
Her sınıf IAnnouncement'ı miras alır ve kendi announcement_type'ını döndürür.
AnnouncementFactory bu sınıfları bir anahtar kelimeye göre üretir;
çağıran kod somut sınıf adını bilmek zorunda değildir.
"""

from domain.interfaces.factory_interfaces import IAnnouncement, AnnouncementType


class ExamAnnouncement(IAnnouncement):
    """Sınav tarihi, salonu ve kapsamına dair duyuru."""

    def __init__(self, title: str, content: str, author: str,
                 exam_date: str = "", location: str = ""):
        super().__init__(title, content, author)
        self.exam_date = exam_date
        self.location = location

    @property
    def announcement_type(self) -> AnnouncementType:
        return AnnouncementType.EXAM

    def __str__(self) -> str:
        base = super().__str__()
        return f"{base}\n  Sınav Tarihi: {self.exam_date} — Yer: {self.location}"


class EventAnnouncement(IAnnouncement):
    """Seminer, konser, kulüp etkinliği vb."""

    def __init__(self, title: str, content: str, author: str,
                 event_date: str = "", venue: str = ""):
        super().__init__(title, content, author)
        self.event_date = event_date
        self.venue = venue

    @property
    def announcement_type(self) -> AnnouncementType:
        return AnnouncementType.EVENT

    def __str__(self) -> str:
        base = super().__str__()
        return f"{base}\n  Etkinlik: {self.event_date} — Mekan: {self.venue}"


class FoodMenuAnnouncement(IAnnouncement):
    """Yemekhane günlük/haftalık menü duyurusu."""

    def __init__(self, title: str, content: str, author: str,
                 menu_date: str = ""):
        super().__init__(title, content, author)
        self.menu_date = menu_date

    @property
    def announcement_type(self) -> AnnouncementType:
        return AnnouncementType.FOOD_MENU


class LibraryAnnouncement(IAnnouncement):
    """Kütüphane çalışma saati veya hizmet değişikliği."""

    def __init__(self, title: str, content: str, author: str,
                 effective_date: str = ""):
        super().__init__(title, content, author)
        self.effective_date = effective_date

    @property
    def announcement_type(self) -> AnnouncementType:
        return AnnouncementType.LIBRARY
