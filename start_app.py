#!/usr/bin/env python3
"""
Blood Test Analysis System - Startup Script
Run this script to launch the enhanced blood test analyzer
"""

import subprocess
import sys
import os

def check_dependencies():
    """Check if required packages are installed"""
    required_packages = [
        'streamlit', 'pandas', 'numpy', 'plotly', 
        'fpdf', 'requests', 'dateutil'
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            if package == 'dateutil':
                import dateutil
            elif package == 'fpdf':
                from fpdf import FPDF  # fpdf2 package imports as fpdf
            else:
                __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print("❌ Missing required packages:")
        for pkg in missing_packages:
            print(f"   - {pkg}")
        print("\n💡 Please install missing packages:")
        print("   pip install -r requirements.txt")
        return False
    
    print("✅ All required packages are installed!")
    return True

def main():
    """Main startup function"""
    print("🩺 Blood Test Analysis System")
    print("=" * 50)
    print("Starting enhanced blood test analyzer with AI assistant...")
    print()
    
    # Check if we're in the right directory
    if not os.path.exists('blood_report_analyzer.py'):
        print("❌ Error: blood_report_analyzer.py not found!")
        print("Please make sure you're running this script from the project directory.")
        sys.exit(1)
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    print("\n🚀 Launching Blood Test Analysis System...")
    print("This will open in your web browser automatically.")
    print("If it doesn't open, go to: http://localhost:8501")
    print("\n💡 Features available:")
    print("   📋 Upload New Report - Add your blood test results")
    print("   📊 Report Analysis - Analyze individual reports")
    print("   🔍 Compare Reports - Track health trends over time")
    print("   🤖 AI Health Assistant - Get personalized insights")
    print("   📈 Patient History - View long-term health patterns")
    print("\n⚠️  Medical Disclaimer: For educational purposes only.")
    print("    Always consult healthcare professionals for medical advice.")
    print("\n" + "="*50)
    
    try:
        # Launch Streamlit app
        subprocess.run([sys.executable, "-m", "streamlit", "run", "blood_report_analyzer.py"], check=True)
    except KeyboardInterrupt:
        print("\n\n👋 Application stopped by user.")
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Error starting application: {e}")
        print("Try running manually: streamlit run blood_report_analyzer.py")

if __name__ == "__main__":
    main()
