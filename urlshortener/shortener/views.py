from django.shortcuts import render, redirect, get_object_or_404
from .models import ShortURL

def home(request):
    short_link = None
    error = None
    if request.method == "POST":
        url = request.POST.get("url")
        if not url:
            error = "Please enter a valid URL"
        else:
            obj = ShortURL.objects.create(original=url)
            short_link = request.build_absolute_uri(f'/{obj.code}')
    return render(request, "home.html", {"short_url": short_link, "error": error})

def redirect_url(request, code):
    obj = get_object_or_404(ShortURL, code=code)
    return redirect(obj.original)
