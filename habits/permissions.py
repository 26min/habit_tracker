from rest_framework import permissions


class IsOwner(permissions.BasePermission):
    """Разрешает доступ только владельцу объекта."""

    def has_object_permission(self, request, view, obj):
        return obj.user == request.user


class IsOwnerOrReadOnly(permissions.BasePermission):
    """Владелец может всё, остальные — только читать (публичные)."""

    def has_object_permission(self, request, view, obj):
        # Чтение разрешено всем (если привычка публичная)
        if request.method in permissions.SAFE_METHODS:
            return obj.is_public or obj.user == request.user
        # Редактирование/удаление — только владельцу
        return obj.user == request.user
