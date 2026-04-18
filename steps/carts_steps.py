from behave import given, when, then


@given("the ESHOP API is available")
def step_api_available(context):
    assert context.client is not None, "API client is not initialised"


@given('a new cart has been created with comment "{comment}" and requisition "{requisition}"')
def step_create_cart_background(context, comment, requisition):
    body = {
        "Comment": comment,
        "CustomerRequisition": requisition,
        "TSFCCartCreatedBy": "BDD Tester",
        "TSFCNote": "BDD Test"
    }
    response = context.client.post("/Commerce/Carts/CreateCart", body=body)
    assert response.status_code == 200, (
        f"Cart creation failed with status {response.status_code}: {response.text}"
    )
    context.cart_id = response.json().get("Id")
    assert context.cart_id, "Cart Id was not returned in CreateCart response"


@when('I create a new cart with comment "{comment}" and requisition "{requisition}"')
def step_create_cart(context, comment, requisition):
    body = {
        "Comment": comment,
        "CustomerRequisition": requisition,
        "TSFCCartCreatedBy": "BDD Tester",
        "TSFCNote": "BDD Test"
    }
    context.response = context.client.post("/Commerce/Carts/CreateCart", body=body)


@when('I add a cart line with item "{item_id}" quantity {quantity:d} and comment "{comment}"')
def step_add_cart_line(context, item_id, quantity, comment):
    assert context.cart_id, "No cart Id available — ensure a cart was created first"
    body = {
        "cartLines": [
            {
                "ItemId": item_id,
                "Quantity": quantity,
                "Comment": comment
            }
        ]
    }
    path = f"/Commerce/Carts('{context.cart_id}')/AddCartLinesByItemId"
    context.response = context.client.post(path, body=body)


@then("the response status should be {status_code:d}")
def step_check_status(context, status_code):
    actual = context.response.status_code
    assert actual == status_code, (
        f"Expected status {status_code} but got {actual}.\nResponse: {context.response.text}"
    )


@then("the response should contain a cart Id")
def step_check_cart_id(context):
    data = context.response.json()
    cart_id = data.get("Id")
    assert cart_id, f"No 'Id' found in response: {data}"
    context.cart_id = cart_id
    print(f"\n  Cart Id: {cart_id}")


@then('the cart lines should contain item "{item_id}"')
def step_check_cart_lines(context, item_id):
    data = context.response.json()
    cart_lines = data.get("CartLines", [])
    item_ids = [line.get("ItemId") for line in cart_lines]
    assert item_id in item_ids, (
        f"Item '{item_id}' not found in CartLines. Found: {item_ids}"
    )
    print(f"\n  CartLines: {cart_lines}")
