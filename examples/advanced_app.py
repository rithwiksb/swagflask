"""
Advanced example with more features.
"""

from flask import Flask, jsonify, request
from swagflask import SwaggerUI

app = Flask(__name__)

# Initialize SwaggerUI with custom configuration
swagger = SwaggerUI(
    app,
    title="Advanced API",
    version="2.0.0",
    description="An advanced Flask API showcasing SwagFlask features",
    docs_url="/api/docs",  # Custom docs URL
    openapi_url="/api/openapi.json"  # Custom OpenAPI spec URL
)


@app.route('/health', methods=['GET'])
@swagger.doc({
    'summary': 'Health check',
    'tags': ['System'],
    'responses': {
        '200': {
            'description': 'Service is healthy',
            'content': {
                'application/json': {
                    'schema': {
                        'type': 'object',
                        'properties': {
                            'status': {'type': 'string'},
                            'timestamp': {'type': 'string'}
                        }
                    }
                }
            }
        }
    }
})
def health_check():
    """Check API health status."""
    from datetime import datetime
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.utcnow().isoformat()
    })


@app.route('/items/<string:category>', methods=['GET'])
@swagger.doc({
    'summary': 'Get items by category',
    'tags': ['Items'],
    'parameters': [
        {
            'name': 'category',
            'in': 'path',
            'required': True,
            'schema': {'type': 'string'},
            'description': 'Category name'
        },
        {
            'name': 'limit',
            'in': 'query',
            'required': False,
            'schema': {'type': 'integer', 'default': 10},
            'description': 'Maximum number of items to return'
        },
        {
            'name': 'offset',
            'in': 'query',
            'required': False,
            'schema': {'type': 'integer', 'default': 0},
            'description': 'Number of items to skip'
        }
    ],
    'responses': {
        '200': {
            'description': 'List of items in the category'
        }
    }
})
def get_items_by_category(category):
    """Get items filtered by category."""
    limit = request.args.get('limit', 10, type=int)
    offset = request.args.get('offset', 0, type=int)
    
    return jsonify({
        'category': category,
        'limit': limit,
        'offset': offset,
        'items': []
    })


if __name__ == '__main__':
    print("\n🚀 Starting advanced Flask app with SwagFlask!")
    print("📚 Swagger UI available at: http://127.0.0.1:5001/api/docs")
    print("📄 OpenAPI spec available at: http://127.0.0.1:5001/api/openapi.json\n")
    app.run(debug=True, port=5001)
