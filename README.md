# 🩺 Enhanced Blood Test Analysis System with AI Assistant

A comprehensive blood test analysis system that allows users to upload their reports over time, compare results, and get personalized AI-powered insights. The system stores patient data, tracks health trends, and provides intelligent suggestions through an AI chatbot that understands your medical history.

## 🌟 NEW Features

- **📋 Report Upload System**: Upload and store blood test reports over time
- **🔍 Report Comparison**: Compare current reports with previous ones to track health trends
- **🤖 Google Gemini AI Assistant**: Advanced AI chat powered by Google's Gemini model for personalized medical insights
- **📈 Patient History Tracking**: View trends and patterns in blood parameters over time
- **💾 Persistent Data Storage**: SQLite database to store patient reports securely
- **📊 Interactive Visualizations**: Dynamic charts showing parameter changes over time
- **🎯 Contextual AI Chat**: AI assistant that considers your specific blood test results when answering questions
- **⚕️ Medical Interpretations**: Clinical insights based on established reference ranges
- **👥 Gender-Specific Analysis**: Tailored interpretations based on patient gender
- **📋 Comprehensive Assessment**: Overall health assessment with recommendations

## 📊 Analyzed Parameters

The system analyzes the following blood parameters:

- **Hemoglobin (Hb)** - Oxygen-carrying protein levels
- **Platelet Count** - Blood clotting cell count
- **White Blood Cells (WBC)** - Immune system cell count
- **Red Blood Cells (RBC)** - Oxygen transport cell count
- **Mean Corpuscular Volume (MCV)** - Average red blood cell size
- **Mean Corpuscular Hemoglobin (MCH)** - Average hemoglobin per red blood cell
- **Mean Corpuscular Hemoglobin Concentration (MCHC)** - Concentration of hemoglobin in red blood cells

## 📁 Project Structure

```
Blood Test/
├── blood_report_analyzer.py    # NEW: Main application with upload, comparison & AI chat
├── start_app.py                # NEW: Easy startup script
├── gemini_chatbot.py            # NEW: Google Gemini AI chatbot with medical knowledge
├── chatbot.py                   # Basic rule-based chatbot (fallback)
├── ai_pathology_generator.py   # Core AI analysis and PDF generation
├── blood_count_dataset.csv     # Sample blood test dataset
├── blood_reports.db             # SQLite database (auto-created)
├── requirements.txt             # Updated Python dependencies
└── README.md                    # This file
```

## 🚀 Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Step 1: Clone or Download the Project

