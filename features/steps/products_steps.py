from behave import when, then


@when('I search products with basic search using condition "{condition}"')
def step_search_basic(context, condition):
    body = {"productSearchCriteria": {"SearchCondition": condition}}
    context.response = context.client.post(
        "/Commerce/Products/SearchProductsBasic",
        body=body,
        use_channel_id=True,
        params={"$top": 10, "$skip": 0}
    )


@when('I search products with extended search using condition "{condition}"')
def step_search_extended(context, condition):
    body = {"productSearchCriteria": {"SearchCondition": condition}}
    context.response = context.client.post(
        "/Commerce/Products/SearchProductsExtended",
        body=body,
        use_channel_id=True,
        params={"$top": 10, "$skip": 0}
    )


@when("I get basic product details for record id {record_id:d}")
def step_get_basic_details(context, record_id):
    body = {"searchCriteria": {"Id": record_id}}
    context.response = context.client.post(
        "/Commerce/Products/GetBasicProductDetailsById",
        body=body,
        use_channel_id=True
    )


@when("I get extended product details for record id {record_id:d}")
def step_get_extended_details(context, record_id):
    body = {"productSearchCriteria": {"Id": record_id}}
    context.response = context.client.post(
        "/Commerce/Products/GetExtendedProductDetailsById",
        body=body,
        use_accept_language=True
    )


@when('I search products by criteria using condition "{condition}"')
def step_search_by_criteria(context, condition):
    body = {"searchCriteria": {"SearchCondition": condition}}
    context.response = context.client.post(
        "/Commerce/Products/SearchByCriteria",
        body=body,
        use_channel_id=True,
        use_accept_language=True,
        params={"$top": 1, "$count": "true"}
    )


@when('I search by product number "{product_number}"')
def step_search_by_product_number(context, product_number):
    body = {"ProductNumber": product_number}
    context.response = context.client.post(
        "/Commerce/Products/SearchByProductNumber",
        body=body,
        use_channel_id=True
    )


@when("I get availability classification for product id {product_id:d}")
def step_get_availability(context, product_id):
    body = {"ProductId": product_id}
    context.response = context.client.post(
        "/Commerce/Products/GetProductAvailabilityClassification",
        body=body
    )


@when("I get scale pricing for product id {product_id:d}")
def step_get_scale_pricing(context, product_id):
    context.response = context.client.post(
        f"/Commerce/Products({product_id})/GetScalePricing"
    )


@when("I get units of measure for product id {product_id:d}")
def step_get_uom(context, product_id):
    body = {"productId": product_id}
    context.response = context.client.post(
        "/Commerce/Products/GetProductUnitsOfMeasure",
        body=body,
        params={"$top": 10, "$skip": 0}
    )


# --- Assertions ---

@then("the product search results should not be empty")
def step_results_not_empty(context):
    data = context.response.json()
    values = data.get("value", [])
    assert len(values) > 0, f"Expected products in 'value' but got empty list. Response: {data}"


@then('the first product should have "{field}" equal to "{expected}"')
def step_first_product_field_equals(context, field, expected):
    data = context.response.json()
    first = data.get("value", [])[0]
    actual = first.get(field)
    assert str(actual) == expected, (
        f"Expected {field} to be '{expected}' but got '{actual}'"
    )


@then('the first product should have a "{field}" field')
def step_first_product_has_field(context, field):
    data = context.response.json()
    first = data.get("value", [])[0]
    assert field in first, f"'{field}' not found in first product: {list(first.keys())}"


@then('the product response should have "{field}" equal to {expected:d}')
def step_product_field_equals_int(context, field, expected):
    data = context.response.json()
    actual = data.get(field)
    assert actual == expected, f"Expected {field} to be {expected} but got {actual}"


@then('the product response should have "{field}" equal to "{expected}"')
def step_product_field_equals_str(context, field, expected):
    data = context.response.json()
    actual = data.get(field)
    assert str(actual) == expected, f"Expected {field} to be '{expected}' but got '{actual}'"


@then('the product response should have an "{field}" field')
def step_product_has_field(context, field):
    data = context.response.json()
    assert field in data, f"'{field}' not found in response: {list(data.keys())}"


@then('the product response should have a non-empty "{field}" list')
def step_product_field_not_empty_list(context, field):
    data = context.response.json()
    value = data.get(field, [])
    assert isinstance(value, list) and len(value) > 0, (
        f"Expected '{field}' to be a non-empty list but got: {value}"
    )


@then("the search count should be at least 1")
def step_search_count_at_least_one(context):
    data = context.response.json()
    count = data.get("@odata.count", 0)
    assert count >= 1, f"Expected @odata.count >= 1 but got {count}"


@then("the availability results should not be empty")
def step_availability_not_empty(context):
    data = context.response.json()
    results = data.get("TSFCAggregatedProductInventoryAvailabilities", [])
    assert len(results) > 0, f"Expected availability results but got empty list. Response: {data}"


@then('the first availability result should have a "{field}"')
def step_availability_has_field(context, field):
    data = context.response.json()
    first = data.get("TSFCAggregatedProductInventoryAvailabilities", [])[0]
    assert field in first, f"'{field}' not found in availability result: {first}"
    print(f"\n  {field}: {first[field]}")


@then("the scale pricing results should not be empty")
def step_scale_pricing_not_empty(context):
    data = context.response.json()
    values = data.get("value", [])
    assert len(values) > 0, f"Expected scale pricing tiers but got empty list. Response: {data}"


@then('each scale pricing tier should have a "{field1}" and "{field2}"')
def step_scale_pricing_fields(context, field1, field2):
    data = context.response.json()
    for tier in data.get("value", []):
        assert field1 in tier, f"'{field1}' missing in tier: {tier}"
        assert field2 in tier, f"'{field2}' missing in tier: {tier}"


@then("the units of measure results should not be empty")
def step_uom_not_empty(context):
    data = context.response.json()
    values = data.get("value", [])
    assert len(values) > 0, f"Expected units of measure but got empty list. Response: {data}"


@then('the first unit should have a "{field}"')
def step_uom_has_field(context, field):
    data = context.response.json()
    first = data.get("value", [])[0]
    assert field in first, f"'{field}' not found in first unit: {first}"
    print(f"\n  {field}: {first[field]}")
