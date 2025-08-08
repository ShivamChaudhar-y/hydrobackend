from datetime import datetime, timedelta
from src.models.user import db
from src.models.article import Article
import random

def seed_articles():
    """Seed the database with sample articles"""
    
    # Clear existing articles
    Article.query.delete()
    
    # Sample articles data
    articles_data = [
        {
            'title': 'EU Announces €10B Hydrogen Infrastructure Investment',
            'summary': 'The European Union has announced a massive €10 billion investment in hydrogen infrastructure, focusing on green hydrogen production and distribution networks across member states. This investment aims to accelerate the transition to clean energy and establish Europe as a global leader in hydrogen technology.',
            'category': 'Funding',
            'source': 'Hydrogen Insight',
            'published_date': datetime.now() - timedelta(days=1),
            'link': 'https://example.com/eu-hydrogen-investment',
            'keywords': 'EU,investment,infrastructure,green hydrogen,clean energy'
        },
        {
            'title': 'Breakthrough in Hydrogen Storage Technology at MIT',
            'summary': 'Researchers at MIT have developed a revolutionary solid-state hydrogen storage system that could transform hydrogen transportation and storage efficiency. The new technology promises to reduce storage costs by 40% while improving safety standards.',
            'category': 'Research',
            'source': 'Nature Energy',
            'published_date': datetime.now() - timedelta(days=2),
            'link': 'https://example.com/hydrogen-storage-breakthrough',
            'keywords': 'storage,technology,MIT,solid-state,research'
        },
        {
            'title': 'Japan Launches World\'s Largest Hydrogen Production Plant',
            'summary': 'Japan has officially opened the world\'s largest green hydrogen production facility in Fukushima, capable of producing 1,200 tons of hydrogen annually using renewable energy sources. The plant represents a $500 million investment in clean energy infrastructure.',
            'category': 'Projects',
            'source': 'H2 View',
            'published_date': datetime.now() - timedelta(days=3),
            'link': 'https://example.com/japan-hydrogen-plant',
            'keywords': 'Japan,production,green hydrogen,renewable energy,Fukushima'
        },
        {
            'title': 'Toyota Files Patent for Next-Generation Fuel Cell Technology',
            'summary': 'Toyota has filed a groundbreaking patent for a hydrogen fuel cell design that promises 40% higher efficiency compared to current generation fuel cells. The innovation focuses on improved catalyst materials and membrane technology.',
            'category': 'Patents',
            'source': 'Fuel Cells Works',
            'published_date': datetime.now() - timedelta(days=4),
            'link': 'https://example.com/toyota-fuel-cell-patent',
            'keywords': 'Toyota,patent,fuel cell,efficiency,catalyst'
        },
        {
            'title': 'US Government Extends Hydrogen Tax Incentives Through 2030',
            'summary': 'The US government has extended hydrogen production tax incentives through 2030, providing up to $3 per kilogram for clean hydrogen production. This policy extension is expected to accelerate domestic hydrogen industry growth.',
            'category': 'Incentives',
            'source': 'Hydrogen Central',
            'published_date': datetime.now() - timedelta(days=5),
            'link': 'https://example.com/us-hydrogen-incentives',
            'keywords': 'US,government,tax incentives,clean hydrogen,policy'
        },
        {
            'title': 'Shell Invests $2B in Australian Hydrogen Hub',
            'summary': 'Shell has announced a $2 billion investment in developing a major hydrogen hub in Western Australia, focusing on green ammonia production for export to Asian markets. The project is expected to create 3,000 jobs.',
            'category': 'Funding',
            'source': 'Energy Voice',
            'published_date': datetime.now() - timedelta(days=6),
            'link': 'https://example.com/shell-australia-hydrogen',
            'keywords': 'Shell,investment,Australia,green ammonia,export'
        },
        {
            'title': 'Hydrogen-Powered Trains Begin Commercial Operations in Germany',
            'summary': 'Germany has launched the world\'s first commercial hydrogen-powered train service, replacing diesel trains on regional routes. The Coradia iLint trains can travel up to 1,000 kilometers on a single hydrogen tank.',
            'category': 'Projects',
            'source': 'Railway Technology',
            'published_date': datetime.now() - timedelta(days=7),
            'link': 'https://example.com/germany-hydrogen-trains',
            'keywords': 'Germany,trains,transportation,Coradia iLint,commercial'
        },
        {
            'title': 'New Study Reveals Hydrogen\'s Role in Steel Production Decarbonization',
            'summary': 'A comprehensive study by the International Energy Agency shows that hydrogen-based steel production could reduce industry emissions by 95%. The research highlights the potential for hydrogen to revolutionize heavy industry.',
            'category': 'Research',
            'source': 'IEA Reports',
            'published_date': datetime.now() - timedelta(days=8),
            'link': 'https://example.com/hydrogen-steel-study',
            'keywords': 'IEA,steel production,decarbonization,emissions,heavy industry'
        },
        {
            'title': 'Siemens Patents Innovative Hydrogen Electrolysis System',
            'summary': 'Siemens has secured a patent for an advanced electrolysis system that increases hydrogen production efficiency by 25%. The technology uses AI-optimized power management to maximize renewable energy utilization.',
            'category': 'Patents',
            'source': 'Clean Energy Wire',
            'published_date': datetime.now() - timedelta(days=9),
            'link': 'https://example.com/siemens-electrolysis-patent',
            'keywords': 'Siemens,patent,electrolysis,AI,renewable energy'
        },
        {
            'title': 'California Launches $100M Hydrogen Infrastructure Program',
            'summary': 'California has launched a $100 million program to accelerate hydrogen infrastructure development, focusing on fueling stations and production facilities. The initiative aims to support the state\'s zero-emission vehicle goals.',
            'category': 'Incentives',
            'source': 'California Energy Commission',
            'published_date': datetime.now() - timedelta(days=10),
            'link': 'https://example.com/california-hydrogen-program',
            'keywords': 'California,infrastructure,fueling stations,zero-emission,vehicles'
        }
    ]
    
    # Create Article objects and add to database
    for article_data in articles_data:
        article = Article(**article_data)
        db.session.add(article)
    
    # Commit all articles
    db.session.commit()
    print(f"Seeded {len(articles_data)} articles successfully!")

def seed_users():
    """Seed the database with sample users"""
    from src.models.user import User
    from src.utils.auth import AuthManager
    
    # Clear existing users
    User.query.delete()
    
    auth_manager = AuthManager('asdf#FGSgvasgf$5$WGT')
    
    # Sample users with passwords
    users_data = [
        {'username': 'admin', 'email': 'admin@hydropulse.com', 'password': 'admin123'},
        {'username': 'analyst', 'email': 'analyst@hydropulse.com', 'password': 'analyst123'},
        {'username': 'researcher', 'email': 'researcher@hydropulse.com', 'password': 'researcher123'}
    ]
    
    for user_data in users_data:
        password_hash = auth_manager.hash_password(user_data['password'])
        user = User(
            username=user_data['username'],
            email=user_data['email'],
            password_hash=password_hash
        )
        db.session.add(user)
    
    db.session.commit()
    print(f"Seeded {len(users_data)} users successfully!")

def seed_all():
    """Seed all data"""
    seed_users()
    seed_articles()
    print("Database seeding completed!")

