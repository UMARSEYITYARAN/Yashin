from django.urls import path
from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static

from app.views import (
    IndexView,
    LoginnView,
    RegisterView,
    VerifyemailView,
    ForgotPasswordView,
    ResetPasswordView,
    logout_view,
)

urlpatterns = [
    path('', IndexView.as_view(), name='index'),
    path('admin/', admin.site.urls),

    # Auth
    path('login/', LoginnView.as_view(), name='login'),
    path('logout/', logout_view, name='logout'),

    # Register & Verify
    path('register/', RegisterView.as_view(), name='register'),
    path('verify-email/', VerifyemailView.as_view(), name='verify_email'),

    # Password reset
    path('forgot-password/', ForgotPasswordView.as_view(), name='forgot_password'),
    path('reset-password/', ResetPasswordView.as_view(), name='reset_password'),
]

# Media fayllar uchun
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
