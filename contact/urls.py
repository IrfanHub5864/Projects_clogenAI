from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
urlpatterns = [
    path("contact/", views.contact_view, name="contact"),
    path("thank-you/", views.thank_you_view, name="thank_you"),
    path("whoami/<str:name>/", views.show_user, name="whoami"),
    path("register/", views.register_view, name="register"),
    path("login/", auth_views.LoginView.as_view(template_name="login.html"), name="login"),
    #path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("", views.dashboard_view, name="home"),
    path("staff-only/", views.staff_page, name="staff_only"),
    path("theme/<str:theme>/", views.set_theme, name="set_theme"),
    path("logout/", views.logout_view, name="logout"),

]

