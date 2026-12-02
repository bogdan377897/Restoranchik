from datetime import date
from django import forms
from .models import TableReservation


class TableReservationForm(forms.ModelForm):
    TIME_SLOTS = [
        ("12:00", "12:00"),
        ("13:00", "13:00"),
        ("14:00", "14:00"),
        ("15:00", "15:00"),
        ("16:00", "16:00"),
        ("17:00", "17:00"),
        ("18:00", "18:00"),
        ("19:00", "19:00"),
        ("20:00", "20:00"),
        ("21:00", "21:00"),
    ]

    reservation_time = forms.ChoiceField(
        label="Время визита",
        choices=TIME_SLOTS,
        widget=forms.RadioSelect,
    )

    class Meta:
        model = TableReservation
        fields = [
            "reservation_date",
            "guests_count",
            "reservation_time",
            "guest_name",
            "guest_phone",
            "guest_email",
            "comment",
        ]
        widgets = {
            "reservation_date": forms.DateInput(
                attrs={
                    "type": "date",
                    "class": "form-control form-control-lg",
                    "min": date.today().isoformat(),
                }
            ),
            "guests_count": forms.NumberInput(
                attrs={
                    "class": "form-control form-control-lg text-center border-0",
                    "min": 1,
                    "max": 20,
                    "readonly": True,
                }
            ),
            "guest_name": forms.TextInput(
                attrs={
                    "class": "form-control form-control-lg",
                    "placeholder": "Ваше имя",
                }
            ),
            "guest_phone": forms.TextInput(
                attrs={
                    "class": "form-control form-control-lg",
                    "placeholder": "+380...",
                }
            ),
            "guest_email": forms.EmailInput(
                attrs={
                    "class": "form-control form-control-lg",
                    "placeholder": "name@example.com (необязательно)",
                }
            ),
            "comment": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 2,
                    "placeholder": "Пожелания по столику или аллергиям (необязательно)",
                }
            ),
        }