from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.views.decorators.csrf import ensure_csrf_cookie

from .models import (
    Dish,
    Chef,
    CartItem,
    Order,
    OrderItem,
    Favorite,
    Review,
)

from .forms import (
    ContactForm,
    RegisterForm,
    LoginForm,
    ReviewForm,
    DishForm,
)


# ============================================================
# HOME
# ============================================================

def home(request):

    dishes = (
        Dish.objects
        .filter(availability=True)
        .select_related("chef", "category")
        .order_by("-created_at")[:3]
    )

    return render(
        request,
        "home.html",
        {
            "dishes": dishes,
        }
    )


# ============================================================
# DISCOVER
# ============================================================

def discover(request):

    dishes = (
        Dish.objects
        .filter(availability=True)
        .select_related("chef", "category")
        .prefetch_related("review_set__customer")
        .order_by("-created_at")
    )

    return render(
        request,
        "discover.html",
        {
            "dishes": dishes,
        }
    )


# ============================================================
# CHEFS
# ============================================================

def chefs(request):

    chefs_list = Chef.objects.all().order_by("name")

    return render(
        request,
        "chefs.html",
        {
            "chefs": chefs_list,
        }
    )


# ============================================================
# CHEF PROFILE
# ============================================================

def chef_profile(request, chef_id):

    chef = get_object_or_404(
        Chef,
        id=chef_id
    )

    dishes = (
        Dish.objects
        .filter(chef=chef)
        .select_related("category")
        .order_by("-created_at")
    )

    return render(
        request,
        "chef_profile.html",
        {
            "chef": chef,
            "dishes": dishes,
        }
    )


# ============================================================
# CHEF DASHBOARD
# ============================================================

@login_required(login_url="login")
def chef_dashboard(request):

    dishes = (
        Dish.objects
        .all()
        .select_related("chef", "category")
        .order_by("-created_at")
    )

    return render(
        request,
        "chef_dashboard.html",
        {
            "dishes": dishes,
        }
    )


# ============================================================
# ADD DISH
# ============================================================

@login_required(login_url="login")
def add_dish(request):

    if request.method == "POST":

        form = DishForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            form.save()

            return redirect(
                "chef_dashboard"
            )

    else:

        form = DishForm()

    return render(
        request,
        "add_dish.html",
        {
            "form": form,
        }
    )


# ============================================================
# EDIT DISH
# ============================================================

@login_required(login_url="login")
def edit_dish(request, dish_id):

    dish = get_object_or_404(
        Dish,
        id=dish_id
    )

    if request.method == "POST":

        form = DishForm(
            request.POST,
            request.FILES,
            instance=dish
        )

        if form.is_valid():

            form.save()

            return redirect(
                "chef_dashboard"
            )

    else:

        form = DishForm(
            instance=dish
        )

    return render(
        request,
        "edit_dish.html",
        {
            "form": form,
            "dish": dish,
        }
    )


# ============================================================
# DELETE DISH
# ============================================================

@login_required(login_url="login")
def delete_dish(request, dish_id):

    dish = get_object_or_404(
        Dish,
        id=dish_id
    )

    if request.method == "POST":

        dish.delete()

    return redirect(
        "chef_dashboard"
    )


# ============================================================
# TOGGLE DISH AVAILABILITY
# ============================================================

@login_required(login_url="login")
def toggle_availability(request, dish_id):

    dish = get_object_or_404(
        Dish,
        id=dish_id
    )

    if request.method == "POST":

        dish.availability = not dish.availability

        dish.save(
            update_fields=["availability"]
        )

    return redirect(
        "chef_dashboard"
    )


# ============================================================
# CHEF ORDERS
# ============================================================

@login_required(login_url="login")
def chef_orders(request):

    orders = (
        Order.objects
        .all()
        .prefetch_related("orderitem_set__dish")
        .order_by("-order_date")
    )

    return render(
        request,
        "chef_orders.html",
        {
            "orders": orders,
        }
    )


# ============================================================
# UPDATE ORDER STATUS
# ============================================================

