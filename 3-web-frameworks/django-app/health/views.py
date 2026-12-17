from django.db import OperationalError, connections
from django.http import JsonResponse


def health_route(req):
    """
    Every django view must accept `request` as its first parameter
    """
    try:
        with connections['default'].cursor() as cursor:
            cursor.execute('select 1')
            cursor.fetchone()

        return JsonResponse({"status": "ok", "database": "up"}, status=200)

    except OperationalError:
        return JsonResponse({"status": "error", "database": "down"}, status=503)
