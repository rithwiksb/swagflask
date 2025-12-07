"""
Example Flask application demonstrating SwagFlask usage.
"""

from flask import Flask, jsonify, request
from swagflask import SwaggerUI

app = Flask(__name__)

# Initialize SwaggerUI
swagger = SwaggerUI(
    app,
    title="My Awesome API",
    version="1.0.0",
    description="A sample Flask API with Swagger UI documentation"
)


@app.route('/')
def home():
    """Get API information."""
    return jsonify({
        'name': 'My Awesome API',
        'version': '1.0.0',
        'docs': '/docs'
    })


@app.route('/users', methods=['GET'])
@swagger.doc({
    'summary': 'Get all users',
    'description': 'Returns a list of all users in the system',
    'responses': {
        '200': {
            'description': 'List of users',
            'content': {
                'application/json': {
                    'schema': {
                        'type': 'array',
                        'items': {
                            'type': 'object',
                            'properties': {
                                'id': {'type': 'integer'},
                                'name': {'type': 'string'},
                                'email': {'type': 'string'}
                            }
                        }
                    }
                }
            }
        }
    }
})
def get_users():
    """Get all users."""
    return jsonify([
        {'id': 1, 'name': 'John Doe', 'email': 'john@example.com'},
        {'id': 2, 'name': 'Jane Smith', 'email': 'jane@example.com'}
    ])


@app.route('/users/<int:user_id>', methods=['GET'])
@swagger.doc({
    'summary': 'Get user by ID',
    'description': 'Returns a single user by their ID',
    'parameters': [{
        'name': 'user_id',
        'in': 'path',
        'required': True,
        'schema': {'type': 'integer'},
        'description': 'The ID of the user to retrieve'
    }],
    'responses': {
        '200': {
            'description': 'User found',
            'content': {
                'application/json': {
                    'schema': {
                        'type': 'object',
                        'properties': {
                            'id': {'type': 'integer'},
                            'name': {'type': 'string'},
                            'email': {'type': 'string'}
                        }
                    }
                }
            }
        },
        '404': {
            'description': 'User not found'
        }
    }
})
def get_user(user_id):
    """Get user by ID."""
    # Mock data
    users = {
        1: {'id': 1, 'name': 'John Doe', 'email': 'john@example.com'},
        2: {'id': 2, 'name': 'Jane Smith', 'email': 'jane@example.com'}
    }
    
    user = users.get(user_id)
    if user:
        return jsonify(user)
    return jsonify({'error': 'User not found'}), 404


@app.route('/users', methods=['POST'])
@swagger.doc({
    'summary': 'Create a new user',
    'description': 'Creates a new user in the system',
    'requestBody': {
        'required': True,
        'content': {
            'application/json': {
                'schema': SwaggerUI.schema(
                    properties={
                        'name': {'type': 'string', 'description': 'User full name', 'example': 'John Doe'},
                        'email': {'type': 'string', 'format': 'email', 'description': 'User email address', 'example': 'john@example.com'},
                        'age': {'type': 'integer', 'description': 'User age', 'example': 30}
                    },
                    required=['name', 'email'],
                    example={
                        'name': 'John Doe',
                        'email': 'john@example.com',
                        'age': 30
                    }
                )
            }
        }
    },
    'responses': {
        '201': {
            'description': 'User created successfully',
            'content': {
                'application/json': {
                    'schema': SwaggerUI.schema(
                        properties={
                            'id': {'type': 'integer', 'example': 3},
                            'name': {'type': 'string', 'example': 'John Doe'},
                            'email': {'type': 'string', 'example': 'john@example.com'},
                            'age': {'type': 'integer', 'example': 30}
                        },
                        example={
                            'id': 3,
                            'name': 'John Doe',
                            'email': 'john@example.com',
                            'age': 30
                        }
                    )
                }
            }
        },
        '400': {
            'description': 'Invalid input'
        }
    }
})
def create_user():
    """Create a new user."""
    data = request.get_json()
    
    if not data or 'name' not in data or 'email' not in data:
        return jsonify({'error': 'Name and email are required'}), 400
    
    # Mock creation
    new_user = {
        'id': 3,
        'name': data['name'],
        'email': data['email'],
        'age': data.get('age')
    }
    
    return jsonify(new_user), 201


@app.route('/products', methods=['GET'])
def get_products():
    """
    Get all products.
    This endpoint doesn't use the @swagger.doc decorator,
    so SwagFlask will auto-generate basic documentation from the function.
    """
    return jsonify([
        {'id': 1, 'name': 'Laptop', 'price': 999.99},
        {'id': 2, 'name': 'Mouse', 'price': 29.99}
    ])


if __name__ == '__main__':
    print("\n🚀 Starting Flask app with SwagFlask!")
    print("📚 Swagger UI available at: http://127.0.0.1:5000/docs")
    print("📄 OpenAPI spec available at: http://127.0.0.1:5000/openapi.json\n")
    app.run(debug=True, port=5000)
