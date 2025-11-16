from django.urls import path
from .views import RegisterView, RegisterSuccessView, DashboardView

urlpatterns = [
    path("register/", RegisterView.as_view(), name="register"),
    path("register/success/", RegisterSuccessView.as_view(),name="register_success"),
    path("dashboard/", DashboardView.as_view(), name="dashboard")
]

