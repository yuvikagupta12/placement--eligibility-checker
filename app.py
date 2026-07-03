import streamlit as st
import pandas as pd
import numpy as np

# 1. Page Configuration
st.set_page_config(page_title="Placement Analytics Engine", page_icon="📊", layout="wide")

def load_data():
    fallback_data = {
        "Student Name": ["hgdc", "uiko", "ujikjl", "uijkl", "kolp", "ftxdy"],
        "CGPA": [7.2, 8.5, 6.8, 7.9, 9.1, 6.4],
        "Skills": ["python, sql", "java, c++", "python", "javascript", "python, java, sql", "html"],
        "Branch": ["CSE", "ECE", "IT", "CSE", "AI&DS", "MECH"],
        "Placement Score": [20, 76, 48, 52, 60, 34]
    }
    try:
        df = pd.read_csv("placement_records.csv")
        df.columns = df.columns.str.strip()
        
        # Print columns to terminal to help us debug
        print("--- CSV COLUMNS FOUND: ---", list(df.columns))
        
        # Smart matching case-insensitive fix
        rename_map = {}
        for col in df.columns:
            c_low = col.lower()
            if 'name' in c_low:
                rename_map[col] = "Student Name"
            elif 'cgpa' in c_low or 'gpa' in c_low:
                rename_map[col] = "CGPA"
            elif 'branch' in c_low or 'stream' in c_low:
                rename_map[col] = "Branch"
            elif 'score' in c_low or 'placement' in c_low:
                rename_map[col] = "Placement Score"
            elif 'skill' in c_low:
                rename_map[col] = "Skills"
        
        df = df.rename(columns=rename_map)
        
        # Double check if CGPA was successfully mapped
        if "CGPA" not in df.columns:
            print("⚠️ CGPA column missing in CSV! Using fallback data instead.")
            return pd.DataFrame(fallback_data)
            
        return df
    except Exception as e:
        print(f"⚠️ Error reading CSV ({e}). Using fallback data.")
        return pd.DataFrame(fallback_data)
    
df_students = load_data()

# 3. Sidebar Navigation Panel (Directly mirrors your 6 terminal choices)
st.sidebar.title("🎮 Engine Control Panel")
choice = st.sidebar.radio(
    "Select a Feature to Execute:",
    [
        "1. Filter students by CGPA",
        "2. Bulk add students",
        "3. Calculate analytics",
        "4. Company Matcher",
        "5. Academic Leaderboard",
        "6. Automatic Forecasts"
    ]
)

st.title("🎓 Placement Analytics Engine Dashboard")
st.markdown("---")

# ==========================================
# FEATURE 1: FILTER STUDENTS BY CGPA
# ==========================================
if choice.startswith("1"):
    st.header("🔍 Feature 1: Filter Students by CGPA")
    
    min_cgpa, max_cgpa = st.slider("Select CGPA Target Range", 0.0, 10.0, (7.0, 10.0), step=0.1)
    filtered_df = df_students[(df_students["CGPA"] >= min_cgpa) & (df_students["CGPA"] <= max_cgpa)]
    
    st.metric(label="Students Meeting Criteria", value=len(filtered_df))
    st.dataframe(filtered_df, width="stretch", hide_index=True)

# ==========================================
# FEATURE 2: BULK ADD STUDENTS
# ==========================================
elif choice.startswith("2"):
    st.header("📥 Feature 2: Bulk Add Student Profiles")
    st.write("Input multiple new rows down below separated by commas.")
    
    bulk_input = st.text_area(
        "Enter data (Format: Name, CGPA, Branch, Placement Score)",
        placeholder="Rahul, 8.2, CSE, 65\nPriya, 7.8, IT, 50"
    )
    
    if st.button("Append to System Database", type="primary"):
        if bulk_input.strip():
            new_rows = []
            lines = bulk_input.strip().split("\n")
            for line in lines:
                parts = [p.strip() for p in line.split(",")]
                if len(parts) == 4:
                    new_rows.append({
                        "Student Name": parts[0],
                        "CGPA": float(parts[1]),
                        "Branch": parts[2],
                        "Placement Score": int(parts[3]),
                        "Skills": "None Specified"
                    })
            
            if new_rows:
                df_new = pd.DataFrame(new_rows)
                df_updated = pd.concat([df_students, df_new], ignore_index=True)
                st.success(f"Successfully staged {len(new_rows)} new profiles!")
                st.dataframe(df_updated.tail(len(new_rows) + 3), width="stretch", hide_index=True)
        else:
            st.warning("Please type entry lines into the box first.")

