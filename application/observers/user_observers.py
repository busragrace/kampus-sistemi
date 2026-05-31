"""
Observer Sınıfları — Observer Pattern'in Somut Uygulaması
----------------------------------------------------------
StudentObserver : Öğrenci adına duyuruları alır, ilgili kanalla bildirir.
TeacherObserver : Öğretmen adına duyuruları alır.

Her observer kendi update() metodunu uygular.
AnnouncementPublisher, bunların somut tipini BILMEZ;
sadece IObserver arayüzünü kullanır. Bu bağımlılığı azaltır.
"""

from domain.interfaces.observer_interfaces import IObserver
from domain.interfaces.factory_interfaces import IAnnouncement, AnnouncementType
from domain.models.user import Student, Teacher
from infrastructure.factories.announcement_factory import NotificationFactory
from infrastructure.singletons.logger import Logger


class StudentObserver(IObserver):
    """
    Öğrenci gözlemcisi.
    Sadece SINAV ve ETKİNLİK duyurularına tepki verir.
    """

    # Öğrencinin ilgilendiği duyuru tipleri
    INTERESTED_TYPES = {AnnouncementType.EXAM, AnnouncementType.EVENT}

    def __init__(self, student: Student):
        self._student = student
        self._logger = Logger()

    def update(self, announcement: IAnnouncement) -> None:
        # Filtre: ilgilenilen tip değilse sessizce geç
        if announcement.announcement_type not in self.INTERESTED_TYPES:
            self._logger.debug(
                f"[Öğrenci:{self._student.name}] "
                f"{announcement.announcement_type.value} duyurusu atlandı."
            )
            return

        self._logger.info(
            f"Öğrenci '{self._student.name}' için bildirim gönderiliyor..."
        )

        # Tercih edilen kanallardan bildirim gönder
        for channel in self._student.preferred_channels:
            try:
                notif = NotificationFactory.create(channel)
                recipient = (
                    self._student.phone
                    if channel == "sms"
                    else self._student.email
                )
                notif.send(
                    recipient=recipient,
                    message=f"{announcement.title}: {announcement.content}"
                )
            except ValueError as e:
                self._logger.warning(str(e))

    def __str__(self) -> str:
        return f"StudentObserver({self._student.name})"


class TeacherObserver(IObserver):
    """
    Öğretmen gözlemcisi.
    TÜM duyuru tiplerine tepki verir.
    """

    def __init__(self, teacher: Teacher):
        self._teacher = teacher
        self._logger = Logger()

    def update(self, announcement: IAnnouncement) -> None:
        self._logger.info(
            f"Öğretmen '{self._teacher.name}' için bildirim gönderiliyor..."
        )

        for channel in self._teacher.preferred_channels:
            try:
                notif = NotificationFactory.create(channel)
                recipient = (
                    self._teacher.phone
                    if channel == "sms"
                    else self._teacher.email
                )
                notif.send(
                    recipient=recipient,
                    message=f"[{announcement.announcement_type.value}] "
                            f"{announcement.title}: {announcement.content}"
                )
            except ValueError as e:
                self._logger.warning(str(e))

    def __str__(self) -> str:
        return f"TeacherObserver({self._teacher.name})"
