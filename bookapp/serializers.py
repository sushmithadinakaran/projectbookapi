from rest_framework import serializers
from .models import bookmodel


class bookserializer(serializers.ModelSerializer):
    created_by_name=serializers.CharField(source="created_by.username",read_only=True)##created by name
    class Meta:
        model=bookmodel
        fields ="__all__"

        read_only_fields=("created_by",)##who post the data

    def create(self,validated_data):##not null Constraints avoid,after validation what will show
            validated_data['created_by']=self.context['request'].user
            return bookmodel.objects.create(**validated_data)



