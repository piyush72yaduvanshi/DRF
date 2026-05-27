from rest_framework import serializers
from .models import Color, Person



class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(max_length=100)

class ColorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Color
        fields = ['color_name']

class PeopleSerializer(serializers.ModelSerializer):
    color = ColorSerializer(read_only=True)
    #methods in the serializer
    country = serializers.SerializerMethodField()
    class Meta:
        model = Person
        fields = '__all__'
        #for exclude the field we can use exclude instead of fields
        #exclude = ['email']
        
        #for read only field we can use read_only_fields
        #read_only_fields = ['name']
        
        #read all fields
        #fields = '__all__'
        
        #for extra field
        #extra_kwargs = {
        #    'name': {'required': False},
        #}
        
        
        # depth = 1     {depth is used to show the related field data in the response}
    def get_country(self, obj):
            return "India"    
        
        
        
        #for validation
        
        
    # def validate(self, data):
    #     if data['age'] < 18:
    #         raise serializers.ValidationError("Age must be greater than 18")
    #     return data
    
    def validate_age(self, age):
        if age < 18:
            raise serializers.ValidationError("Age must be greater than 18")
        return age
    