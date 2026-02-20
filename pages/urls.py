from django.urls import path
from .views import ProductIndexView, ProductShowView, ProductListView,ProductCreateView

urlpatterns = [
    path('products/', ProductIndexView.as_view(), name='product_index'),
    path('products/<int:id>/', ProductShowView.as_view(), name='product_show'),
    path('product-list/', ProductListView.as_view(), name='product_list'),
    path('product-create/', ProductCreateView.as_view(), name='product_create'),
    path('product-created/', ProductCreateView.as_view(), name='product_created')
]