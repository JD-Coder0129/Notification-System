from abc import ABC, abstractmethod

class Notification(ABC):
    def __init__(self, message: str):
        self.message = message

    @abstractmethod
    def send(self, recipient: str) -> None:
        pass

class EmailNotification(Notification):
    def send(self, recipient: str) -> None:
        print(f"Sending Email to {recipient}: {self.message}")

class SMSNotification(Notification):
    def send(self, recipient: str) -> None:
        print(f"Sending SMS to {recipient}: {self.message}")

class WhatsappNotification(Notification):
    def send(self, recipient: str) -> None:
        print(f"Sending WhatsApp message to {recipient}: {self.message}")

class PushNotification(Notification):
    def send(self, recipient: str) -> None:
        print(f"Sending push notification to device {recipient}: {self.message}")

class UrgentNotification(Notification):
    def __init__(self, message: str):
        super().__init__(message)
        self.channels = [
            EmailNotification(message),
            SMSNotification(message),
            WhatsappNotification(message),
            PushNotification(message)
        ]

    def send(self, recipient: str) -> None:
        print(f"\n🚨 Sending URGENT notification to {recipient} through all channels:")
        for channel in self.channels:
            channel.send(recipient)
        print("✅ Urgent notification sent successfully!\n")

def main() -> None:
    recipients = [
        "abc@gmail.com",
        "9999999999",
        "9876543210",
        "1234567890"
    ]

    notifications = [
        EmailNotification("This is an email message."),
        SMSNotification("This is an SMS message."),
        WhatsappNotification("This is a WhatsApp message."),
        PushNotification("This is a push notification message."),
        UrgentNotification("This is an urgent notification!")
    ]

    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("\n---------📨 Normal Notifications---------")
    for recipient, notification in zip(recipients, notifications):
        notification.send(recipient)
    print("\n------------------------------------------")

    print("\n---------🚨 Urgent Notification---------")
    notifications[-1].send("all")
    print("----------------------------------------")
    print("\n~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

if __name__ == "__main__":
    main()
