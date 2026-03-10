from django.urls import path
from django.urls import re_path
from bboard import views

from bboard.views import (index, by_rubric, BbCreateView, add, add_save, add_and_save, sms_list, bb_detail)

app_name = 'bboard'

urlpatterns = [
    # path('add/', BbCreateView.as_view(), name='add'),

    # path('add/', add, name='add'),
    # path('add/save/', add_save, name='add_save'),
    path('add/', add_and_save, name='add'),

    path('rubric/<int:rubric_id>/', by_rubric, name='by_rubric'),
    path('bb/<int:bb_id>/', bb_detail, name='bb_detail'),

    path('create/', views.add, name='create'),

    path('', index, name='index'),


    path("sms/", sms_list, name="sms_list"),

    path('tasks/', views.get_all_tasks),
    path('tasks/<int:id>/', views.get_task),
    path('tasks/create/', views.create_task),
    path('tasks/delete/<int:id>/', views.delete_task),

    # practice
    # path('comments/', get_comments, name="get_comments"),
    # path('comment/out', comments_out, name="comments_out"),
    # path('comments/delete/<int:sms_id>/', delete_comments, name="delete_comments")
]

# url_patterns = [
#     re_path(r'^add/$', BbCreateView.as_view(), name='add'),
#     re_path(r'^(?P<rubric_id>[0-9]*)/$', by_rubric, name='by_rubric'),
#     re_path(r'^$', index, name='index'),
# ]