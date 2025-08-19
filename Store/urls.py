from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('signup/', views.signup_view, name='signup'),
    path('register/', views.register, name='register'),

    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    # اگر login سفارشی داری، می‌تونی از views.login_view استفاده کنی

    path('contact/', views.contact_view, name='contact'),

    path('cart/', views.cart_view, name='cart'),
    path('cart/detail/', views.cart_detail, name='cart_detail'),

    path('products/', views.product_list_view, name='product_list'),
    path('products/<int:product_id>/', views.product_detail_view, name='product_detail'),

    path('checkout/', views.checkout_view, name='checkout'),

    path('cart/remove/<int:product_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
]
