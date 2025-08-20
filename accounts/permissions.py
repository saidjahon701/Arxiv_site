from rest_framework.permissions import *

class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.role == "ADMIN")

class IsSeller(BasePermission):
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.role == "SELLER")

class IsViewer(BasePermission):
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.role == "VIEWER")

class ProductPermission(BasePermission):
    """
    - Admin: full access
    - Seller: SAFE_METHODS + POST; update/delete only own objects
    - Viewer: read-only
    """
    def has_permission(self, request, view):
        user = request.user
        if not user or not user.is_authenticated:
            return False
        if user.role == "ADMIN":
            return True
        if user.role == "SELLER":
            if request.method in SAFE_METHODS:
                return True
            return request.method == "POST"
        if user.role == "VIEWER":
            return request.method in SAFE_METHODS
        return False

    def has_object_permission(self, request, view, obj):
        user = request.user
        if user.role == "ADMIN":
            return True
        if user.role == "SELLER":
            if request.method in SAFE_METHODS:
                return True
            return getattr(obj, "created_by_id", None) == user.id
        if user.role == "VIEWER":
            return request.method in SAFE_METHODS
        return False
