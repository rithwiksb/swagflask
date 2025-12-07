"""
Example showing how to use SwaggerUI with auto-filled examples in Swagger UI.
This demonstrates the FastAPI-like experience with pre-filled JSON fields.
"""

from flask import Flask, jsonify, request
from swagflask import SwaggerUI

app = Flask(__name__)
swagger = SwaggerUI(
    app,
    title="API with Auto-Fill Examples",
    version="1.0.0",
    description="Demonstrating auto-filled JSON examples like FastAPI"
)


@app.route('/items', methods=['POST'])
@swagger.doc({
    'summary': 'Create an item',
    'description': 'Create a new item with auto-filled example data',
    'requestBody': {
        'required': True,
        'content': {
            'application/json': {
                'schema': SwaggerUI.schema(
                    properties={
                        'name': {
                            'type': 'string',
                            'description': 'Item name',
                            'example': 'Laptop'
                        },
                        'price': {
                            'type': 'number',
                            'format': 'float',
                            'description': 'Item price in USD',
                            'example': 999.99
                        },
                        'category': {
                            'type': 'string',
                            'description': 'Item category',
                            'example': 'Electronics'
                        },
                        'in_stock': {
                            'type': 'boolean',
                            'description': 'Whether item is in stock',
                            'example': True
                        },
                        'tags': {
                            'type': 'array',
                            'items': {'type': 'string'},
                            'description': 'Item tags',
                            'example': ['tech', 'computers', 'portable']
                        }
                    },
                    required=['name', 'price'],
                    example={
                        'name': 'Laptop',
                        'price': 999.99,
                        'category': 'Electronics',
                        'in_stock': True,
                        'tags': ['tech', 'computers', 'portable']
                    }
                )
            }
        }
    },
    'responses': {
        '201': {
            'description': 'Item created successfully',
            'content': {
                'application/json': {
                    'schema': SwaggerUI.schema(
                        properties={
                            'id': {'type': 'integer', 'example': 123},
                            'name': {'type': 'string', 'example': 'Laptop'},
                            'price': {'type': 'number', 'example': 999.99},
                            'category': {'type': 'string', 'example': 'Electronics'},
                            'in_stock': {'type': 'boolean', 'example': True},
                            'tags': {
                                'type': 'array',
                                'items': {'type': 'string'},
                                'example': ['tech', 'computers', 'portable']
                            },
                            'created_at': {'type': 'string', 'format': 'date-time', 'example': '2025-12-07T11:30:00Z'}
                        },
                        example={
                            'id': 123,
                            'name': 'Laptop',
                            'price': 999.99,
                            'category': 'Electronics',
                            'in_stock': True,
                            'tags': ['tech', 'computers', 'portable'],
                            'created_at': '2025-12-07T11:30:00Z'
                        }
                    )
                }
            }
        },
        '400': {'description': 'Invalid input'}
    }
})
def create_item():
    """Create a new item with all the example data pre-filled in Swagger UI."""
    data = request.get_json()
    
    if not data or 'name' not in data or 'price' not in data:
        return jsonify({'error': 'Name and price are required'}), 400
    
    from datetime import datetime
    item = {
        'id': 123,
        'created_at': datetime.utcnow().isoformat() + 'Z',
        **data
    }
    
    return jsonify(item), 201


@app.route('/users', methods=['POST'])
@swagger.doc({
    'summary': 'Register a user',
    'requestBody': {
        'required': True,
        'content': {
            'application/json': {
                'schema': SwaggerUI.schema(
                    properties={
                        'username': {'type': 'string', 'minLength': 3, 'example': 'johndoe'},
                        'email': {'type': 'string', 'format': 'email', 'example': 'john@example.com'},
                        'password': {'type': 'string', 'format': 'password', 'minLength': 8, 'example': 'SecurePass123!'},
                        'full_name': {'type': 'string', 'example': 'John Doe'},
                        'age': {'type': 'integer', 'minimum': 18, 'example': 25}
                    },
                    required=['username', 'email', 'password'],
                    example={
                        'username': 'johndoe',
                        'email': 'john@example.com',
                        'password': 'SecurePass123!',
                        'full_name': 'John Doe',
                        'age': 25
                    }
                )
            }
        }
    },
    'responses': {
        '201': {
            'description': 'User registered successfully',
            'content': {
                'application/json': {
                    'schema': SwaggerUI.schema(
                        properties={
                            'id': {'type': 'integer', 'example': 456},
                            'username': {'type': 'string', 'example': 'johndoe'},
                            'email': {'type': 'string', 'example': 'john@example.com'},
                            'full_name': {'type': 'string', 'example': 'John Doe'},
                            'created_at': {'type': 'string', 'example': '2025-12-07T11:30:00Z'}
                        }
                    )
                }
            }
        }
    }
})
def register_user():
    """Register a new user with example data."""
    data = request.get_json()
    return jsonify({'id': 456, 'username': data.get('username'), 'email': data.get('email')}), 201


if __name__ == '__main__':
    print("\n🚀 Flask app with auto-filled examples!")
    print("📚 Visit http://127.0.0.1:5002/docs")
    print("✨ Try the 'Create an item' or 'Register a user' endpoints - JSON fields are pre-filled!\n")
    app.run(debug=True, port=5002)
