from django.urls import path
from . import views


urlpatterns = [

    # ================= HOME =================

    path(
        '',
        views.home,
        name='home'
    ),


    # ================= DISCOVER =================

    path(
        'discover/',
        views.discover,
        name='discover'
    ),


    # ================= CHEFS =================

    path(
        'chefs/',
        views.chefs,
        name='chefs'
    ),

    path(
        'chefs/<int:chef_id>/',
        views.chef_profile,
        name='chef_profile'
    ),


    # ================= CHEF DASHBOARD =================

    path(
        'chef-dashboard/',
        views.chef_dashboard,
        name='chef_dashboard'
    ),

    path(
        'chef-dashboard/add/',
        views.add_dish,
        name='add_dish'
    ),

    path(
        'chef-dashboard/edit/<int:dish_id>/',
        views.edit_dish,
        name='edit_dish'
    ),

    path(
        'chef-dashboard/delete/<int:dish_id>/',
        views.delete_dish,
        name='delete_dish'
    ),

    path(
        'chef-dashboard/toggle/<int:dish_id>/',
        views.toggle_availability,
        name='toggle_availability'
    ),


    # ================= CHEF ORDERS =================

    path(
        'chef-orders/',
        views.chef_orders,
        name='chef_orders'
    ),

    path(
        'chef-orders/update/<int:order_id>/',
        views.update_order_status,
        name='update_order_status'
    ),


    # ================= CUSTOMER ORDERS =================

    path(
        'orders/',
        views.orders,
        name='orders'
    ),


    # ================= PROFILE =================

    path(
        'profile/',
        views.profile,
        name='profile'
    ),


    # ================= ABOUT =================

    path(
        'about/',
        views.about,
        name='about'
    ),


    # ================= CONTACT =================

    path(
        'contact/',
        views.contact,
        name='contact'
    ),


    # ================= REGISTER =================

    path(
        'register/',
        views.register,
        name='register'
    ),


    # ================= LOGIN =================

    path(
        'login/',
        views.user_login,
        name='login'
    ),


    # ================= LOGOUT =================

    path(
        'logout/',
        views.user_logout,
        name='logout'
    ),


    # ================= CART =================

    path(
        'cart/',
        views.cart,
        name='cart'
    ),

    path(
        'cart/add/<int:dish_id>/',
        views.add_to_cart,
        name='add_to_cart'
    ),

    path(
        'cart/update/<int:item_id>/',
        views.update_cart,
        name='update_cart'
    ),

    path(
        'cart/remove/<int:item_id>/',
        views.remove_from_cart,
        name='remove_from_cart'
    ),


    # ================= CHECKOUT =================

    path(
        'checkout/',
        views.checkout,
        name='checkout'
    ),


    # ================= FAVORITES =================

    path(
        'favorite/<int:dish_id>/',
        views.toggle_favorite,
        name='toggle_favorite'
    ),

    path(
        'favorites/',
        views.favorites,
        name='favorites'
    ),


    # ================= REVIEWS =================

    path(
        'review/<int:dish_id>/',
        views.add_review,
        name='add_review'
    ),

]