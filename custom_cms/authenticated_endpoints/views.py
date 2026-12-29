from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, HttpRequest, JsonResponse
from django.views.decorators.http import require_GET

@require_GET
def secure_ping(request: HttpRequest):
    if not request.user.is_authenticated:
        return HttpResponse(status=401)
    
    return HttpResponse("PONG", content_type="text/plain")

@require_GET
def authenticated_user(request: HttpRequest):
    if not request.user.is_authenticated:
        return HttpResponse(status=401)
    
    user = request.user
    response_payload = {
        "email": user.email,
        "full_name": user.get_full_name(),
        "admin": user.is_superuser
    }
    return JsonResponse(data=response_payload)