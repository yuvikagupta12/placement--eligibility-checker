import os
import numpy as np
import pandas as pd

class CompanyDatabase:
    """Manages structural corporate criteria and requirements datasets."""
    
    # Global structured company profile criteria matrix
    COMPANIES_DATA = {
        "TCS": {"cgpa": 6.0, "skills": [], "branches": ["AI&DS", "CSE", "IT", "ECE"]},
        "Infosys": {"cgpa": 6.5, "skills": ["python", "java"], "branches": ["AI&DS", "CSE", "IT"]},
        "Wipro": {"cgpa": 7.0, "skills": ["python", "sql"], "branches": ["AI&DS", "CSE"]},
        "Accenture": {"cgpa": 7.5, "skills": ["python"], "branches": ["AI&DS", "CSE"]},
        "Capgemini": {"cgpa": 6.5, "skills": ["java"], "branches": ["CSE", "IT"]},
        "Cognizant": {"cgpa": 7.0, "skills": ["python"], "branches": ["AI&DS", "CSE", "IT"]},
        "HCL": {"cgpa": 6.0, "skills": ["sql"], "branches": ["CSE", "IT", "ECE"]},
        "Deloitte": {"cgpa": 7.5, "skills": ["python", "sql"], "branches": ["AI&DS", "CSE"]}
    }

    @classmethod
    def get_dataframe(cls) -> pd.DataFrame:
        """Converts raw structural metadata configuration dictionary to an analytical Pandas DataFrame."""
        df = pd.DataFrame.from_dict(cls.COMPANIES_DATA, orient='index')
        df.index.name = 'Company'
        return df.reset_index()


class StudentProfile:
    """Validates, standardizes, and houses properties of an evaluated student profile."""
    
    def __init__(self, name: str, branch: str, cgpa: float, backlogs: int, tenth: float, twelfth: float, skills: list):
        self.name = name.strip()
        self.branch = branch.strip().upper()
        self.cgpa = float(cgpa)
        self.backlogs = int(backlogs)
        self.tenth = float(tenth)
        self.twelfth = float(twelfth)
        # Convert skills into standardized cleaned set for performance O(1) set operations
        self.skills = {s.strip().lower() for s in skills if s.strip()}
        
        # Qualitative credentials placeholders initialized via explicit method routine invocation
        self.projects = 0
        self.internships = 0
        self.certifications = 0

    def load_resume_metrics(self):
        """Interactive runtime exception-safe CLI reader tracking professional resume assets."""
        print("\n--- Resume Evaluation Credentials Entry ---")
        try:
            self.projects = int(input("Number of Independent/Academic Projects: ") or 0)
            self.internships = int(input("Number of Corporate/Research Internships: ") or 0)
            self.certifications = int(input("Number of Professional Certifications: ") or 0)
        except ValueError:
            print("⚠ Operational Warning: Non-integer caught during parsing. Resetting indices to 0.")
            self.projects = self.internships = self.certifications = 0


