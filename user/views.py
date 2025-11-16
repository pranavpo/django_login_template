from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, TemplateView
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from .forms import RegisterForm
# Create your views here.

class RegisterView(CreateView):
    template_name = "user/register.html"
    form_class = RegisterForm
    success_url = reverse_lazy("register_success")
    def form_valid(self,form):
        # breakpoint()
        user = form.save(commit=False)
        user.is_active = False
        user.save()
        return super().form_valid(form)
    
class RegisterSuccessView(TemplateView):
    template_name = "user/register_success.html"


@method_decorator(login_required, name='dispatch')
class DashboardView(TemplateView):
    template_name = "user/dashboard.html"

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_active:
            return render(request,"user/not_active.html")
        return super().dispatch(request, *args, **kwargs)