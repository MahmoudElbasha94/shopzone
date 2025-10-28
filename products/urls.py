from django.urls import path
from . import views

# Namespace - prevents URL name conflicts between apps
app_name = 'products'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('shop/', views.shop, name='shop'),
    path('product/<int:product_id>/', views.product_detail, name='product_detail'),
    # ⭐ NEW: Quick view URL
    path('quick-view/<int:product_id>/', views.quick_view, name='quick_view'),
    path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('category/<str:category_name>/', views.category_products, name='category_products'),
    path('search/', views.search_products, name='search_products'),  
]