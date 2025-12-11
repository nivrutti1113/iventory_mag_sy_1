from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView
from .views import (
    ProductViewSet, SupplierViewSet, PurchaseViewSet, SaleViewSet,
    dashboard_data, user_register, user_login, user_logout, user_profile,
    low_stock_products, product_categories, supplier_products,
    create_purchase, create_sale, CustomTokenObtainPairView
)

router = DefaultRouter()
router.register('products', ProductViewSet)
router.register('suppliers', SupplierViewSet)
router.register('purchases', PurchaseViewSet)
router.register('sales', SaleViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('dashboard/', dashboard_data),
    path('register/', user_register),
    path('login/', user_login),
    path('token/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('logout/', user_logout),
    path('profile/', user_profile),
    path('products/low-stock/', low_stock_products),
    path('products/categories/', product_categories),
    path('suppliers/<int:supplier_id>/products/', supplier_products),
    path('purchase/create/', create_purchase),
    path('sale/create/', create_sale),
]