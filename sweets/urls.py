from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# REST API Router
router = DefaultRouter()
router.register(r'sweets', views.SweetViewSet, basename='sweet')

urlpatterns = [
    # REST API routes
    path('api/', include(router.urls)),

    # Template routes (for backward compatibility)
    path('', views.sweets_page, name='sweets'),
    path('cart/', views.cart_view, name='cart'),
    path('cart/add/<int:sweet_id>/', views.add_to_cart, name='cart_add'),
    path('cart/update/<int:sweet_id>/', views.update_cart_item, name='cart_update'),
    path('payment/', views.payment_view, name='payment'),
    path('payment/success/<int:order_id>/', views.payment_success_view, name='payment_success'),
]
