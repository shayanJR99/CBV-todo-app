from django.contrib.auth import get_user_model
from django.utils import timezone
from rest_framework import serializers
from todo.models import Todo


class TodoSerializer(serializers.ModelSerializer):
    single = serializers.SerializerMethodField()

    class Meta:
        model = Todo
        fields = [
            "id",
            "user",
            "title",
            "description",
            "completed",
            "created_at",
            "single",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at", "user"]

    def get_single(self, obj):
        # بررسی اینکه آیا درخواست برای تک‌محصول (Detail) است یا لیست
        return isinstance(self.instance, Todo)

    def create(self, validated_data):
        validated_data["user"] = self.context["request"].user
        return super().create(validated_data)