@login_required(login_url="login")
def update_order_status(request, order_id):

    order = get_object_or_404(
        Order,
        id=order_id
    )

    if request.method == "POST":

        status = request.POST.get(
            "status",
            ""
        )

        valid_statuses = [
            choice[0]
            for choice in Order.STATUS_CHOICES
        ]

        if status in valid_statuses:

            order.status = status

            order.save(
                update_fields=["status"]
            )

    return redirect(
        "chef_orders"
    )


# ============================================================
# CUSTOMER ORDERS
# ============================================================

@login_required(login_url="login")
def orders(request):

    user_orders = (
        Order.objects
        .filter(customer=request.user)
        .prefetch_related("orderitem_set__dish")
        .order_by("-order_date")
    )

    return render(
        request,
        "orders.html",
        {
            "orders": user_orders,
        }
    )


# ============================================================
# PROFILE
# ============================================================

@login_required(login_url="login")
def profile(request):

    total_orders = (
        Order.objects
        .filter(customer=request.user)
        .count()
    )

    return render(
        request,
        "profile.html",
        {
            "total_orders": total_orders,
        }
    )


# ============================================================
# ADD TO CART
# ============================================================

@login_required(login_url="login")
def add_to_cart(request, dish_id):

    dish = get_object_or_404(
        Dish,
        id=dish_id,
        availability=True
    )

    cart_item, created = CartItem.objects.get_or_create(
        customer=request.user,
        dish=dish
    )

    if not created:

        cart_item.quantity += 1

        cart_item.save(
            update_fields=["quantity"]
        )

    return redirect(
        "cart"
    )


# ============================================================
# CART
# ============================================================

@login_required(login_url="login")
def cart(request):

    cart_items = (
        CartItem.objects
        .filter(customer=request.user)
        .select_related(
            "dish",
            "dish__chef"
        )
    )

    total = sum(
        item.total_price()
        for item in cart_items
    )

    return render(
        request,
        "cart.html",
        {
            "cart_items": cart_items,
            "total": total,
        }
    )


# ============================================================
# UPDATE CART
# ============================================================

@login_required(login_url="login")
def update_cart(request, item_id):

    item = get_object_or_404(
        CartItem,
        id=item_id,
        customer=request.user
    )

    if request.method == "POST":

        quantity = request.POST.get(
            "quantity"
        )

        try:

            quantity = int(quantity)

            if quantity > 0:

                item.quantity = quantity

                item.save(
                    update_fields=["quantity"]
                )

            else:

                item.delete()

        except (ValueError, TypeError):

            pass

    return redirect(
        "cart"
    )


# ============================================================
# REMOVE FROM CART
# ============================================================

@login_required(login_url="login")
def remove_from_cart(request, item_id):

    item = get_object_or_404(
        CartItem,
        id=item_id,
        customer=request.user
    )

    if request.method == "POST":

        item.delete()

    return redirect(
        "cart"
    )


# ============================================================
# CHECKOUT
# ============================================================

@login_required(login_url="login")
@ensure_csrf_cookie
def checkout(request):

    cart_items = (
        CartItem.objects
        .filter(customer=request.user)
        .select_related(
            "dish",
            "dish__chef"
        )
    )

    if not cart_items.exists():

        return redirect(
            "cart"
        )

    total = sum(
        item.total_price()
        for item in cart_items
    )

    if request.method == "POST":

        address = request.POST.get(
            "address",
            ""
        ).strip()

        city = request.POST.get(
            "city",
            ""
        ).strip()

        pincode = request.POST.get(
            "pincode",
            ""
        ).strip()

        if not address:

            return render(
                request,
                "checkout.html",
                {
                    "cart_items": cart_items,
                    "total": total,
                    "error": "Please enter your full address.",
                }
            )

        if not city:

            return render(
                request,
                "checkout.html",
                {
                    "cart_items": cart_items,
                    "total": total,
                    "error": "Please enter your city.",
                }
            )

        if not pincode:

            return render(
                request,
                "checkout.html",
                {
                    "cart_items": cart_items,
                    "total": total,
                    "error": "Please enter your pincode.",
                }
            )

        if not pincode.isdigit() or len(pincode) != 6:

            return render(
                request,
                "checkout.html",
                {
                    "cart_items": cart_items,
                    "total": total,
                    "error": "Please enter a valid 6-digit pincode.",
                }
            )

        with transaction.atomic():

            order = Order.objects.create(
                customer=request.user,
                total_amount=total,
                address=address,
                city=city,
                pincode=pincode,
                status="Pending"
            )

            for item in cart_items:

                OrderItem.objects.create(
                    order=order,
                    dish=item.dish,
                    quantity=item.quantity,
                    price=item.dish.price
                )

            cart_items.delete()

        return redirect(
            "orders"
        )

    return render(
        request,
        "checkout.html",
        {
            "cart_items": cart_items,
            "total": total,
        }
    )


