from src.models.user import db

class Article(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    summary = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(50), nullable=False)
    source = db.Column(db.String(100), nullable=False)
    published_date = db.Column(db.DateTime, nullable=False)
    link = db.Column(db.String(255), nullable=False)
    keywords = db.Column(db.String(255), nullable=True) # Storing as comma-separated string for simplicity

    def __repr__(self):
        return f'<Article {self.title}>'

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'summary': self.summary,
            'category': self.category,
            'source': self.source,
            'publishedDate': self.published_date.isoformat(),
            'link': self.link,
            'keywords': self.keywords.split(',') if self.keywords else []
        }


