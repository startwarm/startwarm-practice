from django.http import JsonResponse
from django.urls import path
from django.views.decorators.http import require_GET

@require_GET
def books(request):
    return JsonResponse({"books": [
        {"id": "book-1", "title": "Engineering Together", "available": True},
        {"id": "book-2", "title": "Reliable Services", "available": False},
    ]})

@require_GET
def health(request):
    return JsonResponse({"status": "ok"})

urlpatterns = [path("books", books), path("health", health)]
