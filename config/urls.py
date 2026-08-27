"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin

from django.urls import path, include
from drf_spectacular.views import SpectacularSwaggerView , SpectacularAPIView, SpectacularRedocView
from rest_framework.authtoken.views import obtain_auth_token
from rest_framework.decorators import permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from apps.store.views.logout_views import LogoutView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('store/', include('apps.store.urls')),
    path('djangotoken/', obtain_auth_token, name='djangotoken'),
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('swagger/', SpectacularSwaggerView.as_view(permission_classes=[IsAuthenticated]), name='spectacular_swagger'),
    path('docs/', SpectacularRedocView.as_view(), name='docs'),

    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),

]
