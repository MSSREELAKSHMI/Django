from django.urls import path
from student import views

urlpatterns = [
    path('',views.index,name='index'),
    path('addstudent',views.student_create,name='student_create'),
    path('studentView',views.student_view,name='student_view'),
    path('studentUpdate/<int:id>',views.student_update,name='updates'),
    path('studentDelete/<int:id>', views.student_delete, name='deletes'),
    path('student_page/<int:id>',views.student_page,name='student_page'),
]















