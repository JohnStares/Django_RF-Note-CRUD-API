from django.urls import path
from . import views


urlpatterns = [
    path("register/", views.ResgistrationView.as_view(), name="register"),
    path("login/", views.LoginView.as_view(), name="login"),
    path("note/", views.NoteView.as_view(), name="note"),
    path("note/<int:id>", views.NoteView.as_view(), name="note-update-or-delete"),
    path("explore/", views.NoteExploreView.as_view(), name="note-explore"),
    path("logout/", views.LogoutView.as_view(), name="logout"),
]