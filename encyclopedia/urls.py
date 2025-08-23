"""
import path to be able to create paths or routes to templates / functions in views.py
"""
from django.urls import path

from . import views

urlpatterns = [
    #for loading initial landing page
    path("", views.index, name="index"),
    #for POST method, a helper endpoint, triggered when using form
    path("search/", views.search, name ="search"),
    # for GET method (typing directly in the URL)
    path("wiki/<str:title>", views.entry, name="entry"),
    #for adding new entry
    path("addtask/", views.add, name="add"),
    #for editing existing entry
    path("edittask/<str:title>", views.edit, name="edit"),
    #for displaying random entry
    path("random/", views.randomize, name="random")
]
