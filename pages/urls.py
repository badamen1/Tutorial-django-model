from django.urls import path
from .views import *
from .utils import ImageLocalStorage
urlpatterns = [
    path('products/', ProductIndexView.as_view(), name='product_index'),
    path('products/<int:id>/', ProductShowView.as_view(), name='product_show'),
    path('product-list/', ProductListView.as_view(), name='product_list'),
    path('product-create/', ProductCreateView.as_view(), name='product_create'),
    path('product-created/', ProductCreateView.as_view(), name='product_created'),
    path('cart/', CartView.as_view(), name='cart_index'),
    path('cart/add/<int:product_id>/', CartView.as_view(), name='cart_add'),
    path('cart/removeAll/', CartRemoveAllView.as_view(), name='cart_removeAll'),
    path('image/', ImageViewFactory(ImageLocalStorage()).as_view(), name='image_index'),
    path('image/save', ImageViewFactory(ImageLocalStorage()).as_view(), name='image_save'),
    path('imagenotdi/', ImageViewNoDI.as_view(), name='imagenodi_index'),
    path('imagenotdi/save', ImageViewNoDI.as_view(), name='imagenotdi_save'),

]