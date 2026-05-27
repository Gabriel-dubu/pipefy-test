from app.core.config import settings

CREATE_CARD_MUTATION = """
mutation CreateCard(
    $pipeId: ID!,
    $title: String!,
    $email: String!,
    $patrimonyValue: Float!
    ) {
        createCard(input: {
            pipe_id: $pipeId,
            title: $title,
            fields_attributes: [
                {
                    field_id: "email",
                    field_value: $email
                },
                {
                    field_id: "patrimony_value",
                    field_value: $patrimonyValue
                }
            ]
        }){
            card {
                id
                title
            }
        }
    }
"""

UPDATE_CARD_MUTATION = """
mutation UpdateCardField(
    $cardId: ID!,
    $fieldId: String!,
    $fieldValue: String!
) {
    updateCardField(input: {
        card_id: $cardId,
        field_id: $fieldId,
        new_value: $fieldValue
    }) {
        card {
            id
        }
    }
}
"""

def build_create_card_payload(client):
    return {
        'query': CREATE_CARD_MUTATION,
        'variables': {
            'pipeId': settings.PIPEFY_PIPE_ID,
            'title': client.client_name,
            'email': client.client_email,
            'patrimonyValue': client.patrimony_value
        }
    }

def build_update_card_payload(
    card_id: str,
    field_id: str,
    new_value: str
):
    return{
        'query': UPDATE_CARD_MUTATION,
        'variables': {
            'cardId': card_id,
            'fieldId': field_id,
            'newValue': new_value
        }
    }