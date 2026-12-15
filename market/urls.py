from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('categories/', views.categories_view, name='categories'),

    path('free/', views.free_view, name='free'),

    path('add-product/', views.add_product, name='add_product'),

    path('profile/', views.profile_view, name='profile'),

    path('edit-product/<int:product_id>/', views.edit_product, name='edit_product'),

    path('delete-product/<int:product_id>/', views.delete_product, name='delete_product'),

    path('mark-sold/<int:product_id>/', views.mark_sold, name='mark_sold'),

    path('register/', views.register_view, name='register'),

    path('login/', views.login_view, name='login'),

    path('logout/', views.logout_view, name='logout'),
]