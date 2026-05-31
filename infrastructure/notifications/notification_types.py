"""
Somut Bildirim Kanalları
-------------------------
Her sınıf INotification'ı uygular.
Gerçek servis bağlantısı yok; konsola çıktı verilir (ödev şartı).

NotificationFactory bu sınıfları isme göre üretir.
"""

from domain.interfaces.factory_interfaces import INotification, NotificationChannel


class EmailNotification(INotification):
    """E-posta kanalı simülasyonu."""

    @property
    def channel(self) -> NotificationChannel:
        return NotificationChannel.EMAIL

    def send(self, recipient: str, message: str) -> None:
        print(f"  📧  [E-POSTA] → {recipient}")
        print(f"       Konu : Kampüs Duyurusu")
        print(f"       Mesaj: {message}")


class SMSNotification(INotification):
    """SMS kanalı simülasyonu."""

    @property
    def channel(self) -> NotificationChannel:
        return NotificationChannel.SMS

    def send(self, recipient: str, message: str) -> None:
        # SMS için mesajı 160 karakterle sınırlıyoruz (gerçekçi kural)
        short_msg = message[:157] + "..." if len(message) > 160 else message
        print(f"  📱  [SMS] → {recipient}")
        print(f"       Mesaj: {short_msg}")


class PushNotification(INotification):
    """Mobil push bildirim simülasyonu."""

    @property
    def channel(self) -> NotificationChannel:
        return NotificationChannel.PUSH

    def send(self, recipient: str, message: str) -> None:
        print(f"  🔔  [MOBİL BİLDİRİM] → {recipient}")
        print(f"       Başlık: Yeni Kampüs Duyurusu")
        print(f"       İçerik: {message[:80]}{'...' if len(message) > 80 else ''}")
