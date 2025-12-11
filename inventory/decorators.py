from functools import wraps
from django.http import JsonResponse
from django.core.exceptions import PermissionDenied
from .models import UserProfile

def admin_required(view_func):
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return JsonResponse({'error': 'Authentication required'}, status=401)
        
        try:
            user_profile = request.user.userprofile
            if not user_profile.is_admin():
                return JsonResponse({'error': 'Admin access required'}, status=403)
        except UserProfile.DoesNotExist:
            return JsonResponse({'error': 'User profile not found'}, status=403)
            
        return view_func(request, *args, **kwargs)
    return _wrapped_view

def staff_required(view_func):
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return JsonResponse({'error': 'Authentication required'}, status=401)
        
        try:
            user_profile = request.user.userprofile
            if not (user_profile.is_admin() or user_profile.is_staff()):
                return JsonResponse({'error': 'Staff access required'}, status=403)
        except UserProfile.DoesNotExist:
            return JsonResponse({'error': 'User profile not found'}, status=403)
            
        return view_func(request, *args, **kwargs)
    return _wrapped_view