from flask import Blueprint, jsonify, request
from src.models.user import User, db
from src.utils.auth import AuthManager, token_required, validate_request_data

user_bp = Blueprint('user', __name__)
auth_manager = AuthManager('asdf#FGSgvasgf$5$WGT')

@user_bp.route('/auth/login', methods=['POST'])
@validate_request_data(['username', 'password'])
def login():
    """User login endpoint"""
    try:
        data = request.get_json()
        username = data['username']
        password = data['password']
        
        # Find user by username
        user = User.query.filter_by(username=username).first()
        
        if not user:
            return jsonify({
                'success': False,
                'error': 'Invalid username or password'
            }), 401
        
        # Verify password
        if not auth_manager.verify_password(password, user.password_hash):
            return jsonify({
                'success': False,
                'error': 'Invalid username or password'
            }), 401
        
        # Generate token
        token = auth_manager.generate_token(user.id, user.username)
        
        return jsonify({
            'success': True,
            'message': 'Login successful',
            'data': {
                'token': token,
                'user': user.to_dict()
            }
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@user_bp.route('/auth/register', methods=['POST'])
@validate_request_data(['username', 'email', 'password'])
def register():
    """User registration endpoint"""
    try:
        data = request.get_json()
        username = data['username']
        email = data['email']
        password = data['password']
        
        # Check if user already exists
        existing_user = User.query.filter(
            (User.username == username) | (User.email == email)
        ).first()
        
        if existing_user:
            return jsonify({
                'success': False,
                'error': 'Username or email already exists'
            }), 400
        
        # Hash password and create user
        password_hash = auth_manager.hash_password(password)
        user = User(
            username=username,
            email=email,
            password_hash=password_hash
        )
        
        db.session.add(user)
        db.session.commit()
        
        # Generate token
        token = auth_manager.generate_token(user.id, user.username)
        
        return jsonify({
            'success': True,
            'message': 'Registration successful',
            'data': {
                'token': token,
                'user': user.to_dict()
            }
        }), 201
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@user_bp.route('/auth/verify', methods=['GET'])
@token_required
def verify_token():
    """Verify token and return user info"""
    try:
        return jsonify({
            'success': True,
            'data': {
                'user': request.current_user
            }
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@user_bp.route('/users', methods=['GET'])
@token_required
def get_users():
    """Get all users (protected route)"""
    try:
        users = User.query.all()
        return jsonify({
            'success': True,
            'data': [user.to_dict() for user in users]
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@user_bp.route('/users', methods=['POST'])
@token_required
@validate_request_data(['username', 'email', 'password'])
def create_user():
    """Create a new user (protected route)"""
    try:
        data = request.get_json()
        
        # Check if user already exists
        existing_user = User.query.filter(
            (User.username == data['username']) | (User.email == data['email'])
        ).first()
        
        if existing_user:
            return jsonify({
                'success': False,
                'error': 'Username or email already exists'
            }), 400
        
        # Hash password and create user
        password_hash = auth_manager.hash_password(data['password'])
        user = User(
            username=data['username'],
            email=data['email'],
            password_hash=password_hash
        )
        
        db.session.add(user)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'data': user.to_dict()
        }), 201
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@user_bp.route('/users/<int:user_id>', methods=['GET'])
@token_required
def get_user(user_id):
    """Get a specific user (protected route)"""
    try:
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({
                'success': False,
                'error': 'User not found'
            }), 404
        
        return jsonify({
            'success': True,
            'data': user.to_dict()
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@user_bp.route('/users/<int:user_id>', methods=['PUT'])
@token_required
def update_user(user_id):
    """Update a user (protected route)"""
    try:
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({
                'success': False,
                'error': 'User not found'
            }), 404
        
        data = request.get_json()
        
        # Update fields if provided
        if 'username' in data:
            # Check if username is already taken by another user
            existing_user = User.query.filter(
                (User.username == data['username']) & (User.id != user_id)
            ).first()
            if existing_user:
                return jsonify({
                    'success': False,
                    'error': 'Username already exists'
                }), 400
            user.username = data['username']
        
        if 'email' in data:
            # Check if email is already taken by another user
            existing_user = User.query.filter(
                (User.email == data['email']) & (User.id != user_id)
            ).first()
            if existing_user:
                return jsonify({
                    'success': False,
                    'error': 'Email already exists'
                }), 400
            user.email = data['email']
        
        if 'password' in data:
            user.password_hash = auth_manager.hash_password(data['password'])
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'data': user.to_dict()
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@user_bp.route('/users/<int:user_id>', methods=['DELETE'])
@token_required
def delete_user(user_id):
    """Delete a user (protected route)"""
    try:
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({
                'success': False,
                'error': 'User not found'
            }), 404
        
        db.session.delete(user)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'User deleted successfully'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500
