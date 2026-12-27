import os
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, KeepTogether
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    """
    Custom canvas to calculate total page count and add elegant running headers/footers.
    """
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            canvas.Canvas.showPage(self)
        canvas.Canvas.save(self)

    def draw_page_decorations(self, page_count):
        self.saveState()
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#64748B")) # Slate-500
        
        # Draw running header on page 2 and later
        if self._pageNumber > 1:
            self.drawString(54, 750, "Dushant Sewatkar — Projects & Portfolio Document")
            self.setStrokeColor(colors.HexColor("#E2E8F0")) # Slate-200
            self.setLineWidth(0.5)
            self.line(54, 742, letter[0] - 54, 742)
            
        # Draw running footer on all pages
        page_text = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(letter[0] - 54, 36, page_text)
        self.drawString(54, 36, "Portfolio: https://portfolio-dushant.vercel.app")
        
        self.setStrokeColor(colors.HexColor("#E2E8F0"))
        self.setLineWidth(0.5)
        self.line(54, 48, letter[0] - 54, 48)
        
        self.restoreState()

def create_project_portfolio_pdf():
    pdf_filename = os.path.join("public", "Dushant_Sewatkar_Projects_Portfolio.pdf")
    
    # SimpleDocTemplate with 0.75-inch (54 points) margins
    doc = SimpleDocTemplate(
        pdf_filename,
        pagesize=letter,
        rightMargin=54,
        leftMargin=54,
        topMargin=54,
        bottomMargin=54
    )
    
    styles = getSampleStyleSheet()
    
    # Custom color palette (sleek and professional)
    primary_color = colors.HexColor("#4F46E5")   # Indigo-600
    dark_slate = colors.HexColor("#0F172A")      # Slate-900
    body_color = colors.HexColor("#334155")      # Slate-700
    bg_light = colors.HexColor("#F8FAFC")        # Slate-50
    border_color = colors.HexColor("#E2E8F0")    # Slate-200
    
    # Typography styles
    style_name = ParagraphStyle(
        name='DocName',
        fontName='Helvetica-Bold',
        fontSize=22,
        leading=26,
        textColor=dark_slate,
        spaceAfter=4
    )
    
    style_subtitle = ParagraphStyle(
        name='DocSubtitle',
        fontName='Helvetica',
        fontSize=11,
        leading=15,
        textColor=colors.HexColor("#475569"),
        spaceAfter=12
    )
    
    style_section_title = ParagraphStyle(
        name='SectionTitle',
        fontName='Helvetica-Bold',
        fontSize=14,
        leading=18,
        textColor=primary_color,
        spaceBefore=10,
        spaceAfter=10,
        keepWithNext=True
    )
    
    style_project_title = ParagraphStyle(
        name='ProjectTitle',
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=16,
        textColor=dark_slate,
        spaceAfter=4,
        keepWithNext=True
    )
    
    style_body = ParagraphStyle(
        name='DocBody',
        fontName='Helvetica',
        fontSize=9.5,
        leading=14,
        textColor=body_color,
        spaceAfter=8
    )

    style_meta_label = ParagraphStyle(
        name='MetaLabel',
        fontName='Helvetica-Bold',
        fontSize=9,
        leading=12,
        textColor=colors.HexColor("#1E293B")
    )

    style_meta_val = ParagraphStyle(
        name='MetaVal',
        fontName='Helvetica',
        fontSize=9,
        leading=12,
        textColor=body_color
    )
    
    style_link = ParagraphStyle(
        name='MetaLink',
        fontName='Helvetica',
        fontSize=9,
        leading=12,
        textColor=primary_color
    )

    story = []
    
    # --- HEADER / CONTACT CARD ---
    story.append(Paragraph("DUSHANT SEWATKAR", style_name))
    story.append(Paragraph("B.Tech Computer Science Engineering Student • Nagpur, Maharashtra, India", style_subtitle))
    
    # Grid info layout
    info_data = [
        [
            Paragraph("<b>Portfolio Website:</b> <a href='https://portfolio-dushant.vercel.app' color='#4F46E5'>portfolio-dushant.vercel.app</a>", style_meta_val),
            Paragraph("<b>GitHub Profile:</b> <a href='https://github.com/dushant2301' color='#4F46E5'>github.com/dushant2301</a>", style_meta_val)
        ],
        [
            Paragraph("<b>LinkedIn:</b> <a href='https://www.linkedin.com/in/dushant-sewatkar/' color='#4F46E5'>linkedin.com/in/dushant-sewatkar</a>", style_meta_val),
            Paragraph("<b>Email Contact:</b> <a href='mailto:work.dushant@gmail.com' color='#4F46E5'>work.dushant@gmail.com</a>", style_meta_val)
        ]
    ]
    
    info_table = Table(info_data, colWidths=[252, 252])
    info_table.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
        ('RIGHTPADDING', (0,0), (-1,-1), 10),
        ('BACKGROUND', (0,0), (-1,-1), bg_light),
        ('BOX', (0,0), (-1,-1), 1, border_color),
        ('INNERGRID', (0,0), (-1,-1), 0.5, border_color),
    ]))
    
    story.append(info_table)
    story.append(Spacer(1, 15))
    
    # --- SUMMARY DESCRIPTION ---
    intro_text = (
        "This project portfolio document details the system design, core features, technology stacks, "
        "and source code repositories of my projects. Built utilizing modern frontend libraries, backend databases, "
        "and algorithmic scheduling implementations, these projects showcase a range of software development capabilities."
    )
    story.append(Paragraph(intro_text, style_body))
    story.append(HRFlowable(width="100%", thickness=0.8, color=border_color, spaceBefore=8, spaceAfter=15))
    
    # --- PROJECTS LISTING ---
    story.append(Paragraph("PROJECT PORTFOLIO & REPOSITORIES", style_section_title))
    story.append(Spacer(1, 5))
    
    projects = [
        {
            "title": "Paisa Tracker",
            "desc": "A modern, responsive personal expense tracker designed specifically for students to manage UPI expenses. Features intuitive expense categorization, interactive charts for dashboard analytics, a dedicated friend money-splitting tracker, and a specialized 'Father Payback' tracking card to manage shop expenses awaiting reimbursement.",
            "tech": "React, TypeScript, Tailwind CSS, Vite, HTML, CSS",
            "github": "https://github.com/dushant2301/Paisa_Tracker",
            "live": "https://paisatracker.vercel.app/dashboard"
        },
        {
            "title": "Aarogya Lekha",
            "desc": "A digital health ledger system that secures and streamlines patient record access. Using generated QR codes, doctors can scan to instantly view historical patient details, diagnostic sheets, and prescriptions. Implemented securely with cloud-based user authentication and document storage.",
            "tech": "React, TypeScript, Tailwind CSS, Firebase Firestore, HTML, CSS",
            "github": "https://github.com/dushant2301/Aarogya_Lekha",
            "live": None
        },
        {
            "title": "ChessMaster",
            "desc": "An interactive, browser-based chess game enabling two players to play standard chess. Features comprehensive chess board state visualization, strict move verification, turn enforcement, piece captures, and a responsive grid layout designed using clean frontend code.",
            "tech": "JavaScript, HTML, CSS",
            "github": "https://github.com/dushant2301/ChessMaster",
            "live": None
        },
        {
            "title": "Traffic Intersection Simulator",
            "desc": "An interactive traffic junction simulator built to visualize process synchronization and resource allocation at a 4-way intersection. Employs round-robin scheduling algorithms to control signal state, demonstrating circular wait prevention, starvation recovery, and circular deadlock simulation.",
            "tech": "Python, Pygame, Tkinter",
            "github": "https://github.com/dushant2301/Traffic-Intersection-Simulator",
            "live": None
        }
    ]
    
    for idx, p in enumerate(projects):
        project_elements = []
        
        # Title of the project
        project_elements.append(Paragraph(f"<b>{idx+1}. {p['title']}</b>", style_project_title))
        
        # Tech Stack details
        project_elements.append(Paragraph(f"<b>Technologies:</b> <font color='#4F46E5'><b>{p['tech']}</b></font>", style_meta_val))
        project_elements.append(Spacer(1, 4))
        
        # Project description
        project_elements.append(Paragraph(p['desc'], style_body))
        
        # Link Details Table
        links_rows = [
            [
                Paragraph("<b>GitHub Repository:</b>", style_meta_label),
                Paragraph(f"<a href='{p['github']}' color='#4F46E5'>{p['github']}</a>", style_link)
            ]
        ]
        
        if p['live']:
            links_rows.append([
                Paragraph("<b>Live Demo Link:</b>", style_meta_label),
                Paragraph(f"<a href='{p['live']}' color='#4F46E5'>{p['live']}</a>", style_link)
            ])
            
        links_table = Table(links_rows, colWidths=[120, 384])
        links_table.setStyle(TableStyle([
            ('VALIGN', (0,0), (-1,-1), 'TOP'),
            ('BOTTOMPADDING', (0,0), (-1,-1), 3),
            ('TOPPADDING', (0,0), (-1,-1), 3),
            ('LEFTPADDING', (0,0), (-1,-1), 0),
            ('RIGHTPADDING', (0,0), (-1,-1), 0),
        ]))
        
        project_elements.append(links_table)
        project_elements.append(Spacer(1, 16))
        
        # Wrap each project's block in a KeepTogether to avoid messy pagination
        story.append(KeepTogether(project_elements))
        
    # Build Document with running headers and footers via NumberedCanvas
    doc.build(story, canvasmaker=NumberedCanvas)
    print("PDF successfully generated.")

if __name__ == "__main__":
    create_project_portfolio_pdf()
