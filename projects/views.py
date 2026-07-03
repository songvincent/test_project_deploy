from rest_framework import viewsets

from core.models import AuditLog
from core.permissions import StrictDjangoModelPermissions

from .models import Project
from .serializers import ProjectSerializer


class ProjectViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.select_related("owner").all()
    serializer_class = ProjectSerializer
    permission_classes = [StrictDjangoModelPermissions]

    def perform_create(self, serializer):
        project = serializer.save()
        self._write_audit_log("create", project)

    def perform_update(self, serializer):
        project = serializer.save()
        self._write_audit_log("update", project)

    def perform_destroy(self, instance):
        target_id = str(instance.pk)
        instance.delete()
        self._write_audit_log("delete", target_type="project", target_id=target_id)

    def _write_audit_log(self, action, project=None, target_type="project", target_id=None):
        request = self.request
        AuditLog.objects.create(
            actor=request.user if request.user.is_authenticated else None,
            action=action,
            target_type=target_type,
            target_id=target_id or str(project.pk),
            ip_address=request.META.get("REMOTE_ADDR"),
        )
