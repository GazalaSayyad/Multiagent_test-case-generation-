# 🏥 Automatic Test Case Generation AI - Full Stack Application

A comprehensive full-stack application that automatically generates healthcare software compliance test cases using advanced AI agents and human-in-the-loop validation. Built with React frontend, Node.js backend, and Google ADK integration.

## 🚀 Features

### 🎯 **Core Functionality**
- **Multi-Format Document Processing**: Upload PDF, DOCX, XML, Markdown, and text files
- **Natural Language Input**: Enter software specifications directly as text
- **AI-Powered Generation**: Advanced multi-agent pipeline for test case creation
- **Human-in-the-Loop**: Interactive approval and feedback system
- **Compliance Focus**: Specialized for HIPAA, GDPR, FDA, and ISO standards
- **Multiple Output Formats**: Traditional and Gherkin (BDD) test cases

### 🎨 **User Interface**
- **Modern React UI**: Beautiful, responsive interface with Tailwind CSS
- **Step-by-Step Workflow**: Clear progression through the generation process
- **Real-Time Progress**: Live updates during AI processing
- **Interactive Review**: Select, approve, or reject test cases with feedback
- **Session Management**: Track and manage multiple generation sessions
- **Export Capabilities**: Download test cases in JSON and CSV formats

### ✨ **Fancy UI Features**
- **Smooth Animations**: Framer Motion powered animations for delightful user experience
- **Interactive Modals**: Beautiful approval and feedback modals with advanced controls
- **Real-time Progress**: Live AI agent progress tracking with step-by-step visualization
- **Smart Selection**: Intelligent test case selection with bulk operations and preview
- **Rich Feedback**: Comprehensive feedback collection with categorized issues and suggestions
- **Detailed Preview**: Expandable test case details with step-by-step breakdown
- **Categorized Feedback**: Structured feedback collection with issue categorization
- **Demo Showcase**: Visit `/demo` to experience all UI features in action

### 🔧 **Technical Features**
- **Multi-Agent Architecture**: 5 specialized AI agents working in sequence
- **File Processing**: Automatic text extraction from multiple document formats
- **Data Privacy**: Automatic PII detection and masking
- **Regulatory Mapping**: RAG-based standards mapping using BigQuery
- **Confidence Scoring**: AI-generated confidence scores for test quality
- **Session Persistence**: Local storage and session management

## 🏗️ Architecture

### **Frontend (React)**
```
frontend/
├── src/
│   ├── components/          # Reusable UI components
│   ├── pages/              # Main application pages
│   ├── context/            # React context for state management
│   └── App.js              # Main application component
├── public/                 # Static assets
└── package.json           # Frontend dependencies
```

### **Backend (Node.js)**
```
backend/
├── services/              # Business logic services
├── scripts/               # Python integration scripts
├── server.js              # Express server
└── package.json           # Backend dependencies
```

### **AI Pipeline (Python/ADK)**
```
automatic_test_case_AI/
├── agent.py               # Main pipeline orchestrator
└── subagents/             # Specialized AI agents
    ├── info_extraction_agent/
    ├── classification_agent/
    ├── data_masking_agent/
    ├── rag_std_mapping_agent/
    ├── test_generation_agent/
    └── human_in_loop_test_generation_agent/
```

## 🛠️ Technology Stack

### **Frontend**
- **React 18** - Modern UI library
- **Tailwind CSS** - Utility-first CSS framework
- **Framer Motion** - Animation library
- **React Router** - Client-side routing
- **Axios** - HTTP client
- **React Hot Toast** - Notifications
- **Recharts** - Data visualization
- **React JSON View** - JSON display

### **Backend**
- **Node.js** - JavaScript runtime
- **Express** - Web framework
- **Multer** - File upload handling
- **CORS** - Cross-origin resource sharing
- **Helmet** - Security middleware
- **Rate Limiting** - API protection

### **AI/ML**
- **Google ADK** - Agent Development Kit
- **Gemini 2.0 Flash** - Large language model
- **BigQuery** - Vector search and data storage
- **BigFrames** - Data processing
- **Python** - AI pipeline execution

### **File Processing**
- **PDF Parse** - PDF text extraction
- **Mammoth** - DOCX processing
- **XML2JS** - XML parsing
- **Marked** - Markdown processing

## 🚀 Quick Start

### **Prerequisites**
- Node.js 16+ and npm
- Python 3.8+
- Google Cloud Platform account (for BigQuery)
- Google ADK installed

### **1. Clone the Repository**
```bash
git clone <repository-url>
cd test_case_generation
```

### **2. Backend Setup**
```bash
cd backend
npm install
cp env.example .env
# Edit .env with your configuration
npm start
```

### **3. Frontend Setup**
```bash
cd frontend
npm install
npm start
```

### **4. AI Pipeline Setup**
```bash
# Install Python dependencies
pip install google-adk
pip install pypdf python-docx beautifulsoup4
pip install pandas bigframes
pip install litellm

# Configure Google Cloud credentials
export GOOGLE_APPLICATION_CREDENTIALS="path/to/your/service-account-key.json"
```

