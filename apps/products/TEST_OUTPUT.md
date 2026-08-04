```python
class AddProductAPI(APIView):
    def post(self, request):
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            product = serializer.save()
            return Response(
                ProductSerializer(product).data, status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



        if not value:
        raise serializers.ValidationError("Product name is required.")

    if len(value) < 2:
        raise serializers.ValidationError(
            "Product name must be at least 2 characters long."
        )

    if Product.objects.filter(name__iexact=value).exists():
        raise serializers.ValidationError("Product with this name already exists.")

    return value
```
# 1. Add Product API: http://127.0.0.1:8001/api/products/addproducts/
## Methods: POST
## Query parameters: form-data
- Request:-
```json
{
    "name": "Laptop",
    "length": 35.50,
    "width": 25.00,
    "height": 4.50,
    "weight": 2.20,
    "price": 25000
}
```
- Response:-
```json
{
    "message": "Product added successfully.",
    "product": {
        "id": 1,
        "name": "Laptop",
        "length": "35.50",
        "width": "25.00",
        "height": "4.50",
        "weight": "2.20",
        "price": "25000.00",
        "created_at": "2026-08-04T11:13:45.852660Z",
        "updated_at": "2026-08-04T11:13:45.852733Z"
    }
}
```

# 2. get all product list: http://127.0.0.1:8001/api/products/getAllproducts/
## method : Get
## Query Parameters: no
- Response:-
```json
{
    "message": "All products retrieved successfully.",
    "data": [
        {
            "id": 1,
            "name": "Laptop",
            "length": "35.50",
            "width": "25.00",
            "height": "4.50",
            "weight": "2.20",
            "price": "25000.00",
            "created_at": "2026-08-04T11:13:45.852660Z",
            "updated_at": "2026-08-04T11:13:45.852733Z"
        },
        {
            "id": 2,
            "name": "Laptop",
            "length": "30.50",
            "width": "22.00",
            "height": "3.50",
            "weight": "2.20",
            "price": "23000.00",
            "created_at": "2026-08-04T11:30:41.815000Z",
            "updated_at": "2026-08-04T11:30:41.815029Z"
        }
    ]
}
```

# 3. Get Product by id Api: http://127.0.0.1:8001/api/products/getproduct/?product_id=2
## method: Get
## Query Parameters: params
- Request:-
```json
{
    "Product_id":2,
}
``` 
- Response:-
``` json
{
    "message": "Product retrieved successfully.",
    "data": {
        "id": 2,
        "name": "Laptop",
        "length": "30.50",
        "width": "22.00",
        "height": "3.50",
        "weight": "2.20",
        "price": "23000.00",
        "created_at": "2026-08-04T11:30:41.815000Z",
        "updated_at": "2026-08-04T11:30:41.815029Z"
    }
}
```