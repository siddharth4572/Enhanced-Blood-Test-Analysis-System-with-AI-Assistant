import pandas as pd
import numpy as np
from fpdf import FPDF
from datetime import datetime
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import warnings
warnings.filterwarnings('ignore')

class PathologyReportPDF(FPDF):
    def __init__(self):
        super().__init__()
        self.set_auto_page_break(auto=True, margin=15)
        
    def header(self):
        self.set_font('Arial', 'B', 16)
        self.cell(0, 10, 'AI-POWERED PATHOLOGY REPORT', 0, 1, 'C')
        self.set_font('Arial', 'I', 10)
        self.cell(0, 10, f'Generated on: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}', 0, 1, 'C')
        self.ln(5)
        
    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')
        
    def add_section(self, title, content):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, title, 0, 1, 'L')
        self.set_font('Arial', '', 10)
        self.multi_cell(0, 6, content)
        self.ln(3)

class AIPathologyAnalyzer:
    def __init__(self):
        self.reference_ranges = {
            'Hemoglobin': {'Male': (13.5, 17.5), 'Female': (12.0, 16.0)},
            'Platelet_Count': {'Normal': (150000, 450000)},
            'White_Blood_Cells': {'Normal': (4000, 11000)},
            'Red_Blood_Cells': {'Male': (4.5, 6.0), 'Female': (4.0, 5.5)},
            'MCV': {'Normal': (80, 100)},
            'MCH': {'Normal': (27, 33)},
            'MCHC': {'Normal': (32, 36)}
        }
        
    def categorize_hemoglobin(self, value, gender):
        if gender == 'Male':
            if value < 13.5:
                return 'Low'
            elif value > 17.5:
                return 'High'
            else:
                return 'Normal'
        else:
            if value < 12.0:
                return 'Low'
            elif value > 16.0:
                return 'High'
            else:
                return 'Normal'
    
    def analyze_parameter(self, parameter, value, gender=None):
        if parameter == 'Hemoglobin':
            ranges = self.reference_ranges[parameter][gender]
            if value < ranges[0]:
                return f"Low ({value} < {ranges[0]})", "Below normal range - may indicate anemia"
            elif value > ranges[1]:
                return f"High ({value} > {ranges[1]})", "Above normal range - may indicate polycythemia"
            else:
                return f"Normal ({ranges[0]}-{ranges[1]})", "Within normal range"
        
        elif parameter == 'Platelet_Count':
            ranges = self.reference_ranges[parameter]['Normal']
            if value < ranges[0]:
                return f"Low ({value} < {ranges[0]})", "Thrombocytopenia - low platelet count"
            elif value > ranges[1]:
                return f"High ({value} > {ranges[1]})", "Thrombocytosis - high platelet count"
            else:
                return f"Normal ({ranges[0]}-{ranges[1]})", "Within normal range"
        
        elif parameter == 'White_Blood_Cells':
            ranges = self.reference_ranges[parameter]['Normal']
            if value < ranges[0]:
                return f"Low ({value} < {ranges[0]})", "Leukopenia - low white blood cell count"
            elif value > ranges[1]:
                return f"High ({value} > {ranges[1]})", "Leukocytosis - high white blood cell count"
            else:
                return f"Normal ({ranges[0]}-{ranges[1]})", "Within normal range"
        
        elif parameter == 'Red_Blood_Cells':
            ranges = self.reference_ranges[parameter][gender]
            if value < ranges[0]:
                return f"Low ({value} < {ranges[0]})", "Below normal range - may indicate anemia"
            elif value > ranges[1]:
                return f"High ({value} > {ranges[1]})", "Above normal range - may indicate polycythemia"
            else:
                return f"Normal ({ranges[0]}-{ranges[1]})", "Within normal range"
        
        elif parameter in ['MCV', 'MCH', 'MCHC']:
            ranges = self.reference_ranges[parameter]['Normal']
            if value < ranges[0]:
                return f"Low ({value} < {ranges[0]})", f"Below normal range for {parameter}"
            elif value > ranges[1]:
                return f"High ({value} > {ranges[1]})", f"Above normal range for {parameter}"
            else:
                return f"Normal ({ranges[0]}-{ranges[1]})", "Within normal range"
        
        return f"Value: {value}", "Analysis not available"
    
    def generate_overall_assessment(self, patient_data):
        issues = []
        normal_params = []
        
        age = patient_data['Age']
        gender = patient_data['Gender']
        
        # Analyze each parameter
        for param in ['Hemoglobin', 'Platelet_Count', 'White_Blood_Cells', 'Red_Blood_Cells', 'MCV', 'MCH', 'MCHC']:
            status, interpretation = self.analyze_parameter(param, patient_data[param], gender)
            if 'Low' in status or 'High' in status:
                issues.append(f"{param}: {interpretation}")
            else:
                normal_params.append(param)
        
        if not issues:
            return "All blood parameters are within normal ranges. No immediate concerns detected."
        else:
            assessment = f"The following parameters require attention:\n"
            for issue in issues:
                assessment += f"- {issue}\n"
            assessment += f"\nNormal parameters: {', '.join(normal_params)}"
            return assessment
    
    def generate_recommendations(self, patient_data):
        recommendations = []
        age = patient_data['Age']
        gender = patient_data['Gender']
        
        # Hemoglobin-based recommendations
        hb_status = self.categorize_hemoglobin(patient_data['Hemoglobin'], gender)
        if hb_status == 'Low':
            recommendations.append("- Consider iron supplementation and dietary changes")
            recommendations.append("- Investigate underlying causes of anemia")
        elif hb_status == 'High':
            recommendations.append("- Monitor for signs of polycythemia")
            recommendations.append("- Consider lifestyle modifications")
        
        # Platelet-based recommendations
        if patient_data['Platelet_Count'] < 150000:
            recommendations.append("- Monitor for bleeding tendencies")
            recommendations.append("- Avoid anticoagulant medications unless necessary")
        elif patient_data['Platelet_Count'] > 450000:
            recommendations.append("- Monitor for thrombotic events")
            recommendations.append("- Consider antiplatelet therapy if indicated")
        
        # WBC-based recommendations
        if patient_data['White_Blood_Cells'] < 4000:
            recommendations.append("- Monitor for signs of infection")
            recommendations.append("- Consider immune system evaluation")
        elif patient_data['White_Blood_Cells'] > 11000:
            recommendations.append("- Investigate for underlying infection or inflammation")
            recommendations.append("- Consider additional diagnostic tests")
        
        if not recommendations:
            recommendations.append("- Continue regular health monitoring")
            recommendations.append("- Maintain healthy lifestyle")
        
        return "\n".join(recommendations)

