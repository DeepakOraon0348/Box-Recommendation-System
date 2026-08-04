# 1. Recomonnded box api:http://127.0.0.1:8001/api/recommendation/recommend-box/?order_id=2
## Method: get,
## query parameters: params
- Request:-
```json
{
    "order_id":2,
}
```
- Response:-
```json
{
    "message": "Recommended box found.",
    "recommended_box": {
        "id": 7,
        "name": "Budget Medium Box",
        "internal_length": "40.00",
        "internal_width": "30.00",
        "internal_height": "20.00",
        "max_weight": "5.00",
        "cost": "65.00",
        "created_at": "2026-08-04T15:19:15.154785Z",
        "updated_at": "2026-08-04T15:19:15.155053Z"
    }
}
```