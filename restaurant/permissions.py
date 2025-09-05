from rest_framework import permissions


class IsAdminOrReadOnly(permissions.BasePermission):
    """
    Custom permission to only allow admins to create, delete or update instances.
    Allows read-only access to authenticated users.
    """

    def has_permission(self, request, view):
        # Read permissions for authenticated users
        if request.method in permissions.SAFE_METHODS:
            return bool(request.user and request.user.is_authenticated)
        # Write permissions only for admins
        return bool(request.user and request.user.is_authenticated and request.user.role == "ADMIN")
