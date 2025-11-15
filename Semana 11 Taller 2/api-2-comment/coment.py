def lambda_handler_2(event, context):
    # Extraer los parámetros del evento
    tenant_id = event.get('tenant_id')
    text = event.get('text')

    # Imprimir los valores
    print(f"Tenant ID: {tenant_id}")
    print(f"Texto recibido: {text}")

    # (Opcional) devolver una respuesta
    return {
        'statusCode': 200,
        'body': f"Recibido tenant_id={tenant_id}, texto={text}"
    }
