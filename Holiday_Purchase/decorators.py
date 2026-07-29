from functools import wraps
from django.shortcuts import redirect
from django.http import HttpResponse

def admin_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.session.get('user_id'):
            return redirect('Holiday_Tours:login')

        if request.session.get('user_role') != 'Admin':
            return HttpResponse("Access Denied", status=403)

        return view_func(request, *args, **kwargs)

    return wrapper