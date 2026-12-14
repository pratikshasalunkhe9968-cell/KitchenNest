from django.contrib import admin

from .models import (
    Chef,
    Category,
    Dish,
    Order,
    OrderItem,
    Review,
    Favorite,
    Address,
    CartItem,
)


# ================= CHEF ADMIN =================

@admin.register(Chef)
class ChefAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'speciality',
        'rating',
    )


# ================= CATEGORY ADMIN =================

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):

    list_display = (
        'name',
    )


# ================= DISH ADMIN =================

@admin.register(Dish)
class DishAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'price',
        'category',
        'chef',
        'availability',
    )

    list_filter = (
        'category',
        'chef',
        'availability',
    )

    search_fields = (
        'name',
        'description',
    )


# ================= ORDER ADMIN =================

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'customer',
        'total_amount',
        'status',
        'city',
        'pincode',
        'order_date',
    )

    list_filter = (
        'status',
        'order_date',
    )

    search_fields = (
        'customer__username',
        'city',
        'pincode',
        'address',
    )

    ordering = (
        '-order_date',
    )


# ================= ORDER ITEM ADMIN =================

@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):

    list_display = (
        'order',
        'dish',
        'quantity',
        'price',
    )

    search_fields = (
        'dish__name',
    )


# ================= REVIEW ADMIN =================

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):

    list_display = (
        'customer',
        'dish',
        'rating',
    )


# ================= FAVORITE ADMIN =================

@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):

    list_display = (
        'customer',
        'dish',
    )


# ================= ADDRESS ADMIN =================

@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):

    list_display = (
        'customer',
        'city',
        'pincode',
    )


# ================= CART ITEM ADMIN =================

@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):

    list_display = (
        'customer',
        'dish',
        'quantity',
        'added_at',
    )

    list_filter = (
        'customer',
        'dish',
    )

    search_fields = (
        'customer__username',
        'dish__name',
    )