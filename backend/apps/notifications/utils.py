from .models import Notification


def send_notification(user, notification_type, title, content):
    notification = Notification.objects.create(
        user=user,
        title=title,
        content=content,
        type=notification_type
    )
    return notification


def send_bulk_notifications(users, notification_type, title, content):
    notifications = []
    for user in users:
        notifications.append(Notification(
            user=user,
            title=title,
            content=content,
            type=notification_type
        ))
    Notification.objects.bulk_create(notifications)
    return len(notifications)
