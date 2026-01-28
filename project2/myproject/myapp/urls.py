from django.urls import path
from .import views

urlpatterns=[
    path('',views.home,name='home'),
    path('student_list/',views.student_list,name='student_list'),
    path('signup/',views.student_signup,name='signup'),
    path('login/',views.student_login,name='login'),
    path('logout/',views.student_logout,name='logout'),
    path('create/',views.student_create,name='student_create'),
    path('update/<int:id>',views.student_update,name='student_update'),
    path('delete/<int:id>',views.student_delete,name='student_delete'),
]