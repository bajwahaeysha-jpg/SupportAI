
# 🎧 SupportAI — AI-Powered Customer Support Assistant

SupportAI is an intelligent customer support automation application that uses generative AI to analyze customer complaints, identify urgent issues, generate professional responses, and streamline ticket management.

The application combines artificial intelligence, workflow automation, database management, and interactive data analytics into a unified customer support platform.

## 🎯 Problem Statement

Customer support teams often spend significant time manually reviewing complaints, identifying priorities, drafting responses, and tracking customer issues.

SupportAI helps automate these repetitive tasks while allowing human agents to review AI-generated responses and manage support tickets efficiently.

## ✨ Key Features

### AI-Powered Complaint Analysis
- Automatic complaint classification
- Sentiment analysis
- Urgency and priority detection
- Complaint summarization
- Recommended resolution actions
- AI-generated professional responses

### Ticket Management
- Unique ticket IDs
- Editable AI-generated responses
- Persistent SQLite database storage
- Ticket search and filtering
- Status management: Open, In Progress, and Resolved
- CSV export

### Bulk Complaint Processing
- CSV file upload
- Automated analysis of multiple complaints
- Real-time processing progress
- Individual error handling
- Bulk ticket saving
- Exportable analysis results

### Interactive Analytics Dashboard
- Total ticket overview
- High-priority complaint monitoring
- Resolution rate tracking
- Complaint category distribution
- Sentiment analysis visualization
- Ticket status distribution
- Daily complaint trends

### User Interface
- Professional and responsive dashboard layout
- Sidebar navigation
- Custom CSS styling
- Interactive charts and metric cards

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Google Gemini API | Generative AI and complaint analysis |
| Streamlit | Interactive web application |
| SQLite | Persistent ticket storage |
| Pandas | Data processing and CSV handling |
| Plotly | Interactive data visualization |
| CSS | Custom interface styling |
| Git & GitHub | Version control |

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[Customer Complaint or CSV] --> B[Streamlit Interface]
    B --> C[AI Analysis Engine]
    C --> D[Google Gemini API]
    D --> C
    C --> E[Structured Analysis Results]
    E --> F[Human Review]
    F --> G[Ticket Management]
    G --> H[(SQLite Database)]
    H --> I[Analytics Dashboard]
    H --> J[CSV Export]
```

## 📁 Project Structure

```text
SupportAI/
├── assets/
│   └── style.css
├── data/
│   └── sample_complaints.csv
├── app.py
├── ai_engine.py
├── database.py
├── analytics.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## 🚀 Getting Started

### Prerequisites

- Python 3.10 or later (developed using Python 3.13)
- Google Gemini API key
- Git

### 1. Clone the repository

```bash
git clone https://github.com/bajwahaeysha-jpg/SupportAI.git
cd SupportAI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root.

```env
GEMINI_API_KEY=your_api_key_here
```

Obtain a Gemini API key from Google AI Studio:

https://aistudio.google.com/

### 5. Run the application

```bash
streamlit run app.py
```

Open the local application URL displayed in your terminal.

## 📊 Application Workflow

1. Enter a customer complaint or upload a CSV file.
2. Analyze complaints using Google Gemini AI.
3. Review the classification, urgency, sentiment, and recommended actions.
4. Review and edit the generated response.
5. Save the complaint as a support ticket.
6. Manage ticket statuses.
7. Monitor customer support performance through the analytics dashboard.

## 🧪 Software Testing

Manual functional testing was performed for:

- Empty input validation
- Individual complaint analysis
- Response editing and ticket saving
- Ticket search and filtering
- Ticket status updates
- Bulk CSV processing
- Analytics dashboard accuracy
- Database persistence
- API connection failure and recovery

## 🔒 Security and Responsible AI

- API credentials are stored in environment variables.
- Sensitive configuration files are excluded from version control.
- AI-generated responses require human review before use.
- The application does not automatically send responses to customers.

## 📸 Application Screenshots

Screenshots will be added to demonstrate the application interface and functionality.

## 🔮 Future Improvements

- User authentication and role-based access
- Email integration
- Multilingual complaint analysis
- Automated ticket assignment
- Cloud database integration
- AI-powered knowledge base using RAG
- Customer support performance reporting

## 💡 Skills Demonstrated

- Python application development
- Generative AI integration
- AI workflow automation
- Prompt engineering
- Database design and management
- Data analytics and visualization
- Error handling and software testing
- User interface development
- Version control

## 👩‍💻 Developer

**Ayesha Mustansar**

BS Information Technology Graduate

Interested in Artificial Intelligence, Automation, Python Development, and Software Engineering.

- GitHub: https://github.com/bajwahaeysha-jpg
- LinkedIn: https://www.linkedin.com/in/ayesha-mustansar
- Portfolio: https://bajwahaeysha-jpg.github.io/

## ⚠️ Disclaimer

SupportAI is an educational and portfolio project. AI-generated recommendations should be reviewed by a human before being used in real customer support operations.