def generate_ai_pathology_report(patient_data, patient_id):
    analyzer = AIPathologyAnalyzer()
    pdf = PathologyReportPDF()
    pdf.add_page()
    
    # Patient Information
    pdf.add_section("PATIENT INFORMATION", 
                   f"Patient ID: {patient_id}\n"
                   f"Age: {patient_data['Age']} years\n"
                   f"Gender: {patient_data['Gender']}")
    
    # Laboratory Results
    lab_results = "PARAMETER\t\tVALUE\t\tSTATUS\n" + "-" * 60 + "\n"
    
    for param in ['Hemoglobin', 'Platelet_Count', 'White_Blood_Cells', 'Red_Blood_Cells', 'MCV', 'MCH', 'MCHC']:
        status, interpretation = analyzer.analyze_parameter(param, patient_data[param], patient_data['Gender'])
        lab_results += f"{param:<20} {patient_data[param]:<15} {status}\n"
    
    pdf.add_section("LABORATORY RESULTS", lab_results)
    
    # Detailed Analysis
    detailed_analysis = ""
    for param in ['Hemoglobin', 'Platelet_Count', 'White_Blood_Cells', 'Red_Blood_Cells', 'MCV', 'MCH', 'MCHC']:
        status, interpretation = analyzer.analyze_parameter(param, patient_data[param], patient_data['Gender'])
        detailed_analysis += f"{param}: {interpretation}\n"
    
    pdf.add_section("DETAILED ANALYSIS", detailed_analysis)
    
    # Overall Assessment
    overall_assessment = analyzer.generate_overall_assessment(patient_data)
    pdf.add_section("OVERALL ASSESSMENT", overall_assessment)
    
    # Recommendations
    recommendations = analyzer.generate_recommendations(patient_data)
    pdf.add_section("RECOMMENDATIONS", recommendations)
    
    # Disclaimer
    disclaimer = ("This report is generated by an AI system for informational purposes only. "
                 "It should not replace professional medical advice, diagnosis, or treatment. "
                 "Always consult with a qualified healthcare provider for medical concerns.")
    pdf.add_section("DISCLAIMER", disclaimer)
    
    # Save the PDF
    filename = f"AI_Pathology_Report_Patient_{patient_id}.pdf"
    pdf.output(filename)
    return filename

# Main execution
if __name__ == "__main__":
    # Load the dataset
    data = pd.read_csv('blood_count_dataset.csv')
    
    print("AI Pathology Report Generator")
    print("=" * 40)
    
    # Generate reports for first 5 patients as examples
    for i in range(min(5, len(data))):
        patient_data = data.iloc[i].to_dict()
        filename = generate_ai_pathology_report(patient_data, i + 1)
        print(f"Generated report: {filename}")
    
    print(f"\nGenerated {min(5, len(data))} AI-powered pathology reports!")
    print("Each report includes detailed analysis, interpretations, and recommendations.")
