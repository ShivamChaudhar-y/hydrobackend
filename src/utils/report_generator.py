import os
import json
from datetime import datetime
from fpdf import FPDF
import pandas as pd
from src.models.article import Article
from src.models.report import Report
from src.models.user import db

class ReportGenerator:
    def __init__(self):
        self.reports_dir = os.path.join(os.path.dirname(__file__), '..', 'reports')
        os.makedirs(self.reports_dir, exist_ok=True)
    
    def generate_pdf_report(self, title, description, parameters=None):
        """Generate a PDF report with article data"""
        try:
            # Fetch articles from database
            articles = Article.query.all()
            
            # Create PDF
            pdf = FPDF()
            pdf.add_page()
            pdf.set_font('Arial', 'B', 16)
            
            # Title
            pdf.cell(0, 10, title, 0, 1, 'C')
            pdf.ln(10)
            
            # Description
            pdf.set_font('Arial', '', 12)
            pdf.multi_cell(0, 10, description)
            pdf.ln(10)
            
            # Summary statistics
            pdf.set_font('Arial', 'B', 14)
            pdf.cell(0, 10, 'Summary Statistics', 0, 1)
            pdf.set_font('Arial', '', 12)
            
            total_articles = len(articles)
            categories = {}
            sources = {}
            
            for article in articles:
                categories[article.category] = categories.get(article.category, 0) + 1
                sources[article.source] = sources.get(article.source, 0) + 1
            
            pdf.cell(0, 10, f'Total Articles: {total_articles}', 0, 1)
            pdf.cell(0, 10, f'Categories: {len(categories)}', 0, 1)
            pdf.cell(0, 10, f'Sources: {len(sources)}', 0, 1)
            pdf.ln(10)
            
            # Category breakdown
            pdf.set_font('Arial', 'B', 14)
            pdf.cell(0, 10, 'Category Breakdown', 0, 1)
            pdf.set_font('Arial', '', 12)
            
            for category, count in categories.items():
                pdf.cell(0, 10, f'{category}: {count} articles', 0, 1)
            
            pdf.ln(10)
            
            # Recent articles
            pdf.set_font('Arial', 'B', 14)
            pdf.cell(0, 10, 'Recent Articles', 0, 1)
            pdf.set_font('Arial', '', 10)
            
            recent_articles = sorted(articles, key=lambda x: x.published_date, reverse=True)[:10]
            
            for article in recent_articles:
                pdf.set_font('Arial', 'B', 10)
                pdf.multi_cell(0, 8, f'{article.title}', 0, 'L')
                pdf.set_font('Arial', '', 9)
                pdf.multi_cell(0, 6, f'Category: {article.category} | Source: {article.source}', 0, 'L')
                pdf.multi_cell(0, 6, article.summary[:200] + '...', 0, 'L')
                pdf.ln(3)
            
            # Save PDF
            filename = f'report_{datetime.now().strftime("%Y%m%d_%H%M%S")}.pdf'
            filepath = os.path.join(self.reports_dir, filename)
            pdf.output(filepath)
            
            # Get file size
            file_size = os.path.getsize(filepath)
            
            # Save report to database
            report = Report(
                title=title,
                description=description,
                format='pdf',
                file_path=filepath,
                file_size=file_size,
                parameters=json.dumps(parameters) if parameters else None
            )
            db.session.add(report)
            db.session.commit()
            
            return {
                'success': True,
                'report_id': report.id,
                'filename': filename,
                'filepath': filepath,
                'file_size': file_size
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    def generate_excel_report(self, title, description, parameters=None):
        """Generate an Excel report with article data"""
        try:
            # Fetch articles from database
            articles = Article.query.all()
            
            # Create DataFrame
            data = []
            for article in articles:
                data.append({
                    'ID': article.id,
                    'Title': article.title,
                    'Category': article.category,
                    'Source': article.source,
                    'Published Date': article.published_date.strftime('%Y-%m-%d'),
                    'Summary': article.summary,
                    'Link': article.link,
                    'Keywords': article.keywords
                })
            
            df = pd.DataFrame(data)
            
            # Save Excel file
            filename = f'report_{datetime.now().strftime("%Y%m%d_%H%M%S")}.xlsx'
            filepath = os.path.join(self.reports_dir, filename)
            
            with pd.ExcelWriter(filepath, engine='openpyxl') as writer:
                # Articles sheet
                df.to_excel(writer, sheet_name='Articles', index=False)
                
                # Summary sheet
                summary_data = {
                    'Metric': ['Total Articles', 'Categories', 'Sources'],
                    'Value': [
                        len(articles),
                        len(set(a.category for a in articles)),
                        len(set(a.source for a in articles))
                    ]
                }
                summary_df = pd.DataFrame(summary_data)
                summary_df.to_excel(writer, sheet_name='Summary', index=False)
                
                # Category breakdown sheet
                categories = {}
                for article in articles:
                    categories[article.category] = categories.get(article.category, 0) + 1
                
                category_data = {
                    'Category': list(categories.keys()),
                    'Count': list(categories.values())
                }
                category_df = pd.DataFrame(category_data)
                category_df.to_excel(writer, sheet_name='Category Breakdown', index=False)
            
            # Get file size
            file_size = os.path.getsize(filepath)
            
            # Save report to database
            report = Report(
                title=title,
                description=description,
                format='excel',
                file_path=filepath,
                file_size=file_size,
                parameters=json.dumps(parameters) if parameters else None
            )
            db.session.add(report)
            db.session.commit()
            
            return {
                'success': True,
                'report_id': report.id,
                'filename': filename,
                'filepath': filepath,
                'file_size': file_size
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    def get_reports(self):
        """Get all reports from database"""
        try:
            reports = Report.query.order_by(Report.created_at.desc()).all()
            return {
                'success': True,
                'reports': [report.to_dict() for report in reports]
            }
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    def get_report(self, report_id):
        """Get a specific report by ID"""
        try:
            report = Report.query.get(report_id)
            if not report:
                return {
                    'success': False,
                    'error': 'Report not found'
                }
            
            return {
                'success': True,
                'report': report.to_dict()
            }
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }

