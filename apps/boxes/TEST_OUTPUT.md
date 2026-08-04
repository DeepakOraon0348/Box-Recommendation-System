# 1. Add Box API: http://127.0.0.1:8001/api/boxes/addbox/

## Method: POST
## Query Parameters: JSON
- Request:-
```json
{
    "name": "Large Box",
    "internal_length": 50.00,
    "internal_width": 40.00,
    "internal_height": 25.00,
    "max_weight": 10.00,
    "cost": 120.00
}
```
- Response:-
```json
{
    "message": "Box added successfully.",
    "box": {
        "id": 3,
        "name": "Large Box",
        "internal_length": "50.00",
        "internal_width": "40.00",
        "internal_height": "25.00",
        "max_weight": "10.00",
        "cost": "120.00",
        "created_at": "2026-08-04T15:16:58.477540Z",
        "updated_at": "2026-08-04T15:16:58.477988Z"
    }
}
```
# 2. get all boxes API: http://127.0.0.1:8001/api/boxes/getallboxes/

## method: Get,
## Query Paramaters: no
- Response:-
```json
{
    "message": "All boxes retrieved successfully.",
    "data": [
        {
            "id": 1,
            "name": "Small Box",
            "internal_length": "20.00",
            "internal_width": "15.00",
            "internal_height": "10.00",
            "max_weight": "2.00",
            "cost": "40.00",
            "created_at": "2026-08-04T14:27:17.637740Z",
            "updated_at": "2026-08-04T14:27:17.637787Z"
        },
        {
            "id": 2,
            "name": "Medium Box",
            "internal_length": "35.00",
            "internal_width": "25.00",
            "internal_height": "15.00",
            "max_weight": "5.00",
            "cost": "70.00",
            "created_at": "2026-08-04T14:54:16.892903Z",
            "updated_at": "2026-08-04T14:54:16.892961Z"
        },
        {
            "id": 3,
            "name": "Large Box",
            "internal_length": "50.00",
            "internal_width": "40.00",
            "internal_height": "25.00",
            "max_weight": "10.00",
            "cost": "120.00",
            "created_at": "2026-08-04T15:16:58.477540Z",
            "updated_at": "2026-08-04T15:16:58.477988Z"
        },
        {
            "id": 4,
            "name": "Extra Large Box",
            "internal_length": "70.00",
            "internal_width": "50.00",
            "internal_height": "40.00",
            "max_weight": "20.00",
            "cost": "180.00",
            "created_at": "2026-08-04T15:18:17.260830Z",
            "updated_at": "2026-08-04T15:18:17.261137Z"
        },
        {
            "id": 5,
            "name": "Jumbo Box",
            "internal_length": "100.00",
            "internal_width": "80.00",
            "internal_height": "60.00",
            "max_weight": "35.00",
            "cost": "250.00",
            "created_at": "2026-08-04T15:18:39.672601Z",
            "updated_at": "2026-08-04T15:18:39.672666Z"
        },
        {
            "id": 6,
            "name": "Laptop Box",
            "internal_length": "35.50",
            "internal_width": "25.00",
            "internal_height": "4.50",
            "max_weight": "3.00",
            "cost": "55.00",
            "created_at": "2026-08-04T15:18:55.701202Z",
            "updated_at": "2026-08-04T15:18:55.701250Z"
        },
        {
            "id": 7,
            "name": "Budget Medium Box",
            "internal_length": "40.00",
            "internal_width": "30.00",
            "internal_height": "20.00",
            "max_weight": "5.00",
            "cost": "65.00",
            "created_at": "2026-08-04T15:19:15.154785Z",
            "updated_at": "2026-08-04T15:19:15.155053Z"
        },
        {
            "id": 8,
            "name": "Premium Medium Box",
            "internal_length": "40.00",
            "internal_width": "30.00",
            "internal_height": "20.00",
            "max_weight": "5.00",
            "cost": "90.00",
            "created_at": "2026-08-04T15:19:31.518735Z",
            "updated_at": "2026-08-04T15:19:31.518768Z"
        },
        {
            "id": 9,
            "name": "Heavy Duty Box",
            "internal_length": "60.00",
            "internal_width": "60.00",
            "internal_height": "60.00",
            "max_weight": "50.00",
            "cost": "300.00",
            "created_at": "2026-08-04T15:19:46.800389Z",
            "updated_at": "2026-08-04T15:19:46.800494Z"
        },
        {
            "id": 10,
            "name": "Small Box1",
            "internal_length": "25.00",
            "internal_width": "20.00",
            "internal_height": "15.00",
            "max_weight": "3.00",
            "cost": "45.00",
            "created_at": "2026-08-04T15:20:51.887785Z",
            "updated_at": "2026-08-04T15:20:51.887872Z"
        }
    ]
}

```
