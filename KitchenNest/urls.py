from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

from core.views import (
    home,
    discover,
    chefs,
    chef_profile,
    chef_dashboard,
    add_dish,
    edit_dish,
    delete_dish,
    toggle_availability,
    chef_orders,
    update_order_status,
    orders,
    profile,
    about,
    contact,
    register,
    user_login,
    user_logout,
    cart,
    add_to_cart,
    update_cart,
    remove_from_cart,
    checkout,
    toggle_favorite,
    favorites,
    add_review,
)

urlpatterns = [

    path('admin/', admin.site.urls),

    path('', home, name='home'),

    path('discover/', discover, name='discover'),

    path('chefs/', chefs, name='chefs'),

    path(
        'chefs/<int:chef_id>/',
        chef_profile,
        name='chef_profile'
    ),

    path(
        'chef-dashboard/',
        chef_dashboard,
        name='chef_dashboard'
    ),

    path(
        'chef-dashboard/add/',
        add_dish,
        name='add_dish'
    ),

    path(
        'chef-dashboard/edit/<int:dish_id>/',
        edit_dish,
        name='edit_dish'
    ),

    path(
        'chef-dashboard/delete/<int:dish_id>/',
        delete_dish,
        name='delete_dish'
    ),

    path(
        'chef-dashboard/toggle/<int:dish_id>/',
        toggle_availability,
        name='toggle_availability'
    ),

    path(
        'chef-orders/',
        chef_orders,
        name='chef_orders'
    ),

    path(
        'chef-orders/update/<int:order_id>/',
        update_order_status,
        name='update_order_status'
    ),

    path(
        'orders/',
        orders,
        name='orders'
    ),

    path(
        'profile/',
        profile,
        name='profile'
    ),

    path(
        'about/',
        about,
        name='about'
    ),

    path(
        'contact/',
        contact,
        name='contact'
    ),

    path(
        'register/',
        register,
        name='register'
    ),

    path(
        'login/',
        user_login,
        name='login'
    ),

    path(
        'logout/',
        user_logout,
        name='logout'
    ),

    path(
        'cart/',
        cart,
        name='cart'
    ),

    path(
        'cart/add/<int:dish_id>/',
        add_to_cart,
        name='add_to_cart'
    ),

    path(
        'cart/update/<int:item_id>/',
        update_cart,
        name='update_cart'
    ),

    path(
        'cart/remove/<int:item_id>/',
        remove_from_cart,
        name='remove_from_cart'
    ),

    path(
        'checkout/',
        checkout,
        name='checkout'
    ),

    path(
        'favorite/<int:dish_id>/',
        toggle_favorite,
        name='toggle_favorite'
    ),

    path(
        'favorites/',
        favorites,
        name='favorites'
    ),

    path(
        'review/<int:dish_id>/',
        add_review,
        name='add_review'
    ),
]


if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )