from rest_framework import serializers

from django.contrib.auth.models import User

from api.models import Songs

class UserSerializer(serializers.ModelSerializer):

    class Meta:

        model=User

        fields=["id","username","password","email"]

        read_only_fields=["id"]

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)

class SongsSerializer(serializers.ModelSerializer):

    class Meta:

        model=Songs

        fields="__all__"

        read_only_fields=["id","owner"]

    def validate(self, data):
        
        if data.get("duration")>200:

            raise serializers.ValidationError("validated time needed")
        
        film=data.get("film")

        qs=Songs.objects.filter(film=film)

        if qs.exists():

            raise serializers.ValidationError("already exists sorry....")
        
        return data

