from flask import Blueprint, jsonify, request
from src.models.article import Article
from src.models.user import db # Import db for session
from sqlalchemy import func
from datetime import datetime, timedelta

articles_bp = Blueprint("articles", __name__)

@articles_bp.route('/articles', methods=['GET'])
def get_articles():
    """Get all articles with optional filtering"""
    try:
        category = request.args.get("category")
        source = request.args.get("source")
        search = request.args.get("search")

        query = Article.query

        if category and category != "All":
            query = query.filter_by(category=category)

        if source and source != "All":
            query = query.filter_by(source=source)

        if search:
            search_lower = f"%{search.lower()}%"
            query = query.filter(
                (func.lower(Article.title).like(search_lower)) |
                (func.lower(Article.summary).like(search_lower)) |
                (func.lower(Article.keywords).like(search_lower))
            )

        articles = query.all()
        articles_data = [article.to_dict() for article in articles]

        all_categories = [row[0] for row in db.session.query(Article.category).distinct().all()]
        all_sources = [row[0] for row in db.session.query(Article.source).distinct().all()]

        return jsonify({
            "success": True,
            "data": {
                "articles": articles_data,
                "total": len(articles_data),
                "categories": all_categories,
                "sources": all_sources
            }
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@articles_bp.route('/articles/stats', methods=['GET'])
def get_article_stats():
    """Get article statistics"""
    try:
        total_articles = Article.query.count()
        active_sources = db.session.query(Article.source).distinct().count()
        total_categories = db.session.query(Article.category).distinct().count()
        
        seven_days_ago = datetime.now() - timedelta(days=7)
        recent_articles_count = Article.query.filter(Article.published_date >= seven_days_ago).count()

        category_breakdown = db.session.query(Article.category, func.count(Article.id)).group_by(Article.category).all()
        source_breakdown = db.session.query(Article.source, func.count(Article.id)).group_by(Article.source).all()

        return jsonify({
            "success": True,
            "data": {
                "total_articles": total_articles,
                "active_sources": active_sources,
                "categories": total_categories,
                "recent_articles": recent_articles_count,
                "category_breakdown": dict(category_breakdown),
                "source_breakdown": dict(source_breakdown)
            }
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@articles_bp.route('/articles/<int:article_id>', methods=['GET'])
def get_article(article_id):
    """Get a specific article by ID"""
    try:
        article = Article.query.get(article_id)
        
        if not article:
            return jsonify({
                "success": False,
                "error": "Article not found"
            }), 404
        
        return jsonify({
            "success": True,
            "data": article.to_dict()
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@articles_bp.route('/articles/refresh', methods=['POST'])
def refresh_articles():
    """Simulate refreshing articles from sources"""
    try:
        # In a real scenario, this would trigger a scraping and summarization process
        # For now, we just return the current count of articles in the database
        processed_articles = Article.query.count()
        
        return jsonify({
            "success": True,
            "message": "Articles refreshed successfully",
            "data": {
                "processed": processed_articles,
                "new_articles": 0, # Placeholder, as real scraping is not implemented in this task
                "updated_articles": 0 # Placeholder
            }
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