# ==========================================
# FEATURE 3: CALCULATE ANALYTICS
# ==========================================
elif choice.startswith("3"):
    st.header("📈 Feature 3: Academic System Analytics")
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Average System CGPA", f"{df_students['CGPA'].mean():.2f}")
    col2.metric("Highest Placement Score", f"{df_students['Placement Score'].max()}")
    col3.metric("Total Tracked Students", f"{len(df_students)}")
    
    st.subheader("Branch Breakdown Analysis")
    branch_stats = df_students.groupby("Branch").agg(
        Total_Students=("Student Name", "count"),
        Avg_CGPA=("CGPA", "mean")
    ).reset_index()
    st.dataframe(branch_stats, width="stretch", hide_index=True)

# ==========================================
# FEATURE 4: COMPANY MATCHER
# ==========================================
elif choice.startswith("4"):
    st.header("💼 Feature 4: Corporate Requirements Matcher")
    
    target_company = st.selectbox("Select Corporate Partner Criteria Set", ["TCS (6.0+)", "Infosys (6.5+)", "Wipro (7.0+)", "Accenture (7.5+)"])
    cgpa_cutoffs = {"TCS (6.0+)": 6.0, "Infosys (6.5+)": 6.5, "Wipro (7.0+)": 7.0, "Accenture (7.5+)": 7.5}
    cutoff = cgpa_cutoffs[target_company]
    
    eligible = df_students[df_students["CGPA"] >= cutoff]
    st.success(f"Found {len(eligible)} profiles matching {target_company} requirements.")
    st.dataframe(eligible, width="stretch", hide_index=True)

# ==========================================
# FEATURE 5: ACADEMIC LEADERBOARD
# ==========================================
elif choice.startswith("5"):
    st.header("🏆 Feature 5: Performance Ranking Leaderboard")
    
    sort_by = st.selectbox("Rank Primary Metric By:", ["Placement Score", "CGPA"])
    leaderboard_df = df_students.sort_values(by=sort_by, ascending=False).reset_index(drop=True)
    
    leaderboard_df.insert(0, "Rank Order Position", leaderboard_df.index + 1)
    st.dataframe(leaderboard_df, width="stretch", hide_index=True)

# ==========================================
# FEATURE 6: AUTOMATIC FORECASTS
# ==========================================
elif choice.startswith("6"):
    st.header("🔮 Feature 6: Predictive CTC Salary Forecasts")
    st.caption("Matches your terminal menu prediction arrays layout model output.")
    
    forecasts = []
    for idx, row in df_students.iterrows():
        calc_index = float(row["Placement Score"] * 0.4 + row["CGPA"] * 4.0)
        
        if calc_index >= 65:
            tier = "Tier 1 Super Dream (12+ LPA)"
        elif calc_index >= 45:
            tier = "Tier 2 Dream (7-12 LPA)"
        elif calc_index >= 35:
            tier = "Tier 3 Core Product (4.5-7 LPA)"
        else:
            tier = "Tier 4 Mass Recruiter (3.5-4.5 LPA)"
            
        forecasts.append({
            "Student Name": row["Student Name"],
            "Calculated Index Metric": round(calc_index, 1),
            "Forecast Matrix Assignment": tier
        })
        
    df_forecasts = pd.DataFrame(forecasts)
    st.dataframe(df_forecasts, width="stretch", hide_index=True)