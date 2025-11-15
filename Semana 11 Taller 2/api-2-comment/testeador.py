from coment import lambda_handler_2

event = {
    'tenant_id': 'UTEC123',
    'text': 'Hola desde mi primera lambda'
}
lambda_handler_2(event, None)
