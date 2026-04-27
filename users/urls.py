from django.urls import path
from users.views import (
    UserSignupView, 
    CustomerlistViewSet, 
    CustomerWriteViewSet,
    ProductAddViewSet,
    ProductReadViewSet,
    UserLoginView,
)
from rest_framework.routers import DefaultRouter


router = DefaultRouter()
router.register(r'customers/list', CustomerlistViewSet, basename='customer-list')
router.register(r'customers/cud', CustomerWriteViewSet, basename='customer-cud')
router.register(r'products/add', ProductAddViewSet, basename='product-add')
router.register(r'products/list', ProductReadViewSet, basename='product-list')


urlpatterns = [
    path('signup/', UserSignupView.as_view()),
    path('login/', UserLoginView.as_view()),
] + router.urls 