# ============================================================
# TOGGLE FAVORITE
# ============================================================

@login_required(login_url="login")
def toggle_favorite(request, dish_id):

    dish = get_object_or_404(
        Dish,
        id=dish_id
    )

    favorite = Favorite.objects.filter(
        customer=request.user,
        dish=dish
    ).first()

    if favorite:

        favorite.delete()

    else:

        Favorite.objects.create(
            customer=request.user,
            dish=dish
        )

    return redirect(
        "discover"
    )


# ============================================================
# FAVORITES
# ============================================================

@login_required(login_url="login")
def favorites(request):

    favorite_items = (
        Favorite.objects
        .filter(customer=request.user)
        .select_related(
            "dish",
            "dish__chef",
            "dish__category"
        )
    )

    return render(
        request,
        "favorites.html",
        {
            "favorites": favorite_items,
        }
    )


# ============================================================
# REVIEWS
# ============================================================

@login_required(login_url="login")
def add_review(request, dish_id):

    dish = get_object_or_404(
        Dish,
        id=dish_id
    )

    if request.method == "POST":

        form = ReviewForm(
            request.POST
        )

        if form.is_valid():

            review = form.save(
                commit=False
            )

            review.customer = request.user
            review.dish = dish

            review.save()

            return redirect(
                "discover"
            )

    else:

        form = ReviewForm()

    return render(
        request,
        "add_review.html",
        {
            "form": form,
            "dish": dish,
        }
    )


# ============================================================
# ABOUT
# ============================================================

def about(request):

    return render(
        request,
        "about.html"
    )


# ============================================================
# CONTACT
# ============================================================

def contact(request):

    if request.method == "POST":

        form = ContactForm(
            request.POST
        )

        if form.is_valid():

            return render(
                request,
                "contact_success.html"
            )

    else:

        form = ContactForm()

    return render(
        request,
        "contact.html",
        {
            "form": form,
        }
    )


# ============================================================
# REGISTER
# ============================================================

def register(request):

    if request.user.is_authenticated:

        return redirect(
            "home"
        )

    if request.method == "POST":

        form = RegisterForm(
            request.POST
        )

        if form.is_valid():

            user = form.save(
                commit=False
            )

            user.set_password(
                form.cleaned_data["password"]
            )

            user.save()

            login(
                request,
                user
            )

            return redirect(
                "home"
            )

    else:

        form = RegisterForm()

    return render(
        request,
        "register.html",
        {
            "form": form,
        }
    )


# ============================================================
# LOGIN
# ============================================================

def user_login(request):

    if request.user.is_authenticated:

        return redirect(
            "home"
        )

    if request.method == "POST":

        form = LoginForm(
            request.POST
        )

        if form.is_valid():

            username = form.cleaned_data[
                "username"
            ]

            password = form.cleaned_data[
                "password"
            ]

            user = authenticate(
                request,
                username=username,
                password=password
            )

            if user is not None:

                login(
                    request,
                    user
                )

                return redirect(
                    "home"
                )

            form.add_error(
                None,
                "Invalid username or password."
            )

    else:

        form = LoginForm()

    return render(
        request,
        "login.html",
        {
            "form": form,
        }
    )


# ============================================================
# LOGOUT
# ============================================================

@login_required(login_url="login")
def user_logout(request):

    logout(request)

    return redirect(
        "home"
    )