from django import tasks
from rest_framework import generics, permissions
from rest_framework.exceptions import PermissionDenied
from .models import Task
from .serializers import TaskSerializer


class TaskListCreateView(generics.ListCreateAPIView):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role == "admin":
            tasks = Task.objects.all().order_by("-created_at")
        else:
            tasks = Task.objects.filter(owner=user).order_by("-created_at")
        return tasks

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class TaskDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = Task.objects.all()

    def get_object(self):
        obj = super().get_object()

        if obj.owner != self.request.user and self.request.user.role != "admin":
            raise PermissionDenied("You are not allowed to access this task")

        return obj