class PlacementAnalyticsEngine:
    """Core runtime orchestration unit handling vector matrices evaluations and records storage."""
    
    def __init__(self, storage_path: str = "placement_records.csv"):
        self.storage_path = storage_path
        self.companies_df = CompanyDatabase.get_dataframe()
        
    def evaluate_profile(self, student: StudentProfile):
        """Applies highly efficient element-wise logic parsing and calculations across structures."""
        student.load_resume_metrics()
        
        # 1. High-Performance Score Formulations via Matrix Math
        placement_score = round(
            min((student.cgpa / 10.0) * 40.0, 40.0) +
            (20.0 if student.backlogs == 0 else 0.0) +
            min((student.tenth / 100.0) * 15.0, 15.0) +
            min((student.twelfth / 100.0) * 15.0, 15.0) +
            min(len(student.skills) * 2.0, 10.0)
        )
        
        resume_score = (
            min(student.projects * 10, 40) +
            min(student.internships * 15, 30) +
            min(student.certifications * 10, 30)
        )
        
        overall_score = round((placement_score + resume_score) / 2)
        
        # 2. Vectorized Multi-Criteria Verification using Pandas and Functional Lambdas
        eligibility_results = []
        missing_skills_pool = set()
        eligible_companies = []
        
        print("\n--- Corporate Criteria Evaluation Tracker ---")
        
        for _, row in self.companies_df.iterrows():
            comp_name = row['Company']
            req_branches = row['branches']
            req_cgpa = row['cgpa']
            req_skills = set(row['skills'])
            
            reasons = []
            
            # Match validations
            if student.branch not in req_branches:
                reasons.append("Branch restriction parameters unmet")
            if student.cgpa < req_cgpa:
                reasons.append(f"Insufficient CGPA (Required >= {req_cgpa})")
            if student.backlogs > 0:
                reasons.append("Active backlog filter clearance failed")
            if student.tenth < 60.0 or student.twelfth < 60.0:
                reasons.append("Secondary/Higher-Secondary academic thresholds floor unmet (<60%)")
                
            # Rigid subset evaluation: Student must possess ALL profile skills defined for a target corp
            is_skill_deficient = not req_skills.issubset(student.skills)
            if is_skill_deficient:
                reasons.append("Core algorithmic/technical skill gap identified")
                # Keep tracking skill gaps if basic academic constraints were cleanly cleared
                if len(reasons) == 1:
                    missing_skills_pool.update(req_skills - student.skills)
                    
            if not reasons:
                print(f"  ✅ {comp_name:<12} : ELIGIBLE")
                eligible_companies.append(comp_name)
            else:
                print(f"  ❌ {comp_name:<12} : NOT ELIGIBLE")
                for reason in reasons:
                    print(f"      ↳ Reason: {reason}")

        # 3. Formulate Outputs & Dashboard Logs
        self._display_summary_dashboard(placement_score, resume_score, overall_score, eligible_companies)
        self._display_gap_and_remediations(student, missing_skills_pool)
        self._display_compensation_forecast(overall_score)
        
        # 4. Persistence Pipeline Execution
        self._persist_to_csv(student, placement_score, resume_score, eligible_companies)

    def _display_summary_dashboard(self, p_score: int, r_score: int, o_score: int, targets: list):
        print("\n==================================================")
        print(f"             STUDENT EVALUATION SUMMARY           ")
        print("==================================================")
        print(f" Quantified Placement Score : {p_score:<3} / 100")
        print(f" Functional Resume Score    : {r_score:<3} / 100")
        print(f" Composite Match Rating     : {o_score:<3} / 100")
        print("--------------------------------------------------")
        print(" Eligible Pipeline Targets  :")
        if targets:
            for company in targets:
                print(f"   ⭐ {company}")
        else:
            print("   No corporate matching criteria resolved successfully.")

    def _display_gap_and_remediations(self, student: StudentProfile, gaps: set):
        print("\n--- Prescriptive Gap & Recommendation Matrices ---")
        if student.cgpa < 7.5:
            print("  💡 Action: Deploy academic buffers to escalate CGPA trajectory > 7.5.")
        if student.backlogs > 0:
            print("  💡 Action: Initiate immediate remediation to clear active backlogs.")
            
        cert_roadmap = {
            "python": "NPTEL / Coursera Core Python Specialization",
            "sql": "Oracle Database Certified SQL Associate",
            "java": "Oracle Certified Professional: Java SE Developer"
        }
        
        if gaps:
            print("\n  • Tech Competency Gaps Determined:")
            for skill in gaps:
                print(f"    - Missing Core Unit: {skill.upper()}")
            print("\n  • Targeted Learning Certification Maps:")
            for skill in gaps:
                print(f"    ✔ Suggested Track: [{cert_roadmap.get(skill, 'Industry Specialized Track Project')}]")
        else:
            print("  ⭐ Technical stack profile aligns seamlessly across accessible profiles.")

    def _display_compensation_forecast(self, overall_score: int):
        print("\n--- Predictive Compensation Forecasting ---")
        
        # Using NumPy arrays to efficiently implement vectorized salary logic ranges
        scores = np.array([overall_score])
        conditions = [
            (scores >= 85),
            (scores >= 70) & (scores < 85),
            (scores >= 50) & (scores < 70)
        ]
        choices = [
            "8.0 - 15.0 LPA (High-Tier Product/Differential Engine Package)",
            "5.0 - 8.0 LPA (Differential Corporate Systems Track)",
            "3.0 - 5.0 LPA (Standard Core Service Engineering Bracket)"
        ]
        
        # NumPy Select applies vector filtering mapping bounds seamlessly
        package = np.select(conditions, choices, default="Below 3.0 LPA (Basic Support & Operations Tier)")[0]
        print(f"  Forecasted CTC Bracket: {package}")

    def _persist_to_csv(self, student: StudentProfile, p_score: int, r_score: int, targets: list):
        """Appends evaluated records using memory-efficient Pandas I/O operations."""
        record_payload = {
            "Name": [student.name],
            "Branch": [student.branch],
            "CGPA": [student.cgpa],
            "Placement Score": [p_score],
            "Resume Score": [r_score],
            "Eligible Companies": [", ".join(targets) if targets else "None"]
        }
        
        new_row_df = pd.DataFrame(record_payload)
        
        # Check if file exists so we only write the header row once
        file_exists = os.path.exists(self.storage_path)
        
        # Append cleanly using mode='a'
        new_row_df.to_csv(
            self.storage_path, 
            mode='a', 
            index=False, 
            header=not file_exists, 
            encoding='utf-8'
        )
    def filter_students_by_cgpa(self, min_cgpa: float):
        if not os.path.exists(self.storage_path):
            print("No data file found yet!")
            return
            
        # 1. Load data skipping the header row
        df = pd.read_csv(self.storage_path, names=['name', 'branch', 'cgpa', 'p_score', 'r_score', 'targets'], skiprows=1)
        
        # 2. Convert CGPA to numbers safely
        df['cgpa'] = pd.to_numeric(df['cgpa'], errors='coerce')
        
        # 3. Filter the rows
        filtered_df = df[df['cgpa'] >= min_cgpa]
        
        print(f"\n--- Students with CGPA >= {min_cgpa} ---")
        print(filtered_df.to_string(index=False))
    def bulk_add_students(self, students_list: list):
        """Feature 2: Bulk upload multiple student records at once"""
        for data in students_list:
            self._persist_to_csv(
                student=data['student'],
                p_score=data['p_score'],
                r_score=data['r_score'],
                targets=data['targets']
            )
        print(f"\nSuccessfully added {len(students_list)} students to the CSV!")

    def calculate_analytics(self):
        """Feature 3: Calculate average scores across all records"""
        if not os.path.exists(self.storage_path):
            print("No data file found yet!")
            return
        # This code must be run at the main function level not inside an else block
       # 1. Load the data
        df = pd.read_csv(self.storage_path, names=['name', 'branch', 'cgpa', 'p_score', 'r_score', 'targets'], skiprows=1)
        
        # 2. Convert columns to numbers safely, forcing text errors to NaN
        df['p_score'] = pd.to_numeric(df['p_score'], errors='coerce')
        df['r_score'] = pd.to_numeric(df['r_score'], errors='coerce')
        
        # 3. Drop any rows that couldn't be converted
        df = df.dropna(subset=['p_score', 'r_score'])
        
        # 4. Calculate the averages
        avg_p = df['p_score'].mean()
        avg_r = df['r_score'].mean()

        print(f"Total Students Registered: {len(df)}")
        print(f"Average Placement Score: {avg_p:.2f}")
        print(f"Average Resilience Score: {avg_r:.2f}")
    def company_matcher(self):
        """Feature 1: Find all students targeting a specific company."""
        import pandas as pd
        import ast
        
        company_name = input("\nEnter Target Company to search (e.g., Google): ").strip().lower()
        print(f"\n--- Students targeting '{company_name.capitalize()}' ---")
        
        try:
            df = pd.read_csv(self.storage_path, header=None)
            found = False
            
            for _, row in df.iterrows():
                if len(row) <= 5:
                    continue
                    
                targets_val = row.iloc[5]
                targets = []
                
                # Handle if the cell is a Python list string e.g. "['hcl', 'wipro']" or a plain string "hcl"
                if isinstance(targets_val, str):
                    targets_val = targets_val.strip()
                    if targets_val.startswith('[') and targets_val.endswith(']'):
                        try:
                            targets = ast.literal_eval(targets_val)
                        except:
                            targets = [targets_val]
                    else:
                        targets = [targets_val]
                elif isinstance(targets_val, list):
                    targets = targets_val
                    
                if any(company_name == str(t).strip().lower() for t in targets):
                    print(f"- {row.iloc[0]} (Branch: {row.iloc[1]}, CGPA: {row.iloc[2]})")
                    found = True
                    
            if not found:
                print("No students found targeting this company.")
        except Exception as e:
            print(f"Error reading records: {e}")

    def academic_leaderboard(self):
        """Feature 2: Display top 5 students by CGPA or Placement Score."""
        import pandas as pd
        print("\n--- Academic Leaderboard Options ---")
        print("1. Sort by CGPA")
        print("2. Sort by Placement Score")
        metric_choice = input("Enter choice (1 or 2): ").strip()

        try:
            df = pd.read_csv(self.storage_path, header=None)
            
            if metric_choice == "1":
                col_idx, label = 2, "CGPA"
            elif metric_choice == "2":
                col_idx, label = 3, "Placement Score"
            else:
                print("Invalid choice.")
                return

            df[col_idx] = pd.to_numeric(df[col_idx], errors='coerce')
            top_5 = df.dropna(subset=[col_idx]).sort_values(by=col_idx, ascending=False).head(5)
            
            print(f"\n--- Top 5 Students by {label} ---")
            for i, (_, row) in enumerate(top_5.iterrows(), start=1):
                print(f"{i}. {row.iloc[0]:<15} | {label}: {row.iloc[col_idx]}")
        except Exception as e:
            print(f"Error generating leaderboard: {e}")

    def automatic_forecasts(self):
        """Feature 3: Print predicted CTC salary brackets for all students."""
        import pandas as pd
        print("\n--- Predicted CTC Salary Forecasts ---")
        
        try:
            df = pd.read_csv(self.storage_path, header=None)
            
            df[2] = pd.to_numeric(df[2], errors='coerce')
            df[3] = pd.to_numeric(df[3], errors='coerce')
            df[4] = pd.to_numeric(df[4], errors='coerce')
            df = df.dropna(subset=[2, 3, 4])
            
            if df.empty:
                print("No valid student records available to forecast.")
                return
                
            for _, row in df.iterrows():
                cgpa_percentage = (row.iloc[2] / 10.0) * 100
                performance_index = (cgpa_percentage * 0.4) + (row.iloc[3] * 0.4) + (row.iloc[4] * 0.2)
                
                if performance_index >= 90:
                    bracket = "Tier 1: 25+ LPA"
                elif performance_index >= 75:
                    bracket = "Tier 2: 12 - 25 LPA"
                elif performance_index >= 60:
                    bracket = "Tier 3: 6 - 12 LPA"
                else:
                    bracket = "Tier 4: Under 6 LPA"
                    
                print(f"Student: {row.iloc[0]:<12} | Index: {performance_index:.1f} | Forecast: {bracket}")
        except Exception as e:
            print(f"Error running forecasts: {e}")
