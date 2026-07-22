from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER
import os
from typing import List, Dict

class PDFAnnotator:
    @staticmethod
    def generate_annotated_pdf(analysis_id: str, clauses: List[Dict], original_text: str) -> str:
        output_dir = "reports"
        os.makedirs(output_dir, exist_ok=True)
        filename = f"contract_analysis_{analysis_id}.pdf"
        filepath = os.path.join(output_dir, filename)

        doc = SimpleDocTemplate(filepath, pagesize=letter)
        styles = getSampleStyleSheet()
        title_style = styles['Title']
        heading_style = styles['Heading2']
        body_style = styles['BodyText']

        high_style = ParagraphStyle(
            'HighRisk',
            parent=styles['Normal'],
            textColor=colors.red,
            backColor=colors.pink,
            borderColor=colors.red,
            borderWidth=1,
            borderPadding=5,
        )
        medium_style = ParagraphStyle(
            'MediumRisk',
            parent=styles['Normal'],
            textColor=colors.orange,
            backColor=colors.yellow,
            borderColor=colors.orange,
            borderWidth=1,
            borderPadding=5,
        )
        low_style = ParagraphStyle(
            'LowRisk',
            parent=styles['Normal'],
            textColor=colors.green,
            backColor=colors.lightgreen,
            borderColor=colors.green,
            borderWidth=1,
            borderPadding=5,
        )

        flowables = []
        flowables.append(Paragraph("Contract Clause Risk Analysis", title_style))
        flowables.append(Spacer(1, 0.25*inch))
        flowables.append(Paragraph(f"Analysis ID: {analysis_id}", styles['Normal']))
        flowables.append(Spacer(1, 0.25*inch))

        total_clauses = len(clauses)
        high_count = sum(1 for c in clauses if c['risk_level'] == 'high')
        medium_count = sum(1 for c in clauses if c['risk_level'] == 'medium')
        low_count = sum(1 for c in clauses if c['risk_level'] == 'low')

        summary_data = [
            ["Clause Count", str(total_clauses)],
            ["High Risk", str(high_count)],
            ["Medium Risk", str(medium_count)],
            ["Low Risk", str(low_count)]
        ]
        summary_table = Table(summary_data, colWidths=[2*inch, 2*inch])
        summary_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        flowables.append(summary_table)
        flowables.append(Spacer(1, 0.25*inch))

        flowables.append(Paragraph("Detailed Clause Analysis", heading_style))
        flowables.append(Spacer(1, 0.1*inch))

        for idx, clause_data in enumerate(clauses):
            clause_text = clause_data['clause_text'][:500]
            risk_level = clause_data['risk_level']
            risk_score = clause_data['risk_score']
            explanation = clause_data.get('explanation', '')

            if risk_level == 'high':
                clause_style = high_style
                risk_label = "HIGH"
            elif risk_level == 'medium':
                clause_style = medium_style
                risk_label = "MEDIUM"
            else:
                clause_style = low_style
                risk_label = "LOW"

            flowables.append(Paragraph(f"<b>Clause {idx+1}</b> — Risk: {risk_label} (Score: {risk_score:.2f})", heading_style))
            flowables.append(Spacer(1, 0.05*inch))
            flowables.append(Paragraph(clause_text, clause_style))
            flowables.append(Paragraph(f"<i>{explanation}</i>", styles['Italic']))
            flowables.append(Spacer(1, 0.1*inch))

        doc.build(flowables)
        return filepath
