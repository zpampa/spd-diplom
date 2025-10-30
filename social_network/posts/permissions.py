from rest_framework import permissions

class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    Разрешает редактирование только владельцу объекта.
    Чтение разрешено всем (неавторизованным тоже).
    """
    def has_object_permission(self, request, view, obj):
        # SAFE_METHODS — GET, HEAD, OPTIONS
        if request.method in permissions.SAFE_METHODS:
            return True
        # ожидается, что у объекта есть поле author или user
        owner = getattr(obj, 'author', None) or getattr(obj, 'user', None)
        return owner == request.user