if __name__ == "__main__":
        engine = PlacementAnalyticsEngine()             
        # 1. Sample Data Setup  
        bulk_data = [
            {
                "student": StudentProfile(name="Alice Smith", branch="CS", cgpa=9.2, backlogs=0, tenth=95.0, twelfth=92.0, skills=["Java"]),
            "p_score": 92, 
            "r_score": 88, 
            "targets": ["Google"]
            }
        ]

        # 2. choose which feature to run (Now dynamic!)
        print("\n--- Available Features ---")
        print("1. Filter students by CGPA")
        print("2. Bulk add students")
        print("3. Calculate analytics")
        print("4. Company Matcher")
        print("5. Academic Leaderboard")
        print("6. Automatic Forecasts")
        user_input = input("Enter choice (1, 2, 3, 4, 5, or 6): ")
        choice = int(user_input)

        if choice == 1:
            engine.filter_students_by_cgpa(8.0)
        elif choice == 2:
            print("\n--- Add a New Student ---")
            name = input("Enter Student Name: ")
            cgpa = float(input("Enter CGPA (e.g., 8.5): "))
            p_score = int(input("Enter Placement Score (0-100): "))
            r_score = int(input("Enter Resilience Score (0-100): "))
            targets = input("Enter Target Companies (separated by commas): ").split(",")
            
            # Strip accidental whitespace from company names
            targets = [t.strip() for t in targets]
            
            # Package it exactly how your bulk_add_students function expects it
            single_student_data = [
                {
                    "student": StudentProfile(
                        name=name, branch="Unknown", cgpa=cgpa, backlogs=0, 
                        tenth=0.0, twelfth=0.0, skills=[]
                    ),
                    "p_score": p_score,
                    "r_score": r_score,
                    "targets": targets
                }
            ]
            
            engine.bulk_add_students(single_student_data)
        elif choice == 3:
            engine.calculate_analytics()
        elif choice == 4:
            engine.company_matcher()
        elif choice == 5:
            engine.academic_leaderboard()
        elif choice == 6:
            engine.automatic_forecasts()
        