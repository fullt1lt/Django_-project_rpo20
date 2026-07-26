from rest_framework import serializers
from victoria.models import Product, Category


class ProductSerializer(serializers.Serializer):
    title = serializers.CharField(max_length=20)
    description = serializers.CharField()
    price = serializers.DecimalField(max_digits=8, decimal_places=2)
    quantity = serializers.IntegerField()
    isStock = serializers.BooleanField(default=True)
    # image = serializers.ImageField()
    category_id = serializers.CharField()
    review_id = serializers.CharField(required=False)
    create_at = serializers.DateTimeField(read_only=True)
    update_at = serializers.DateTimeField(read_only=True)

    def create(self, validated_data):
        category_id = validated_data.pop("category_id")
        try:
            category = Category.objects.get(id=int(category_id))
        except Category.DoesNotExist:
            raise serializers.ValidationError("Такой категории нет!")
        return Product.objects.create(**validated_data, category_id=category)

    def update(self, instance, validated_data):
        title = validated_data.pop("title")
        description = validated_data.pop("description")
        instance.title = title
        instance.description = description
        instance.save()
        return instance


class CategorySerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Category
        fields = ["id", "title"]