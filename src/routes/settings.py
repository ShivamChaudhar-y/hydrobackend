from flask import Blueprint, jsonify, request
from datetime import datetime
import random

settings_bp = Blueprint('settings', __name__)

@settings_bp.route('/settings', methods=['GET', 'POST'])
def manage_settings():
    """Get or update application settings"""
    if request.method == 'GET':
        return jsonify({
            'success': True,
            'data': {
                'general': {
                    'organization_name': 'HYDROPULSE Intelligence',
                    'timezone': 'UTC',
                    'language': 'English',
                    'date_format': 'MM/DD/YYYY',
                    'dark_mode': False,
                    'auto_refresh': True
                },
                'notifications': {
                    'email_enabled': True,
                    'browser_enabled': False,
                    'new_articles': True,
                    'weekly_digest': True,
                    'system_alerts': False
                },
                'api': {
                    'request_limit': 1000,
                    'timeout': 30,
                    'enable_caching': True
                },
                'security': {
                    'two_factor': False,
                    'session_timeout': '24 hours'
                }
            }
        })
    
    try:
        settings_data = request.get_json()
        # In a real app, save to database
        return jsonify({
            'success': True,
            'message': 'Settings saved successfully',
            'data': settings_data
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@settings_bp.route('/settings/sources', methods=['GET', 'POST'])
def manage_sources():
    """Get or add data sources"""
    if request.method == 'GET':
        sources = [
            {
                'id': 1,
                'name': 'Hydrogen Insight',
                'url': 'https://hydrogeninsight.com/rss',
                'type': 'RSS',
                'active': True,
                'last_sync': datetime.now().isoformat()
            },
            {
                'id': 2,
                'name': 'Fuel Cells Works',
                'url': 'https://fuelcellsworks.com/rss',
                'type': 'RSS',
                'active': True,
                'last_sync': (datetime.now() - timedelta(hours=1)).isoformat()
            }
        ]
        
        return jsonify({
            'success': True,
            'data': {
                'sources': sources,
                'total': len(sources)
            }
        })
    
    try:
        source_data = request.get_json()
        # In a real app, add to database
        new_source = {
            'id': random.randint(100, 999),
            'name': source_data.get('name'),
            'url': source_data.get('url'),
            'type': source_data.get('type', 'RSS'),
            'active': True,
            'last_sync': datetime.now().isoformat()
        }
        
        return jsonify({
            'success': True,
            'message': 'Source added successfully',
            'data': new_source
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@settings_bp.route('/settings/sources/<int:source_id>', methods=['PUT', 'DELETE'])
def manage_source(source_id):
    """Update or delete a specific source"""
    if request.method == 'PUT':
        try:
            source_data = request.get_json()
            # In a real app, update in database
            return jsonify({
                'success': True,
                'message': f'Source {source_id} updated successfully',
                'data': source_data
            })
        except Exception as e:
            return jsonify({
                'success': False,
                'error': str(e)
            }), 500
    
    elif request.method == 'DELETE':
        try:
            # In a real app, delete from database
            return jsonify({
                'success': True,
                'message': f'Source {source_id} deleted successfully'
            })
        except Exception as e:
            return jsonify({
                'success': False,
                'error': str(e)
            }), 500

@settings_bp.route('/settings/backup', methods=['POST'])
def create_backup():
    """Create a backup of all data"""
    try:
        # Simulate backup creation
        import time
        time.sleep(2)
        
        backup_id = random.randint(10000, 99999)
        
        return jsonify({
            'success': True,
            'message': 'Backup created successfully',
            'data': {
                'backup_id': backup_id,
                'created_at': datetime.now().isoformat(),
                'size': f'{random.uniform(10, 50):.1f} MB',
                'includes': ['settings', 'articles', 'reports', 'email_history']
            }
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@settings_bp.route('/settings/system-info', methods=['GET'])
def get_system_info():
    """Get system information"""
    try:
        return jsonify({
            'success': True,
            'data': {
                'version': '2.0.0',
                'build': 'vue-integrated',
                'uptime': f'{random.randint(1, 30)} days',
                'database_size': f'{random.uniform(50, 200):.1f} MB',
                'cache_size': f'{random.uniform(10, 50):.1f} MB',
                'last_backup': (datetime.now() - timedelta(days=1)).isoformat(),
                'api_calls_today': random.randint(100, 1000),
                'active_users': random.randint(5, 25)
            }
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

