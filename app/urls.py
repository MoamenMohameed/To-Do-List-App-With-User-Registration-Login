from .views import TodoList ,TodoDetail, CreateTodo, UpdateTodo, DeleteTodo , CustomLoginView ,CustomLogoutView,Register
from django.urls import path
from django.contrib.auth.views import LogoutView

urlpatterns = [

    path('signup/' , Register.as_view(), name='signup'),
    path('login/' , CustomLoginView.as_view(), name='login'),
    path('logout/',CustomLogoutView.as_view(), name='logout'),
    path('' , TodoList.as_view(), name='list'),
    path('task/<int:pk>/' , TodoDetail.as_view(), name='detail'),
    path('create/', CreateTodo.as_view(), name='create_task'),
    path('edit/<int:pk>/', UpdateTodo.as_view(), name='update'),
    path('delete/<int:pk>/', DeleteTodo.as_view(), name='delete'),
    # path('', test ,name='list')
]