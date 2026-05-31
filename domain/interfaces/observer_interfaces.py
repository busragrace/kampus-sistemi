"""
Observer Pattern Interface'leri
---------------------------------
IObserver  : Bildirim almak isteyen her nesne bu arayüzü uygular.
IObservable: Duyuru yayımlayan her nesne bu arayüzü uygular.

Neden interface? Somut sınıflar birbirine bağımlı olmasın diye.
Öğrenci de öğretmen de IObserver'dır; publisher kimi dinlediğini bilmez.
"""

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from domain.models.announcement import Announcement


class IObserver(ABC):
    """Gözlemci arayüzü — her abone bu metodu uygulamak zorunda."""

    @abstractmethod
    def update(self, announcement: "Announcement") -> None:
        """Yeni duyuru geldiğinde çağrılır."""
        ...


class IObservable(ABC):
    """Gözlemlenebilir arayüz — yayımcı sınıfın sözleşmesi."""

    @abstractmethod
    def subscribe(self, observer: IObserver) -> None:
        """Gözlemci ekle."""
        ...

    @abstractmethod
    def unsubscribe(self, observer: IObserver) -> None:
        """Gözlemciyi çıkar."""
        ...

    @abstractmethod
    def notify_all(self, announcement: "Announcement") -> None:
        """Tüm aboneleri bilgilendir."""
        ...