### **5. Access the Application**
- Frontend: http://localhost:3000
- Backend API: http://localhost:5000
- Health Check: http://localhost:5000/api/health

## 📋 Usage Guide

### **Step 1: Input**
- **Upload Document**: Upload PDF, DOCX, XML, or Markdown files
- **Text Input**: Enter software specifications directly

### **Step 2: Generation**
- AI agents analyze your input
- Generate comprehensive test cases
- Apply compliance standards mapping

### **Step 3: Review**
- Review generated test cases
- Select cases to approve
- Provide feedback for regeneration

### **Step 4: Integration**
- Final integration process
- Export test cases in multiple formats
- Generate documentation and reports

## 🔧 Configuration

### **Environment Variables**
```bash
# Server
PORT=5000
NODE_ENV=development
FRONTEND_URL=http://localhost:3000

# Python/ADK
PYTHON_PATH=python
ADK_MODEL=gemini-2.0-flash

# Google Cloud
GOOGLE_APPLICATION_CREDENTIALS=path/to/key.json
PROJECT_ID=your-project-id
DATASET_ID=your-dataset-id
```

### **File Upload Limits**
- Maximum file size: 10MB
- Supported formats: PDF, DOCX, XML, Markdown, TXT
- Automatic text extraction and processing

## 📊 Generated Test Cases

### **Traditional Format**
- **Test Case ID**: Unique identifier
- **Title**: Descriptive title
- **Description**: Detailed test scenario
- **Test Steps**: Step-by-step instructions
- **Expected Results**: Expected outcomes
- **Priority**: High/Medium/Low
- **Edge Cases**: Boundary conditions
- **Confidence Score**: AI-generated quality score

### **Gherkin (BDD) Format**
- **Scenario Structure**: Given-When-Then format
- **Tags**: Categorization (@functional, @security, @hipaa)
- **Examples**: Data-driven test cases
- **Business Language**: Stakeholder-friendly descriptions

## 🔒 Security & Privacy

- **Data Masking**: Automatic PII anonymization
- **Secure Processing**: No persistent storage of sensitive data
- **Access Controls**: Session-based authentication
- **Rate Limiting**: API protection against abuse
- **CORS Protection**: Cross-origin request security

## 📈 Performance

- **Concurrent Processing**: Multiple agents working in parallel
- **Caching**: Session data persistence
- **Optimized UI**: Smooth animations and transitions
- **Responsive Design**: Works on all device sizes
- **Error Handling**: Graceful failure recovery

## 🧪 Testing

### **Frontend Testing**
```bash
cd frontend
npm test
```

### **Backend Testing**
```bash
cd backend
npm test
```

### **API Testing**
```bash
# Health check
curl http://localhost:5000/api/health

# File upload
curl -X POST -F "file=@document.pdf" http://localhost:5000/api/upload
```

## 📦 Deployment

### **Development**
```bash
# Start backend
cd backend && npm run dev

# Start frontend
cd frontend && npm start
```

### **Production**
```bash
# Build frontend
cd frontend && npm run build

# Start backend
cd backend && npm start
```

### **Docker (Optional)**
```dockerfile
# Backend Dockerfile
FROM node:16
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
EXPOSE 5000
CMD ["npm", "start"]
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 API Documentation

### **Endpoints**

#### **File Upload**
```http
POST /api/upload
Content-Type: multipart/form-data
Body: file (PDF, DOCX, XML, Markdown, TXT)
```

#### **Text Input**
```http
POST /api/text-input
Content-Type: application/json
Body: { "text": "software requirements...", "sessionId": "unique-id" }
```

#### **Generate Test Cases**
```http
POST /api/generate-test-cases
Content-Type: application/json
Body: { "sessionId": "unique-id" }
```

#### **Approve Test Cases**
```http
POST /api/approve-test-cases
Content-Type: application/json
Body: { "sessionId": "unique-id", "approved": true }
```

#### **Provide Feedback**
```http
POST /api/provide-feedback
Content-Type: application/json
Body: { "sessionId": "unique-id", "feedback": "improvement suggestions..." }
```

#### **Download Test Cases**
```http
GET /api/download/:sessionId
Response: JSON file with test cases
```

## 🆘 Support

- **Documentation**: Check this README and inline code comments
- **Issues**: Create an issue in the repository
- **Discussions**: Use GitHub Discussions for questions
- **Email**: Contact the development team

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Google ADK team for the agent development framework
- React and Tailwind CSS communities
- Healthcare compliance standards organizations
- Open source contributors

---

**Note**: This application is designed for healthcare software compliance testing. Ensure all generated test cases are reviewed by qualified compliance professionals before implementation in production environments.

## 🔮 Future Enhancements

- [ ] Integration with test management tools (Jira, TestRail)
- [ ] Real-time collaboration features
- [ ] Advanced analytics and reporting
- [ ] Multi-language support
- [ ] Mobile application
- [ ] CI/CD pipeline integration
- [ ] Machine learning model improvements
- [ ] Enhanced regulatory standards database




