def color_context(request):
    return {
        "color": request.COOKIES.get("color", "red")
    }