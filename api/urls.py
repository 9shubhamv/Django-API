from django.urls import path
from .views import user_lists,create_user,user_details

urlpatterns = [
    path('users/', user_lists, name='user-list'),
    path('users/create/', create_user, name='create-user'),
    path('users/<int:pk>', user_details, name='user-details'),
]
