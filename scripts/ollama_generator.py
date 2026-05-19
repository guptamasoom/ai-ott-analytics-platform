import ollama

# ---------------------------------------------------
# GENERATE RESPONSE
# ---------------------------------------------------

def generate_response(prompt):

    response = ollama.chat(

        model='phi3',

        messages=[

            {
                'role': 'user',

                'content': prompt
            }

        ]

    )

    return response['message']['content']