from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProductViewSet, create_order

router = DefaultRouter()
router.register(r'', ProductViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('order/', create_order, name='create_order'),
]