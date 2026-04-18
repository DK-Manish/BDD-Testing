from behave import given, when, then


@when("I call GetCurrentChannel")
def step_get_current_channel(context):
    context.response = context.client.post("/Commerce/GetCurrentChannel")


@when("I call GetActiveOrganization")
def step_get_active_organization(context):
    context.response = context.client.post("/Commerce/GetActiveOrganization")


@when("I activate the organization with the following details")
def step_activate_organization(context):
    row = context.table[0]
    body = {
        "externalIdentityId": row["externalIdentityId"],
        "externalIdentityIssuer": row["externalIdentityIssuer"],
        "customerId": row["customerId"]
    }
    context.response = context.client.post("/Commerce/ActivateOrganization", body=body, use_api_key=True)


@then('the response should contain a channel with an "{field}"')
def step_check_channel_field(context, field):
    data = context.response.json()
    values = data.get("value", [])
    assert len(values) > 0, "No channel data returned in response"
    assert field in values[0], f"'{field}' not found in channel response: {values[0]}"
    print(f"\n  {field}: {values[0][field]}")


@then('the response should contain an active organization with a "{field}"')
def step_check_active_org_field(context, field):
    data = context.response.json()
    entity = data.get("TSFCGetActiveOrganizationEntity", {})
    assert entity, f"'TSFCGetActiveOrganizationEntity' not found in response: {data}"
    assert field in entity, f"'{field}' not found in organization entity: {entity}"
    print(f"\n  {field}: {entity[field]}")


@then("the organization should be activated successfully")
def step_check_activation(context):
    data = context.response.json()
    is_activated = data.get("IsActivated")
    assert is_activated == "Yes", (
        f"Expected IsActivated to be 'Yes' but got '{is_activated}'. Response: {data}"
    )
    print(f"\n  CustomerAccountNumber: {data.get('CustomerAccountNumber')}")
