from django.urls import path
from .views import home, phone_detail, phone_add, phone_update, phone_delete, category_add

urlpatterns = [
    path('', home, name='home'),
    path('phone/<int:pk>/', phone_detail, name='phone_detail'),  # bu qator muhim
    path('phone/add/', phone_add, name='phone_add'),
    path('category/add/', category_add, name='category_add'),
    path('phone/<int:pk>/update/', phone_update, name='phone_update'),
    path('phone/<int:pk>/delete/', phone_delete, name='phone_delete'),
]
