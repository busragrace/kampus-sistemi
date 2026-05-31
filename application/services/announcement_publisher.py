"""
AnnouncementPublisher — Yayımcı Servisi
-----------------------------------------
IObservable arayüzünü uygular: subscribe / unsubscribe / notify_all.
publish() metodu hem Factory'yi hem de Observer zincirini tetikler.

Akış:
  1. publish() çağrılır → AnnouncementFactory duyuruyu üretir
  2. Duyuru yayımlanır  → notify_all() tüm abonelere iletir
  3. Her abone kendi update() metodunda NotificationFactory'yi kullanır
"""

from domain.interfaces.observer_interfaces import IObserver, IObservable
from domain.interfaces.factory_interfaces import IAnnouncement
from infrastructure.factories.announcement_factory import AnnouncementFactory
from infrastructure.singletons.logger import Logger


class AnnouncementPublisher(IObservable):
    """
    Kampüs duyuru yayımcısı.

    Kullanım:
        publisher = AnnouncementPublisher()
        publisher.subscribe(student_observer)
        publisher.publish("exam", title="Vize", content="...", author="Admin")
    """

    def __init__(self):
        self._observers: list[IObserver] = []
        self._history: list[IAnnouncement] = []   # Yayımlanan duyuru geçmişi
        self._logger = Logger()

    # ---- IObservable implementasyonu ----

    def subscribe(self, observer: IObserver) -> None:
        if observer not in self._observers:
            self._observers.append(observer)
            self._logger.info(f"Abone eklendi: {observer}")

    def unsubscribe(self, observer: IObserver) -> None:
        if observer in self._observers:
            self._observers.remove(observer)
            self._logger.info(f"Abone çıkarıldı: {observer}")

    def notify_all(self, announcement: IAnnouncement) -> None:
        self._logger.info(
            f"Bildirim gönderiliyor → {len(self._observers)} abone"
        )
        for observer in self._observers:
            observer.update(announcement)

    # ---- İş Mantığı ----

    def publish(self, announcement_type: str, **kwargs) -> IAnnouncement:
        """
        Yeni duyuru oluştur ve yayımla.

        1. Factory ile duyuru nesnesini üret.
        2. Geçmişe ekle.
        3. Tüm aboneleri bilgilendir.
        """
        self._logger.info(
            f"Yeni duyuru oluşturuluyor — Tip: {announcement_type.upper()}"
        )

        # Factory Pattern devrede — somut sınıfı doğrudan çağırmıyoruz
        announcement = AnnouncementFactory.create(announcement_type, **kwargs)
        self._history.append(announcement)

        self._logger.info(f"Duyuru yayımlandı: '{announcement.title}'")
        self.notify_all(announcement)

        return announcement

    @property
    def subscriber_count(self) -> int:
        return len(self._observers)

    @property
    def history(self) -> list[IAnnouncement]:
        return list(self._history)
