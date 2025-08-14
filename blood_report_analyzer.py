import streamlit as st
import pandas as pd
import json
import os
from datetime import datetime, timedelta
import plotly.graph_objects as go
import plotly.express as px
from fpdf import FPDF
import sqlite3
from gemini_chatbot import GeminiMedicalChatbot

# Initialize database
def init_database():
    """Initialize SQLite database for storing patient reports"""
    conn = sqlite3.connect('blood_reports.db')
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS patient_reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id TEXT,
            patient_name TEXT,
            age INTEGER,
            gender TEXT,
            report_date DATE,
            hemoglobin REAL,
            platelet_count INTEGER,
            white_blood_cells INTEGER,
            red_blood_cells REAL,
            mcv REAL,
            mch REAL,
            mchc REAL,
            notes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()

class BloodReportAnalyzer:
    def __init__(self):
        self.reference_ranges = {
            'Hemoglobin': {'Male': (13.5, 17.5), 'Female': (12.0, 16.0)},
            'Platelet_Count': (150000, 450000),
            'White_Blood_Cells': (4000, 11000),
            'Red_Blood_Cells': {'Male': (4.5, 6.0), 'Female': (4.0, 5.5)},
            'MCV': (80, 100),
            'MCH': (27, 33),
            'MCHC': (32, 36)
        }
        
    def analyze_parameter(self, parameter, value, gender=None):
        """Analyze individual blood parameter"""
        try:
            value = float(value)
        except:
            return "Invalid", "Cannot analyze - invalid value format", "gray"
            
        if parameter == 'Hemoglobin':
            ranges = self.reference_ranges[parameter][gender] if gender else self.reference_ranges[parameter]['Female']
            if value < ranges[0]:
                return "Low", f"Below normal range ({ranges[0]}-{ranges[1]} g/dL)", "red"
            elif value > ranges[1]:
                return "High", f"Above normal range ({ranges[0]}-{ranges[1]} g/dL)", "orange"
            else:
                return "Normal", f"Within healthy range ({ranges[0]}-{ranges[1]} g/dL)", "green"
                
        elif parameter == 'Platelet_Count':
            low, high = self.reference_ranges[parameter]
            if value < low:
                return "Low", f"Below normal range ({low:,}-{high:,}/μL)", "red"
            elif value > high:
                return "High", f"Above normal range ({low:,}-{high:,}/μL)", "orange"
            else:
                return "Normal", f"Within healthy range ({low:,}-{high:,}/μL)", "green"
                
        elif parameter == 'White_Blood_Cells':
            low, high = self.reference_ranges[parameter]
            if value < low:
                return "Low", f"Below normal range ({low:,}-{high:,}/μL)", "red"
            elif value > high:
                return "High", f"Above normal range ({low:,}-{high:,}/μL)", "orange"
            else:
                return "Normal", f"Within healthy range ({low:,}-{high:,}/μL)", "green"
                
        elif parameter == 'Red_Blood_Cells':
            ranges = self.reference_ranges[parameter][gender] if gender else self.reference_ranges[parameter]['Female']
            if value < ranges[0]:
                return "Low", f"Below normal range ({ranges[0]}-{ranges[1]} M/μL)", "red"
            elif value > ranges[1]:
                return "High", f"Above normal range ({ranges[0]}-{ranges[1]} M/μL)", "orange"
            else:
                return "Normal", f"Within healthy range ({ranges[0]}-{ranges[1]} M/μL)", "green"
                
        elif parameter in ['MCV', 'MCH', 'MCHC']:
            low, high = self.reference_ranges[parameter]
            if value < low:
                return "Low", f"Below normal range ({low}-{high})", "red"
            elif value > high:
                return "High", f"Above normal range ({low}-{high})", "orange"
            else:
                return "Normal", f"Within healthy range ({low}-{high})", "green"
        
        return "Unknown", "Parameter analysis not available", "gray"
    
    def save_report(self, patient_data):
        """Save patient report to database"""
        conn = sqlite3.connect('blood_reports.db')
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO patient_reports 
            (patient_id, patient_name, age, gender, report_date, hemoglobin, platelet_count,
             white_blood_cells, red_blood_cells, mcv, mch, mchc, notes)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            patient_data.get('patient_id', ''),
            patient_data.get('patient_name', ''),
            patient_data.get('age', 0),
            patient_data.get('gender', ''),
            patient_data.get('report_date', datetime.now().date()),
            patient_data.get('hemoglobin', 0),
            patient_data.get('platelet_count', 0),
            patient_data.get('white_blood_cells', 0),
            patient_data.get('red_blood_cells', 0),
            patient_data.get('mcv', 0),
            patient_data.get('mch', 0),
            patient_data.get('mchc', 0),
            patient_data.get('notes', '')
        ))
        
        conn.commit()
        conn.close()
        
    def get_patient_history(self, patient_id):
        """Get patient's historical reports"""
        conn = sqlite3.connect('blood_reports.db')
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM patient_reports 
            WHERE patient_id = ? 
            ORDER BY report_date DESC
        ''', (patient_id,))
        
        reports = cursor.fetchall()
        conn.close()
        
        if reports:
            columns = ['id', 'patient_id', 'patient_name', 'age', 'gender', 'report_date',
                      'hemoglobin', 'platelet_count', 'white_blood_cells', 'red_blood_cells',
                      'mcv', 'mch', 'mchc', 'notes', 'created_at']
            return [dict(zip(columns, report)) for report in reports]
        return []
    
    def compare_reports(self, current_report, previous_report):
        """Compare current report with previous report"""
        parameters = ['hemoglobin', 'platelet_count', 'white_blood_cells', 
                     'red_blood_cells', 'mcv', 'mch', 'mchc']
        
        comparison = {}
        for param in parameters:
            current_val = current_report.get(param, 0)
            previous_val = previous_report.get(param, 0)
            
            if current_val and previous_val:
                change = current_val - previous_val
                percent_change = (change / previous_val) * 100 if previous_val != 0 else 0
                
                comparison[param] = {
                    'current': current_val,
                    'previous': previous_val,
                    'change': change,
                    'percent_change': percent_change,
                    'trend': 'improved' if abs(percent_change) < 5 else ('increased' if change > 0 else 'decreased')
                }
        
        return comparison

def main():
    st.set_page_config(
        page_title="Blood Report Analysis System",
        page_icon="🩺",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Initialize database
    init_database()
    analyzer = BloodReportAnalyzer()
    chatbot = GeminiMedicalChatbot()
    
    st.title("🩺 Blood Test Report Analysis System")
    st.markdown("---")
    
    # Sidebar for navigation
    st.sidebar.title("Navigation")
    page = st.sidebar.selectbox("Select Page", [
        "📋 Upload New Report",
        "📊 Report Analysis", 
        "🔍 Compare Reports",
        "🤖 AI Health Assistant",
        "📈 Patient History"
    ])
    
    if page == "📋 Upload New Report":
        st.header("Upload New Blood Test Report")
        
        with st.form("upload_report_form"):
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("Patient Information")
                patient_id = st.text_input("Patient ID")
                patient_name = st.text_input("Patient Name")
                age = st.number_input("Age", min_value=1, max_value=120, value=30)
                gender = st.selectbox("Gender", ["Male", "Female"])
                report_date = st.date_input("Report Date", value=datetime.now())
                
            with col2:
                st.subheader("Blood Test Results")
                hemoglobin = st.number_input("Hemoglobin (g/dL)", min_value=0.0, max_value=25.0, value=0.0, step=0.1)
                platelet_count = st.number_input("Platelet Count (/μL)", min_value=0, max_value=1000000, value=0, step=1000)
                white_blood_cells = st.number_input("White Blood Cells (/μL)", min_value=0, max_value=50000, value=0, step=100)
                red_blood_cells = st.number_input("Red Blood Cells (M/μL)", min_value=0.0, max_value=10.0, value=0.0, step=0.1)
                mcv = st.number_input("MCV (fL)", min_value=0.0, max_value=150.0, value=0.0, step=0.1)
                mch = st.number_input("MCH (pg)", min_value=0.0, max_value=50.0, value=0.0, step=0.1)
                mchc = st.number_input("MCHC (g/dL)", min_value=0.0, max_value=50.0, value=0.0, step=0.1)
                
            notes = st.text_area("Additional Notes")
            
            submitted = st.form_submit_button("Save Report")
            
            if submitted and patient_id and patient_name and hemoglobin > 0:
                patient_data = {
                    'patient_id': patient_id,
                    'patient_name': patient_name,
                    'age': age,
                    'gender': gender,
                    'report_date': report_date,
                    'hemoglobin': hemoglobin,
                    'platelet_count': platelet_count,
                    'white_blood_cells': white_blood_cells,
                    'red_blood_cells': red_blood_cells,
                    'mcv': mcv,
                    'mch': mch,
                    'mchc': mchc,
                    'notes': notes
                }
                
                analyzer.save_report(patient_data)
                st.success("✅ Report saved successfully!")
                st.balloons()
    
    elif page == "📊 Report Analysis":
        st.header("Blood Test Report Analysis")
        
        # Get all patients
        conn = sqlite3.connect('blood_reports.db')
        cursor = conn.cursor()
        cursor.execute("SELECT DISTINCT patient_id, patient_name FROM patient_reports ORDER BY patient_name")
        patients = cursor.fetchall()
        conn.close()
        
        if patients:
            patient_options = [f"{p[1]} ({p[0]})" for p in patients]
            selected_patient = st.selectbox("Select Patient", patient_options)
            
            if selected_patient:
                patient_id = selected_patient.split("(")[1].split(")")[0]
                reports = analyzer.get_patient_history(patient_id)
                
                if reports:
                    # Select report date
                    report_dates = [r['report_date'] for r in reports]
                    selected_date = st.selectbox("Select Report Date", report_dates)
                    
                    # Find selected report
                    selected_report = next((r for r in reports if r['report_date'] == selected_date), None)
                    
                    if selected_report:
                        st.subheader(f"Analysis for {selected_report['patient_name']} - {selected_date}")
                        
                        # Display patient info
                        col1, col2, col3, col4 = st.columns(4)
                        col1.metric("Age", f"{selected_report['age']} years")
                        col2.metric("Gender", selected_report['gender'])
                        col3.metric("Report Date", selected_report['report_date'])
                        
                        st.markdown("---")
                        
                        # Analyze parameters
                        parameters = {
                            'Hemoglobin': selected_report['hemoglobin'],
                            'Platelet_Count': selected_report['platelet_count'],
                            'White_Blood_Cells': selected_report['white_blood_cells'],
                            'Red_Blood_Cells': selected_report['red_blood_cells'],
                            'MCV': selected_report['mcv'],
                            'MCH': selected_report['mch'],
                            'MCHC': selected_report['mchc']
                        }
                        
                        st.subheader("📋 Parameter Analysis")
                        
                        for param, value in parameters.items():
                            if value > 0:
                                status, interpretation, color = analyzer.analyze_parameter(
                                    param, value, selected_report['gender']
                                )
                                
                                col1, col2, col3 = st.columns([1, 1, 3])
                                col1.write(f"**{param}**")
                                col2.write(f"**{value}**")
                                
                                if status == "Normal":
                                    col3.success(f"✅ {status}: {interpretation}")
                                elif status == "Low":
                                    col3.error(f"⚠️ {status}: {interpretation}")
                                elif status == "High":
                                    col3.warning(f"⚠️ {status}: {interpretation}")
                                else:
                                    col3.info(f"❓ {status}: {interpretation}")
                        
                        # Visualization
                        st.subheader("📊 Visual Analysis")
                        
                        # Create radar chart
                        fig = go.Figure()
                        
                        values = []
                        labels = []
                        colors = []
                        
                        for param, value in parameters.items():
                            if value > 0:
                                labels.append(param.replace('_', ' '))
                                values.append(value)
                                
                                status, _, color = analyzer.analyze_parameter(
                                    param, value, selected_report['gender']
                                )
                                colors.append(color)
                        
                        fig.add_trace(go.Bar(
                            x=labels,
                            y=values,
                            marker_color=colors,
                            text=values,
                            textposition='auto',
                        ))
                        
                        fig.update_layout(
                            title="Blood Parameters Overview",
                            xaxis_title="Parameters",
                            yaxis_title="Values",
                            height=500
                        )
                        
                        st.plotly_chart(fig, use_container_width=True)
                        
                        if selected_report['notes']:
                            st.subheader("📝 Additional Notes")
                            st.write(selected_report['notes'])
                else:
                    st.info("No reports found for this patient.")
        else:
            st.info("No patient reports found. Please upload a report first.")
    
    elif page == "🔍 Compare Reports":
        st.header("Compare Blood Test Reports")
        
        # Get all patients
        conn = sqlite3.connect('blood_reports.db')
        cursor = conn.cursor()
        cursor.execute("SELECT DISTINCT patient_id, patient_name FROM patient_reports ORDER BY patient_name")
        patients = cursor.fetchall()
        conn.close()
        
        if patients:
            patient_options = [f"{p[1]} ({p[0]})" for p in patients]
            selected_patient = st.selectbox("Select Patient for Comparison", patient_options)
            
            if selected_patient:
                patient_id = selected_patient.split("(")[1].split(")")[0]
                reports = analyzer.get_patient_history(patient_id)
                
                if len(reports) >= 2:
                    st.subheader("Select Reports to Compare")
                    
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.write("**Current Report**")
                        current_dates = [r['report_date'] for r in reports]
                        current_date = st.selectbox("Select Current Report Date", current_dates, key="current")
                        
                    with col2:
                        st.write("**Previous Report**")
                        previous_dates = [r['report_date'] for r in reports if r['report_date'] != current_date]
                        if previous_dates:
                            previous_date = st.selectbox("Select Previous Report Date", previous_dates, key="previous")
                        else:
                            st.warning("Please select a different date for current report")
                            return
                    
                    if st.button("Compare Reports"):
                        current_report = next((r for r in reports if r['report_date'] == current_date), None)
                        previous_report = next((r for r in reports if r['report_date'] == previous_date), None)
                        
                        if current_report and previous_report:
                            st.markdown("---")
                            st.subheader("📈 Comparison Results")
                            
                            comparison = analyzer.compare_reports(current_report, previous_report)
                            
                            for param, data in comparison.items():
                                param_display = param.replace('_', ' ').title()
                                
                                col1, col2, col3, col4 = st.columns([2, 1, 1, 2])
                                
                                col1.write(f"**{param_display}**")
                                col2.metric("Current", f"{data['current']:.2f}")
                                col3.metric("Previous", f"{data['previous']:.2f}")
                                
                                change = data['change']
                                percent_change = data['percent_change']
                                
                                if abs(percent_change) < 2:
                                    col4.success(f"📈 Stable ({percent_change:+.1f}%)")
                                elif change > 0:
                                    col4.warning(f"📈 Increased ({percent_change:+.1f}%)")
                                else:
                                    col4.error(f"📉 Decreased ({percent_change:+.1f}%)")
                            
                            # Create comparison visualization
                            st.subheader("📊 Visual Comparison")
                            
                            parameters = list(comparison.keys())
                            current_values = [comparison[p]['current'] for p in parameters]
                            previous_values = [comparison[p]['previous'] for p in parameters]
                            
                            fig = go.Figure()
                            
                            fig.add_trace(go.Bar(
                                name='Current Report',
                                x=[p.replace('_', ' ').title() for p in parameters],
                                y=current_values,
                                marker_color='lightblue'
                            ))
                            
                            fig.add_trace(go.Bar(
                                name='Previous Report',
                                x=[p.replace('_', ' ').title() for p in parameters],
                                y=previous_values,
                                marker_color='lightcoral'
                            ))
                            
                            fig.update_layout(
                                title=f"Report Comparison: {current_date} vs {previous_date}",
                                barmode='group',
                                height=500
                            )
                            
                            st.plotly_chart(fig, use_container_width=True)
                            
                elif len(reports) == 1:
                    st.info("Only one report found for this patient. Need at least 2 reports to compare.")
                else:
                    st.info("No reports found for this patient.")
        else:
            st.info("No patient reports found. Please upload reports first.")
    
    elif page == "🤖 AI Health Assistant":
        st.header("AI Health Assistant")
        st.write("Chat with our AI assistant about your blood test results and get personalized insights.")
        
        # Get all patients for context
        conn = sqlite3.connect('blood_reports.db')
        cursor = conn.cursor()
        cursor.execute("SELECT DISTINCT patient_id, patient_name FROM patient_reports ORDER BY patient_name")
        patients = cursor.fetchall()
        conn.close()
        
        patient_data = None
        
        if patients:
            st.subheader("Select Patient for Contextual Chat")
            patient_options = ["None (General Chat)"] + [f"{p[1]} ({p[0]})" for p in patients]
            selected_patient = st.selectbox("Select Patient", patient_options)
            
            if selected_patient != "None (General Chat)":
                patient_id = selected_patient.split("(")[1].split(")")[0]
                reports = analyzer.get_patient_history(patient_id)
                
                if reports:
                    # Get latest report
                    latest_report = reports[0]
                    patient_data = {
                        'Age': latest_report['age'],
                        'Gender': latest_report['gender'],
                        'Hemoglobin': latest_report['hemoglobin'],
                        'Platelet_Count': latest_report['platelet_count'],
                        'White_Blood_Cells': latest_report['white_blood_cells'],
                        'Red_Blood_Cells': latest_report['red_blood_cells'],
                        'MCV': latest_report['mcv'],
                        'MCH': latest_report['mch'],
                        'MCHC': latest_report['mchc']
                    }
                    
                    st.info(f"💡 Chatting with context of {latest_report['patient_name']}'s latest report from {latest_report['report_date']}")
        
        # Chat interface
        st.subheader("💬 Chat")
        
        if "chat_history" not in st.session_state:
            st.session_state.chat_history = []
        
        # Display chat history
        for message in st.session_state.chat_history:
            if message["role"] == "user":
                st.write(f"👤 **You:** {message['content']}")
            else:
                st.write(f"🤖 **AI Assistant:** {message['content']}")
            st.write("---")
        
        # Chat input
        user_input = st.text_input("Ask me anything about blood tests or your results:", key="chat_input")
        
        if st.button("Send") and user_input:
            # Add user message to history
            st.session_state.chat_history.append({"role": "user", "content": user_input})
            
            # Get AI response
            response = chatbot.generate_response(user_input, patient_data)
            
            # Add AI response to history
            st.session_state.chat_history.append({"role": "assistant", "content": response})
            
            # Clear input and refresh
            st.rerun()
        
        # Clear chat button
        if st.button("Clear Chat History"):
            st.session_state.chat_history = []
            st.rerun()
    
    elif page == "📈 Patient History":
        st.header("Patient History Overview")
        
        # Get all patients
        conn = sqlite3.connect('blood_reports.db')
        cursor = conn.cursor()
        cursor.execute("SELECT DISTINCT patient_id, patient_name FROM patient_reports ORDER BY patient_name")
        patients = cursor.fetchall()
        conn.close()
        
        if patients:
            patient_options = [f"{p[1]} ({p[0]})" for p in patients]
            selected_patient = st.selectbox("Select Patient", patient_options)
            
            if selected_patient:
                patient_id = selected_patient.split("(")[1].split(")")[0]
                reports = analyzer.get_patient_history(patient_id)
                
                if reports:
                    st.subheader(f"History for {reports[0]['patient_name']}")
                    
                    # Create DataFrame for visualization
                    df = pd.DataFrame(reports)
                    df['report_date'] = pd.to_datetime(df['report_date'])
                    df = df.sort_values('report_date')
                    
                    # Parameters to track
                    parameters = ['hemoglobin', 'platelet_count', 'white_blood_cells', 'red_blood_cells']
                    
                    for param in parameters:
                        if df[param].notna().any():
                            fig = px.line(
                                df, 
                                x='report_date', 
                                y=param,
                                title=f"{param.replace('_', ' ').title()} Trends Over Time",
                                markers=True
                            )
                            fig.update_layout(height=400)
                            st.plotly_chart(fig, use_container_width=True)
                    
                    # Show data table
                    st.subheader("📋 Report History Table")
                    display_df = df[['report_date', 'hemoglobin', 'platelet_count', 
                                   'white_blood_cells', 'red_blood_cells', 'notes']].copy()
                    display_df.columns = ['Date', 'Hemoglobin', 'Platelets', 'WBC', 'RBC', 'Notes']
                    st.dataframe(display_df, use_container_width=True)
                    
                else:
                    st.info("No reports found for this patient.")
        else:
            st.info("No patients found. Please upload reports first.")
    
    # Footer
    st.markdown("---")
    st.markdown("**⚠️ Medical Disclaimer:** This system is for educational purposes only. Always consult qualified healthcare professionals for medical advice.")

if __name__ == "__main__":
    main()
