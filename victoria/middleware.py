class MyMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        print(request.path)
        response = self.get_response(request)
        print(response.status_code)
        return response
