# AI-Assisted Box Selection System

## Overview

This project is a Django REST Framework application that recommends the most suitable shipping box for an order based on product dimensions, weight, and box constraints.

The recommendation algorithm selects the lowest-cost box that can accommodate all products in the order while satisfying dimension and weight requirements.

---

## Features

- Product Management
- Box Management
- Order Management
- Order Item Management
- AI-assisted Box Recommendation
- Input Validation
- RESTful APIs
- Unit Tests

---

## Tech Stack

- Python 3.14
- Django
- Django REST Framework
- SQLite
- Postman

---

## Project Structure

apps/
├── products/
├── boxes/
├── orders/
└── recommendation/

---

## Recommendation Algorithm

The recommendation process follows these steps:

1. Retrieve all items in an order.
2. Calculate the total weight.
3. Determine the required dimensions.
4. Filter all boxes that satisfy:
   - Internal length
   - Internal width
   - Internal height
   - Maximum weight
5. Recommend the lowest-cost suitable box.

Time Complexity: O(n + m)

where:
- n = number of order items
- m = number of available boxes

---

## Installation

```bash
git clone <repository-url>

cd box_selection_system

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt

python manage.py migrate

python manage.py runserver
```

---

## Running Tests

```bash
python manage.py test
```

---

## API Endpoints
http://127.0.0.1:8001/api/boxes/addbox/
http://127.0.0.1:8001/api/boxes/getallboxes/
http://127.0.0.1:8001/api/orders/createorder/
http://127.0.0.1:8001/api/orders/getallorder/
http://127.0.0.1:8001/api/orders/createorderitems/
http://127.0.0.1:8001/api/orders/getallorderitems/
http://127.0.0.1:8001/api/products/addproducts/
http://127.0.0.1:8001/api/products/getAllproducts/
http://127.0.0.1:8001/api/products/getproduct/?product_id=2
http://127.0.0.1:8001/api/recommendation/recommend-box/?order_id=2



---

## Screenshots
<img width="1920" height="1080" alt="recomonded box" src="https://github.com/user-attachments/assets/f120d342-ab36-4d38-99cb-5c2997901427" />
<img width="1920" height="1080" alt="get_all_boxes" src="https://github.com/user-attachments/assets/70707eda-9705-44c8-8116-7e6bd3f2f899" />
<img width="1920" height="1080" alt="add_box" src="https://github.com/user-attachments/assets/d900ce7d-96c3-42c9-87ee-5e7cb714e39d" />
<img width="1920" height="1080" alt="get_product" src="https://github.com/user-attachments/assets/aa888311-74ad-43e2-8ebf-4c6693ebd3d7" />
<img width="1920" height="1080" alt="add_product" src="https://github.com/user-attachments/assets/96136e8d-7ed8-43fe-9116-bc1fb65cb4ae" />





---

## Future Improvements

- True 3D bin packing algorithm
- Customer management
- Shipping integration
- Inventory management
