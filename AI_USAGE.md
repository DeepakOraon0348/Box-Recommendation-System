
# AI USEGE
## I hve use only Chat.GPT for project becouse it is small project, other wise allways use Cloude AI

- ChatGPT( GPT-5.5)

## Prompts Used

- what do you mean by this is error django.core.exceptions.ImproperlyConfigured: Cannot import 'boxes'. Check that 'apps.boxes.apps.BoxesConfig.name' is correct.

- Response messge:- This error means Django cannot find your app because the app configuration is incorrect.

The error:

django.core.exceptions.ImproperlyConfigured:
Cannot import 'boxes'.
Check that 'apps.boxes.apps.BoxesConfig.name' is correct.

usually happens because of the name attribute in apps.py.

Step 1: Check apps/boxes/apps.py

If your project structure is:

box_selection_system/
│
├── apps/
│   ├── boxes/
│   │   ├── apps.py
│   │   └── ...

Then apps.py should be:

from django.apps import AppConfig


class BoxesConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.boxes"

❌ Wrong

name = "boxes"

✅ Correct

name = "apps.boxes"
Step 2: Check INSTALLED_APPS

In config/settings.py:

INSTALLED_APPS = [
    ...
    "apps.boxes",
]

or

INSTALLED_APPS = [
    ...
    "apps.boxes.apps.BoxesConfig",
]

Both work.

Step 3: Check Folder Structure

It should look like:

box_selection_system/
│
├── apps/
│   ├── __init__.py
│   ├── boxes/
│   │   ├── __init__.py
│   │   ├── apps.py
│   │   ├── models.py
│   │   └── ...

Make sure there is an __init__.py file in both:

apps/
apps/boxes/
Step 4: How did you create the app?

If you used:

python manage.py startapp boxes apps/boxes

Django often generates:

name = "boxes"

You must change it manually to:

name = "apps.boxes"

because your app is inside the apps package.

Please share these two files so I can pinpoint the exact issue:
apps/boxes/apps.py
config/settings.py (only the INSTALLED_APPS section is enough)

## Usege Prompt
- what do you mean by this error ModuleNotFoundError: No module named 'boxes'

- This error means Python is trying to import a module named boxes, but it doesn't exist at that location.

ModuleNotFoundError: No module named 'boxes'
Why does it happen?

Suppose your project structure is:

box_selection_system/
│
├── apps/
│   ├── __init__.py
│   ├── boxes/
│   │   ├── __init__.py
│   │   ├── models.py
│   │   └── ...
│
├── config/
└── manage.py

Here, the app's full Python path is:

apps.boxes

Not

boxes
Common Causes
1. Wrong import

❌ Wrong

from boxes.models import Box

✅ Correct

from apps.boxes.models import Box
2. Wrong INSTALLED_APPS

❌ Wrong

INSTALLED_APPS = [
    "boxes",
]

✅ Correct

INSTALLED_APPS = [
    "apps.boxes",
]

or

INSTALLED_APPS = [
    "apps.boxes.apps.BoxesConfig",
]
3. Wrong apps.py

❌ Wrong

class BoxesConfig(AppConfig):
    name = "boxes"

✅ Correct

class BoxesConfig(AppConfig):
    name = "apps.boxes"
4. Wrong URL include

❌ Wrong

include("boxes.urls")

✅ Correct

include("apps.boxes.urls")
How to Fix It

Search your project for boxes and check if it's being used incorrectly. Replace any occurrence like:

boxes

with:

apps.boxes

where appropriate (imports, INSTALLED_APPS, include(), apps.py, etc.).

If you're still getting the error, paste these files:
apps/boxes/apps.py
config/settings.py (INSTALLED_APPS only)
config/urls.py

I'll identify the exact line causing the problem.

## Usege Prompt:-
- give me some test case for test

- For a hiring assignment, they don't expect 100 test cases. They expect meaningful test cases that cover valid input, invalid input, and edge cases.

Product API Test Cases
Test Case	Input	Expected Result
Create Product Successfully	Valid product data	201 Created
Empty Product Name	name=""	400 Bad Request
Duplicate Product Name	Existing product name	400 Bad Request
Name With Spaces	" Laptop "	Product created with trimmed name (if you strip it)
Negative Length	length=-10	400 Bad Request
Zero Length	length=0	400 Bad Request
Negative Width	width=-5	400 Bad Request
Zero Height	height=0	400 Bad Request
Negative Weight	weight=-2	400 Bad Request
Zero Weight	weight=0	400 Bad Request
Missing Required Field	Omit weight	400 Bad Request
Decimal Values	length=12.50	201 Created
Example Test Data
✅ Valid Request
{
    "name": "Laptop",
    "length": 35.50,
    "width": 25.00,
    "height": 4.50,
    "weight": 2.20
}

Expected

Status Code: 201 Created
❌ Empty Name
{
    "name": "",
    "length": 35,
    "width": 25,
    "height": 4,
    "weight": 2
}

Expected

{
    "name": [
        "Product name is required."
    ]
}
❌ Duplicate Name

Suppose "Laptop" already exists.

{
    "name": "Laptop",
    "length": 30,
    "width": 20,
    "height": 5,
    "weight": 2
}

Expected

{
    "name": [
        "Product with this name already exists."
    ]
}
❌ Negative Weight
{
    "name": "Mouse",
    "length": 10,
    "width": 5,
    "height": 4,
    "weight": -1
}

Expected

{
    "weight": [
        "Weight must be greater than 0."
    ]
}
❌ Zero Length
{
    "name": "Bottle",
    "length": 0,
    "width": 5,
    "height": 20,
    "weight": 1
}

Expected

{
    "length": [
        "Length must be greater than 0."
    ]
}
Recommended tests.py

Create test methods like:

class ProductAPITest(APITestCase):

    def test_create_product_success(self):
        pass

    def test_product_name_required(self):
        pass

    def test_duplicate_product_name(self):
        pass

    def test_invalid_length(self):
        pass

    def test_invalid_width(self):
        pass

    def test_invalid_height(self):
        pass

    def test_invalid_weight(self):
        pass

    def test_missing_required_fields(self):
        pass

    def test_decimal_values_are_accepted(self):
        pass
My recommendation for the whole assignment

Aim for around 15–20 total tests:

Product: 8–10 tests
Box: 5–6 tests
Recommendation Service: 6–8 tests (this is the most important part)

The recommendation service tests will likely carry the most weight because they verify the core business logic, which is the main objective of the assignment.

## Usege Prompt:-
- 