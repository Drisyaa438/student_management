from rest_framework import serializers
from .models import Student

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ['id', 'name', 'email', 'course', 'marks', 'status', 'created_at']
        read_only_fields = ['id', 'created_at']

    def validate_marks(self, value):
        if value < 0 or value > 100:
            raise serializers.ValidationError("Marks must be between 0 and 100.")
        return value

    def validate_status(self, value):
        allowed = [choice[0] for choice in Student.STATUS_CHOICES]
        if value not in allowed:
            raise serializers.ValidationError(f"Status must be one of: {allowed}")
        return value
