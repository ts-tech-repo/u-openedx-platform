from django.urls import include, path
from . import views

from .authenticated_endpoints import views as authenticated_endpoints_views


urlpatterns = [
    path(
        "health/",
        views.health,
        name="custom-cms-health"
    ),
    
    path(
        "user/access",
        views.extras_course_enroll_user,
        name="custom-course-enroll-user-default",
    ),

    path(
        "user/access/<str:enroll>",
        views.extras_course_enroll_user,
        name="custom-course-enroll-user",
    ),
    path('', include('custom_common.urls')),

    path("c-auth/secure_ping", authenticated_endpoints_views.secure_ping, name="secure_ping"),
    path("c-auth/me", authenticated_endpoints_views.authenticated_user, name="authenticated_user")
]