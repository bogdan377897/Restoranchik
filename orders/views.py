from datetime import date
from django.shortcuts import redirect, render
from .forms import TableReservationForm


def reserve_table(request):
    if request.method == "POST":
        form = TableReservationForm(request.POST)
        if form.is_valid():
            reservation = form.save(commit=False)
            if request.user.is_authenticated:
                reservation.user = request.user
            reservation.save()
            return render(
                request,
                "orders/reservation_success.html",
                {"reservation": reservation},
            )
    else:
        initial = {"reservation_date": date.today().isoformat(), "guests_count": 2}
        if request.user.is_authenticated:
            initial["guest_name"] = request.user.get_full_name() or request.user.username
            initial["guest_email"] = request.user.email
        form = TableReservationForm(initial=initial)

    return render(request, "orders/reserve_table.html", {"form": form})