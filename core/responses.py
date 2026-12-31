from django.http import JsonResponse


# همه جواب‌های JSON سایت همین شکلی باشن که توی جاوااسکریپت گیج نشیم
def json_response(ok, message="", data=None, status=200):
    return JsonResponse({"ok": ok, "message": message, "data": data}, status=status)
