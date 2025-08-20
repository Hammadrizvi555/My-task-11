from django.http import JsonResponse

def auth_middleware(get_response):
    def middleware(request):
        if request.path.startswith("/auth/me/") and not request.session.get("user_id"):
            return JsonResponse({"ok": False, "message": "Login required"}, status=401)
        return get_response(request)
    return middleware