```bash
# If using git
git clone <repository-url>
cd "Blood Test"

# Or download and extract the project files
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Alternative Installation (Manual)

If you prefer to install packages individually:

```bash
pip install pandas numpy scikit-learn matplotlib seaborn streamlit plotly fpdf2 reportlab python-docx jinja2
```

## 🖥️ How to Run

### Method 1: Easy Startup (Recommended)

Use the included startup script:

```bash
python start_app.py
```

This will automatically check dependencies and launch the application.

### Method 2: Direct Launch

Launch the enhanced blood test analysis system directly:

```bash
streamlit run blood_report_analyzer.py
```

This will open a web browser with the new enhanced system featuring:
- **📋 Upload New Report**: Add blood test reports to the system
- **📊 Report Analysis**: Analyze individual reports with AI insights
- **🔍 Compare Reports**: Compare current vs previous reports to track trends
- **🤖 AI Health Assistant**: Chat with AI about your blood test results
- **📈 Patient History**: View health trends over time

### Optional: Generate Sample AI Reports

To generate sample AI pathology reports:

```bash
python ai_pathology_generator.py
```

### Optional: Test Google Gemini AI Chatbot

To test the Google Gemini AI chatbot functionality:

```bash
python gemini_chatbot.py
```

## 📋 NEW Usage Guide

### 1. 📋 Upload New Report
- Enter patient information (ID, name, age, gender)
- Input blood test values (hemoglobin, platelets, WBC, etc.)
- Add optional notes
- Save to database

### 2. 📊 Report Analysis
- Select a patient from the dropdown
- Choose a report date to analyze
- View color-coded parameter status (Normal/High/Low)
- See detailed interpretations for each parameter
- View visual charts of blood parameters

### 3. 🔍 Compare Reports
- Select a patient with multiple reports
- Choose two report dates to compare
- View side-by-side comparison with trend indicators
- See percentage changes and improvements/deteriorations
- Visual comparison charts

### 4. 🤖 AI Health Assistant
- Select a patient for contextual chat (optional)
- Ask questions about blood test results
- Get personalized AI responses based on your data
- Receive medical insights and suggestions
- Clear chat history when needed

### 5. 📈 Patient History
- View trends over time for each parameter
- Interactive line charts showing health progression
- Historical data table with all reports
- Identify patterns and long-term trends

## 🎯 Sample Dataset

The project includes a sample dataset (`blood_count_dataset.csv`) with:
- **400+ patient records**
- **Realistic blood parameter values**
- **Age range**: 22-70 years
- **Gender distribution**: Male and Female patients
- **Complete blood count parameters**

### Dataset Columns:
- `Age`: Patient age in years
- `Gender`: Male/Female
- `Hemoglobin`: Hemoglobin level (g/dL)
- `Platelet_Count`: Platelet count (cells/μL)
- `White_Blood_Cells`: WBC count (cells/μL)
- `Red_Blood_Cells`: RBC count (million cells/μL)
- `MCV`: Mean Corpuscular Volume (fL)
- `MCH`: Mean Corpuscular Hemoglobin (pg)
- `MCHC`: Mean Corpuscular Hemoglobin Concentration (g/dL)

## 🔬 AI Analysis Features

### Reference Ranges

The system uses clinically established reference ranges:

**Hemoglobin:**
- Male: 13.5-17.5 g/dL
- Female: 12.0-16.0 g/dL

**Platelet Count:** 150,000-450,000 cells/μL

**White Blood Cells:** 4,000-11,000 cells/μL

**Red Blood Cells:**
- Male: 4.5-6.0 million cells/μL
- Female: 4.0-5.5 million cells/μL

**MCV:** 80-100 fL

**MCH:** 27-33 pg

**MCHC:** 32-36 g/dL

### AI Interpretations

- **Low Values**: Potential anemia, deficiencies, or other conditions
- **High Values**: Possible polycythemia, infections, or disorders
- **Normal Values**: Confirmation of healthy ranges
- **Gender-Specific**: Tailored analysis based on patient gender
- **Age Considerations**: Context-aware interpretations

## 📊 Machine Learning Model

The project includes a Random Forest classifier that:
- Categorizes hemoglobin levels (Low/Normal/High)
- Achieves high accuracy in blood parameter classification
- Provides feature importance analysis
- Supports predictive analytics for patient health assessment

## ⚠️ Important Disclaimers

1. **Educational Purpose Only**: This system is designed for educational and research purposes
2. **Not Medical Advice**: Results should never replace professional medical consultation
3. **Healthcare Professional Required**: Always consult qualified healthcare providers
4. **Research Tool**: Intended for learning about AI in healthcare applications
5. **No Diagnostic Claims**: This system does not diagnose medical conditions

## 🛠️ Technical Requirements

### System Requirements
- **Operating System**: Windows, macOS, or Linux
- **Python Version**: 3.7 or higher
- **RAM**: Minimum 4GB recommended
- **Storage**: At least 100MB free space

### Dependencies
- `pandas`: Data manipulation and analysis
- `numpy`: Numerical computing
- `scikit-learn`: Machine learning algorithms
- `streamlit`: Web application framework
- `plotly`: Interactive visualizations
- `fpdf2`: PDF generation
- `matplotlib/seaborn`: Data visualization

## 🚨 Troubleshooting

### Common Issues

1. **Module Not Found Error**:
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

2. **Streamlit Won't Start**:
   ```bash
   streamlit --version
   streamlit run streamlit_app.py --server.port 8501
   ```

3. **PDF Generation Issues**:
   - Ensure `fpdf2` is installed correctly
   - Check file permissions in the directory

4. **Dataset Loading Error**:
   - Verify `blood_count_dataset.csv` is in the same directory
   - Check file encoding (should be UTF-8)

### Getting Help

If you encounter issues:
1. Check Python version compatibility
2. Verify all dependencies are installed
3. Ensure you're in the correct directory
4. Check file permissions

## 📈 Future Enhancements

Potential improvements and features:
- Integration with more blood parameters
- Advanced machine learning models
- Real-time data input capabilities
- Integration with medical databases
- Multi-language support
- Mobile application development
- Cloud deployment options

## 📄 File Descriptions

### Core Files

- **`blood_report_analyzer.py`**: 🆕 Main enhanced application with upload, comparison, and AI chat features
- **`gemini_chatbot.py`**: 🆕 Google Gemini AI-powered chatbot with advanced medical knowledge and contextual understanding
- **`start_app.py`**: 🆕 Easy startup script with dependency checking
- **`chatbot.py`**: Rule-based medical chatbot (fallback option)
- **`ai_pathology_generator.py`**: Core AI engine for pathology analysis and PDF generation
- **`blood_count_dataset.csv`**: Sample dataset with realistic blood test data
- **`requirements.txt`**: Updated list of required Python packages

### Generated Files

- **`blood_reports.db`**: SQLite database storing all patient reports (auto-created)
- **`AI_Pathology_Report_Patient_*.pdf`**: AI-generated comprehensive reports (when using legacy generator)

## 📚 Educational Value

This project demonstrates:
- **Healthcare AI Applications**: Practical use of AI in medical analysis
- **Data Science Workflow**: From data processing to report generation
- **Machine Learning Implementation**: Classification and prediction models
- **Web Application Development**: Interactive dashboard creation
- **PDF Automation**: Automated report generation
- **Medical Data Interpretation**: Understanding clinical reference ranges

## 🤝 Contributing

This is an educational project. Suggestions for improvements:
- Enhanced AI algorithms
- Additional blood parameters
- Better visualization features
- Improved user interface
- More comprehensive medical interpretations

## 📞 Support

For educational purposes and learning:
- Review the code comments for understanding
- Experiment with different parameters
- Try modifying the reference ranges
- Explore additional visualizations

---

**Remember**: This system is for educational purposes only and should never be used for actual medical diagnosis or treatment decisions. Always consult qualified healthcare professionals for medical advice.
