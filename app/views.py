from django.urls import reverse_lazy
from django.views.generic import TemplateView, CreateView
from django.contrib.auth.views import LoginView
from django.contrib.auth import logout

from app.form import RegisterForm, EmailLoginForm
from app.models import User
from app.utils import send_register_email, generate_code

from django.shortcuts import redirect, render

from django.views.generic import ListView
from .models import Product

class IndexView(ListView):
    model = Product
    template_name = 'index.html'
    context_object_name = 'products'
    paginate_by = 4
    ordering = ['-id']
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        return context
class LoginnView(LoginView):
    template_name = 'login.html'
    authentication_form = EmailLoginForm
    redirect_authenticated_user = True

    def form_invalid(self, form):
        print("Login xatosi:", form.errors)
        return super().form_invalid(form)

    def get_success_url(self):
        return reverse_lazy('index')

class RegisterView(CreateView):
    form_class = RegisterForm
    template_name = "register.html"
    success_url = reverse_lazy("verify_email")

    def form_valid(self, form):
        user = form.save(commit=False)
        user.is_active = False
        user.save()

        code = generate_code()
        self.request.session["verify_user_id"] = user.id
        self.request.session["verify_code"] = str(code)

        send_register_email(to_email=user.email, code=code)

        return redirect("verify_email")


class VerifyemailView(TemplateView):
    template_name = 'verify_email.html'

    def post(self, request, *args, **kwargs):
        entered_code = request.POST.get("code")
        session_code = request.session.get("verify_code")

        if entered_code != session_code:
            return render(request, self.template_name, {'error': 'Kod noto‘g‘ri'})

        user_id = request.session.get("verify_user_id")
        if user_id:
            user = User.objects.get(id=user_id)
            user.is_active = True
            user.save()

            # Sessionni tozalash
            request.session.pop("verify_code", None)
            request.session.pop("verify_user_id", None)
            return redirect("login")

        return redirect("register")


class ForgotPasswordView(TemplateView):
    template_name = 'forgot_password.html'

    def post(self, request, *args, **kwargs):
        email = request.POST.get('email')
        user = User.objects.filter(email=email).first()

        if not user:
            return render(request, self.template_name, {'error': 'Bunday foydalanuvchi topilmadi'})

        code = generate_code()
        try:
            # sessionga yozish
            request.session['reset_code'] = str(code)
            request.session['reset_user_id'] = user.id

            # send_register_email imzosiga mos chaqirish
            send_register_email(to_email=user.email, code=code)

            # muvaffaqiyatli redirect
            return redirect('reset_password')

        except Exception as e:
            # server logga chiqarish
            print("ForgotPassword xatosi:", e)
            return render(request, self.template_name, {'error': 'Xatolik yuz berdi. Iltimos keyinroq urinib ko‘ring.'})

class ResetPasswordView(TemplateView):
    template_name = 'reset_password.html'

    def post(self, request, *args, **kwargs):
        code = request.POST.get('code')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if code != request.session.get('reset_code'):
            return render(request, self.template_name, {'error': 'Tasdiqlash kodi noto‘g‘ri'})

        if password != confirm_password:
            return render(request, self.template_name, {'error': 'Parollar bir xil emas'})

        user_id = request.session.get('reset_user_id')
        user = User.objects.filter(id=user_id).first()

        if user:
            user.set_password(password)
            user.save()
            request.session.flush()
            return redirect('login')

        return redirect('forgot_password')


def logout_view(request):
    logout(request)
    return redirect('index')

