# 1. Create Order api : http://127.0.0.1:8001/api/orders/createorder/
## Method: POST, 
## Query parameters: no
- Response
```json
{
    "message": "Order created successfully",
    "order_id": 3
}
```

# 2. Get All Orders  API: http://127.0.0.1:8001/api/orders/getallorder/
## Method: Get
## querry parameters: no
- Response:-
```json
{
    "message": "All orders",
    "data": [
        {
            "id": 1,
            "total_amount": "0.00",
            "created_at": "2026-08-04T17:04:45.247988Z",
            "updated_at": "2026-08-04T17:04:45.248066Z"
        },
        {
            "id": 2,
            "total_amount": "0.00",
            "created_at": "2026-08-04T18:16:37.719283Z",
            "updated_at": "2026-08-04T18:16:37.720333Z"
        }
    ]
}
```

# 3. Create OrderItems API: http://127.0.0.1:8001/api/orders/createorderitems/
## Method: form-data
## Query-Parametes: form-data
- Request:-
```json
{
    "order":2,
    "product":2, 
    "quantity":1,
    "unit_price":25000,
}
```
- Response:-
```json
{
    "message": "Order item created successfully",
    "order_item": {
        "id": 3,
        "quantity": 1,
        "unit_price": "25000.00",
        "order": 2,
        "product": 2
    }
}
```

# 4. Get All Order items: http://127.0.0.1:8001/api/orders/getallorderitems/
## Method: Get
## Query Parameters: no
- Request
```json
{
    "message": "all orders items",
    "data": [
        {
            "id": 1,
            "quantity": 1,
            "unit_price": "25000.00",
            "order": 1,
            "product": 1
        },
        {
            "id": 2,
            "quantity": 1,
            "unit_price": "25000.00",
            "order": 2,
            "product": 1
        },
        {
            "id": 3,
            "quantity": 1,
            "unit_price": "25000.00",
            "order": 2,
            "product": 2
        }
    ]
}
```