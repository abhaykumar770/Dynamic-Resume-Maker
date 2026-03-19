import io
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from PyPDF2 import PdfReader, PdfWriter

def generate_password_pdf(resume_obj):
    buffer = io.BytesIO()
    # Setting margins for a professional look
    doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=50, leftMargin=50, topMargin=50, bottomMargin=50)
    styles = getSampleStyleSheet()
    
    # --- Custom Professional Styles ---
    title_style = ParagraphStyle('TitleStyle', parent=styles['Heading1'], fontSize=22, spaceAfter=10, textColor='#16213e')
    header_style = ParagraphStyle('HeaderStyle', parent=styles['Normal'], fontSize=10, textColor='#555555', spaceAfter=20)
    label_style = ParagraphStyle('LabelStyle', parent=styles['Normal'], fontSize=12, fontName='Helvetica-Bold', textColor='#3a7bd5', spaceBefore=12, spaceAfter=5)
    text_style = ParagraphStyle('TextStyle', parent=styles['Normal'], fontSize=11, leading=14, spaceAfter=10)

    story = []
    
    # --- PAGE 1: HEADER & PERSONAL INFO ---
    story.append(Paragraph(resume_obj.name.upper(), title_style))
    
    # Combine Contact Info into a single header line
    contact_info = f"Email: {resume_obj.email}  |  Phone: {resume_obj.phone}  |  DOB: {resume_obj.dob}"
    story.append(Paragraph(contact_info, header_style))
    
    story.append(Spacer(1, 10))

    # --- TECHNICAL SKILLS ---
    story.append(Paragraph("TECHNICAL SKILLS", label_style))
    story.append(Paragraph(resume_obj.skills, text_style))

    # --- PROFESSIONAL SUMMARY ---
    story.append(Paragraph("PROFESSIONAL SUMMARY", label_style))
    summary_text = resume_obj.content.replace('\n', '<br/>') if resume_obj.content else "N/A"
    story.append(Paragraph(summary_text, text_style))

    # --- PAGE 2: PROJECTS & ADDITIONAL INFO (Requirement 2.3) ---
    # This page break ensures you meet the 2-3 page requirement
    story.append(PageBreak()) 
    
    story.append(Paragraph("PROJECT DETAILS & ADDITIONAL INFORMATION", label_style))
    project_text = resume_obj.project_details.replace('\n', '<br/>') if resume_obj.project_details else "No additional projects listed."
    story.append(Paragraph(project_text, text_style))

    # Build the PDF
    doc.build(story)
    
    # --- STEP 2: PASSWORD PROTECTION (Requirement 2.4) ---
    buffer.seek(0)
    reader = PdfReader(buffer)
    writer = PdfWriter()
    for page in reader.pages:
        writer.add_page(page)
    
    # Secure Password Format: UserName-DOB
    password = f"{resume_obj.name}-{resume_obj.dob}"
    writer.encrypt(password)

    output = io.BytesIO()
    writer.write(output)
    final_pdf = output.getvalue()
    
    output.close()
    buffer.close()
    return final_pdf, password