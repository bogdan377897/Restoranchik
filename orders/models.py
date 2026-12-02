from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class TableReservation(models.Model):
    STATUS_PENDING = "pending"
    STATUS_CONFIRMED = "confirmed"
    STATUS_CANCELLED = "cancelled"

    STATUS_CHOICES = [
        (STATUS_PENDING, "Ожидает подтверждения"),
        (STATUS_CONFIRMED, "Подтверждено"),
        (STATUS_CANCELLED, "Отменено"),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        related_name="reservations",
        blank=True,
        null=True,
        verbose_name="Пользователь",
    )
    guest_name = models.CharField("Имя гостя", max_length=120)
    guest_phone = models.CharField("Телефон", max_length=30)
    guest_email = models.EmailField("Email", blank=True)
    reservation_date = models.DateField("Дата визита")
    reservation_time = models.TimeField("Время визита")
    guests_count = models.PositiveSmallIntegerField(
        "Количество гостей",
        default=2,
        validators=[MinValueValidator(1), MaxValueValidator(20)],
    )
    comment = models.TextField("Пожелания", blank=True)
    status = models.CharField(
        "Статус",
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_PENDING,
    )
    created_at = models.DateTimeField("Создано", auto_now_add=True)

    class Meta:
        verbose_name = "Бронь столика"
        verbose_name_plural = "Брони столиков"
        ordering = ["-reservation_date", "-reservation_time"]

    def __str__(self):
        return f"{self.guest_name} — {self.reservation_date} {self.reservation_time} ({self.guests_count} чел.)"