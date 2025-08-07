import streamlit as st
import os

# Print current working directory for troubleshooting
print("Current working directory:", os.getcwd())

# Page configuration (must be first Streamlit command)
st.set_page_config(page_title="Beisi Yuan - Resume", layout="centered")

# Header section
st.write("# Beisi Yuan")
st.write("Contact: (+65) 8XXX 5XXX | Email: yuan0158@e.ntu.edu.sg")
st.write("Languages: English (Business), Chinese (Native)")

# Profile photo section
st.markdown("---")
try:
    st.image("profile_photo.jpg", width=150, caption="Beisi Yuan")
except Exception as e:
    st.warning(f"Photo loading issue: {str(e)}")

# Professional Summary
st.markdown("---")
st.header("Professional Summary")
st.write("""
Skilled in market research, data analysis, and client reporting, with strong teamwork and communication abilities.  
Proficient in economic trend analysis, investment strategy development, and financial data interpretation.  
Experienced in team leadership, event coordination, and strategic delegation, with excellent organizational skills.
""")

# Skills section
st.markdown("---")
st.header("Core Skills")
st.subheader("Analytical Skills")
st.write("Market research | Data analysis | Economic trend analysis | Investment strategy development | Financial analysis")

st.subheader("Technical Proficiencies")
st.write("Microsoft Office (Word, PowerPoint, Excel) | Python | SQL")

# Work Experience
st.markdown("---")
st.header("Work Experience")

st.subheader("Euromonitor International - Consulting Intern")
st.write("Apr 2025 - Jul 2025")
st.write("""
- Contributed to APAC consulting projects at a leading global market research firm  
- Participated in two research projects covering consumer goods and market entry analysis  
- Conducted desk research and in-depth trade interviews; consolidated and analyzed large datasets  
- Drafted client-facing reports with insights and visualizations  
- Recognized by project managers for mastering research frameworks and delivering accurate data under tight deadlines  
- Demonstrated strong collaboration in cross-functional teams
""")

st.subheader("Capital Securities Co., Ltd, Country Wealth Management Center, Sichuan Branch - Intern")
st.write("Jun 2024 - Aug 2024")
st.write("""
- Leveraged financial terminals (e.g., WIND) to gather real estate sector data, maintaining regular updates  
- Conducted in-depth analysis of upstream, midstream, and downstream tiers in the real estate industry chain  
- Compared listed entities (e.g., Vanke A, Poly) across development models, operational metrics, and financial data  
- Assisted in developing in-depth real estate industry reports and created executive presentation PPTs
""")

st.subheader("Bank of China, Mianyang Branch, Business Department - Intern")
st.write("Jul 2023 - Aug 2023")
st.write("""
- Delivered banking services and financial products, learning features and applications  
- Engaged directly with clients to capture expectations, core needs, and key concerns for precise demand identification
""")

# Extracurricular Activities
st.markdown("---")
st.header("Extracurricular Activities")

st.subheader("English Debate Team of M.U.S.T, Captain")
st.write("May 2022 - May 2023")
st.write("""
- Organized and coordinated weekend training sessions for new team members  
- Managed participation in domestic and international debate competitions  
- Arranged mock debates with senior members and external referees to simulate competition pressure  
- Balanced responsibilities as both participant and organizer, handling heavy workloads and deadlines  
- Delegated tasks to junior members and coordinated with referees to ensure structured team progress
""")

# Education
st.markdown("---")
st.header("Education")

st.subheader("Nanyang Technological University, Singapore")
st.write("Jul 2025 - Jul 2026")

st.subheader("Macau University of Science and Technology, Macau SAR, China")
st.write("Sep 2021 - Jun 2025 | Bachelor of Applied Economics (Business)")

# Interests
st.markdown("---")
st.header("Interests")
st.write("• British Parliamentary Style Debating | • Guitar performance")
