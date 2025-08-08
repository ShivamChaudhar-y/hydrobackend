from flask import Blueprint, jsonify, request
from datetime import datetime, timedelta
import random

email_bp = Blueprint('email', __name__)

@email_bp.route('/email/config', methods=['GET', 'POST'])
def email_config():
    """Get or update email configuration"""
    if request.method == 'GET':
        return jsonify({
            'success': True,
            'data': {
                'recipients': 'admin@example.com, team@example.com',
                'category': 'All Categories',
                'format': 'PDF + Excel',
                'frequency': 'Daily',
                'time': '11:00',
                'enabled': True
            }
        })
    
    try:
        config = request.get_json()
        # In a real app, save to database
        return jsonify({
            'success': True,
            'message': 'Email configuration saved successfully',
            'data': config
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@email_bp.route('/email/test', methods=['POST'])
def send_test_email():
    """Send a test email"""
    try:
        data = request.get_json()
        recipients = data.get('recipients', '')
        
        # Simulate sending email
        import time
        time.sleep(2)
        
        return jsonify({
            'success': True,
            'message': f'Test email sent to {recipients}',
            'data': {
                'sent_at': datetime.now().isoformat(),
                'recipients': recipients.split(','),
                'status': 'delivered'
            }
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@email_bp.route('/email/send', methods=['POST'])
def send_digest():
    """Send email digest"""
    try:
        data = request.get_json()
        email_type = data.get('type', 'scheduled')
        config = data.get('config', {})
        
        # Simulate sending digest
        import time
        time.sleep(3)
        
        return jsonify({
            'success': True,
            'message': 'Digest sent successfully',
            'data': {
                'sent_at': datetime.now().isoformat(),
                'type': email_type,
                'recipients_count': len(config.get('recipients', '').split(',')),
                'articles_included': random.randint(5, 15),
                'format': config.get('format', 'PDF + Excel')
            }
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@email_bp.route('/email/status', methods=['GET'])
def email_status():
    """Get email service status"""
    return jsonify({
        'success': True,
        'data': {
            'service_status': 'operational',
            'last_sent': (datetime.now() - timedelta(hours=2)).isoformat(),
            'emails_sent_today': random.randint(5, 20),
            'success_rate': 98.5,
            'queue_size': 0
        }
    })

@email_bp.route('/email/history', methods=['GET'])
def email_history():
    """Get email sending history"""
    try:
        history = []
        for i in range(10):
            history.append({
                'id': i + 1,
                'subject': f'Hydrogen Daily Digest – {(datetime.now() - timedelta(days=i)).strftime("%b %d")}',
                'sent_at': (datetime.now() - timedelta(days=i)).isoformat(),
                'recipients': random.randint(8, 25),
                'status': 'sent' if random.random() > 0.1 else 'failed',
                'articles_count': random.randint(5, 15)
            })
        
        return jsonify({
            'success': True,
            'data': {
                'history': history,
                'total': len(history)
            }
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@email_bp.route('/email/schedule', methods=['GET', 'POST'])
def email_schedule():
    """Get or update email schedule"""
    if request.method == 'GET':
        return jsonify({
            'success': True,
            'data': {
                'enabled': True,
                'frequency': 'daily',
                'time': '11:00',
                'timezone': 'UTC',
                'next_send': (datetime.now() + timedelta(days=1)).isoformat()
            }
        })
    
    try:
        schedule_data = request.get_json()
        # In a real app, save to database and update cron job
        return jsonify({
            'success': True,
            'message': 'Email schedule updated successfully',
            'data': schedule_data
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

