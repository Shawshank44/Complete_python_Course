from rest_framework import serializers
from .models import Blog, Comment


class CommentSerializer(serializers.ModelSerializer):
	class Meta:
		model = Comment
		fields = '__all__'

class BlogSerializer(serializers.ModelSerializer):
	comments = CommentSerializer(many=True, read_only=True) # Nested serializers (this variable name must match models.ForeignKey's related_name)
	class Meta:
		model = Blog
		fields = '__all__'
