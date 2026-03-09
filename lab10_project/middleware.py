# lab10_project/middleware.py
import time

class RequestTimingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start_time = time.time()

        # Print request path
        print(f"Request Path: {request.path} - Kishan Khatiwada")

        response = self.get_response(request)

        end_time = time.time()
        duration = end_time - start_time

        # Print time taken
        print(f"Request completed in {duration:.4f} seconds - Kishan Khatiwada")

        return response