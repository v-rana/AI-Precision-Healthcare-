# 🧬 AI Precision Healthcare Management Platform

A comprehensive AI-powered health management platform that enables users to input basic health details and receive personalized insights about their pharmacogenomic reports. This application combines genetic data analysis with AI-driven health recommendations to provide precision healthcare solutions.

![Python](https://img.shields.io/badge/python-v3.10+-blue.svg)
![Streamlit](https://img.shields.io/badge/streamlit-v1.50+-red.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Status](https://img.shields.io/badge/status-active-brightgreen.svg)

## 🌟 Features

### Core Functionality
- **Personal Health Dashboard**: Comprehensive user profile management with health metrics tracking
- **Pharmacogenomic Analysis**: AI-powered genetic report processing and interpretation
- **Medication Management**: Track current medications and analyze genetic interactions
- **PDF Report Processing**: Upload and analyze genetic/health reports in PDF format
- **AI Health Assistant**: Interactive chatbot for personalized health guidance

### AI-Powered Insights
- **Genetic Variant Analysis**: Extract and interpret gene variants from uploaded reports
- **Drug Interaction Predictions**: Analyze potential medication interactions based on genetics
- **Personalized Recommendations**: Tailored health advice based on genetic profile
- **Risk Assessment**: Evaluate health risks based on genetic and lifestyle factors

### User Experience
- **Modern UI/UX**: Sleek, responsive design with gradient cards and intuitive navigation
- **Real-time Processing**: Instant analysis and feedback on uploaded health data
- **Secure Data Management**: User-specific data storage and privacy protection
- **Mobile Responsive**: Optimized for desktop and mobile devices

## 🚀 Quick Start

### Prerequisites
- Python 3.10 or higher
- OpenAI API key (for AI features)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/v-rana/AI-Precision-Healthcare-.git
   cd AI-Precision-Healthcare-
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
   
   Or using uv (recommended):
   ```bash
   uv pip install -r requirements.txt
   ```

3. **Set up environment variables**
   ```bash
   export OPENAI_API_KEY="your-openai-api-key-here"
   ```
   
   Or create a `.env` file:
   ```env
   OPENAI_API_KEY=your-openai-api-key-here
   ```

4. **Run the application**
   ```bash
   streamlit run streamlit_app.py
   ```

5. **Access the application**
   Open your browser and navigate to `http://localhost:8501`

## 📖 Usage Guide

### Getting Started
1. **Create Your Profile**: Enter basic health information (age, gender, lifestyle factors)
2. **Add Medications**: List current medications for interaction analysis
3. **Upload Reports**: Upload genetic/health reports in PDF format
4. **Get Insights**: Receive AI-powered analysis and recommendations
5. **Chat with AI**: Ask questions about your health and medications

### Key Workflows

#### Health Profile Setup
- Navigate to the sidebar to input personal information
- Add current medications and health conditions
- Upload genetic testing reports (23andMe, AncestryDNA, clinical reports)

#### Genetic Analysis
- Upload PDF reports through the file uploader
- AI automatically extracts gene variants and relevant information
- View processed genetic data in your profile

#### AI Health Assistant
- Click "Start Chat" to access the AI assistant
- Ask questions about:
  - Medication interactions
  - Genetic testing recommendations
  - Health risk factors
  - Lifestyle modifications

## 🏗️ Architecture

### Project Structure
```
AI-Precision-Healthcare-/
├── streamlit_app.py          # Main application interface
├── gene_context_service.py   # Genetic data processing
├── medication_service.py     # Medication management
├── user_info_service.py      # User profile management
├── user_profile_service.py   # Profile data aggregation
├── alldata_service.py        # Data integration service
├── Signatures/               # DSPy signatures for AI prompts
├── pdf_related/              # PDF processing utilities
├── data/                     # User data storage
│   └── user/                 # Individual user folders
├── requirements.txt          # Python dependencies
├── pyproject.toml           # Project configuration
└── README.md                # This file
```

### Technology Stack
- **Frontend**: Streamlit with custom CSS/HTML
- **AI/ML**: DSPy for prompt engineering, OpenAI GPT models
- **PDF Processing**: PyPDF for document analysis
- **Data Storage**: File-based storage with JSON/text formats
- **Language Models**: Integration with OpenAI API

### Core Components

#### Service Layer
- **Gene Context Service**: Processes genetic reports and extracts variants
- **Medication Service**: Manages user medications and interactions
- **User Info Service**: Handles demographic and health information
- **Profile Service**: Aggregates user data for comprehensive views

#### AI Components
- **DSPy Signatures**: Structured prompts for consistent AI responses
- **Chatbot Integration**: LangChain-powered conversational AI
- **Report Analysis**: Automated extraction of genetic information

## 🔧 Configuration

### Environment Variables
- `OPENAI_API_KEY`: Required for AI features and chatbot functionality

### Streamlit Configuration
The app uses Streamlit's native configuration. You can customize:
- Page title and icon
- Layout settings
- Theme preferences

### Data Storage
- User data is stored locally in the `data/user/{user_id}/` directory
- Each user gets a unique UUID-based folder
- Data includes: profile info, medications, genetic context, and uploaded files

## 🛡️ Privacy & Security

- **Local Data Storage**: All user data stored locally, not transmitted to external servers (except AI API calls)
- **UUID-based IDs**: Anonymous user identification system
- **Secure File Handling**: Safe PDF processing with validation
- **API Key Protection**: Environment-based configuration for sensitive keys

## 🤝 Contributing

We welcome contributions! Here's how to get started:

1. **Fork the repository**
2. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. **Make your changes**
4. **Add tests** (if applicable)
5. **Commit your changes**
   ```bash
   git commit -am 'Add some feature'
   ```
6. **Push to the branch**
   ```bash
   git push origin feature/your-feature-name
   ```
7. **Create a Pull Request**

### Development Guidelines
- Follow Python PEP 8 style guidelines
- Add docstrings to functions and classes
- Test your changes thoroughly
- Update documentation as needed

## 🚧 Roadmap

### Upcoming Features
- [ ] **Database Integration**: PostgreSQL/SQLite support for scalable data storage
- [ ] **User Authentication**: Secure login and registration system
- [ ] **Advanced Analytics**: Statistical analysis and trend visualization
- [ ] **Mobile App**: Native mobile application
- [ ] **API Endpoints**: RESTful API for third-party integrations
- [ ] **Multi-language Support**: Internationalization features
- [ ] **Enhanced Security**: End-to-end encryption for sensitive data

### Technical Improvements
- [ ] **Testing Suite**: Comprehensive unit and integration tests
- [ ] **Docker Support**: Containerized deployment options
- [ ] **CI/CD Pipeline**: Automated testing and deployment
- [ ] **Performance Optimization**: Caching and query optimization
- [ ] **Documentation**: API documentation and user guides

## 📊 Use Cases

### For Patients
- **Medication Optimization**: Understand how genetics affect drug response
- **Health Risk Assessment**: Identify genetic predispositions
- **Lifestyle Recommendations**: Get personalized health advice
- **Report Interpretation**: Understand complex genetic testing results

### For Healthcare Providers
- **Patient Education**: Help patients understand their genetic information
- **Treatment Planning**: Use genetic insights for medication selection
- **Risk Stratification**: Identify high-risk patients
- **Clinical Decision Support**: AI-assisted healthcare decisions

### For Researchers
- **Data Analysis**: Aggregate anonymized genetic data insights
- **Population Studies**: Understand genetic variant distributions
- **Drug Development**: Identify pharmacogenomic relationships
- **Clinical Trials**: Patient stratification and recruitment

## ⚠️ Disclaimers

- **Not Medical Advice**: This tool provides informational insights only and should not replace professional medical advice
- **Consult Healthcare Providers**: Always discuss genetic testing results and medication changes with qualified healthcare professionals
- **Data Accuracy**: AI-generated insights are based on available data and may not be 100% accurate
- **Privacy**: While we prioritize privacy, users should be aware of data handling practices

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**v-rana** - [GitHub Profile](https://github.com/v-rana)

## 🙏 Acknowledgments

- **OpenAI**: For providing advanced language models
- **Streamlit**: For the excellent web app framework
- **DSPy**: For structured prompt engineering capabilities
- **PyPDF**: For PDF processing functionality
- **LangChain**: For chatbot and AI integration tools

## 📞 Support

If you encounter any issues or have questions:

1. **Check the Issues**: Look through existing GitHub issues
2. **Create an Issue**: Report bugs or request features
3. **Discussions**: Join community discussions
4. **Documentation**: Review the code documentation

---

<div align="center">
  <p>Made with ❤️ for precision healthcare</p>
  <p>⭐ If you find this project useful, please give it a star! ⭐</p>
</div>