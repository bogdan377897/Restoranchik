from django.shortcuts import get_object_or_404, render
from .models import Category, Dish


def home_view(request):
    categories = Category.objects.filter(is_active=True)
    featured_dishes = Dish.objects.filter(is_available=True).select_related("category")[:6]
    return render(
        request,
        "menu/home.html",
        {
            "categories": categories,
            "featured_dishes": featured_dishes,
        },
    )


def menu_list(request):
    categories = Category.objects.filter(is_active=True)
    selected_category_slug = request.GET.get("category")

    dishes = Dish.objects.filter(is_available=True).select_related("category")
    selected_category = None

    if selected_category_slug:
        selected_category = get_object_or_404(
            Category, slug=selected_category_slug, is_active=True
        )
        dishes = dishes.filter(category=selected_category)

    context = {
        "categories": categories,
        "dishes": dishes,
        "selected_category": selected_category,
    }
    return render(request, "menu/menu_list.html", context)