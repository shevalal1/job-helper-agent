import google.generativeai as genai  # type: ignore
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-3-flash-preview")

def generate_cover_letter(job_description, candidate_name, candidate_skills):
    prompt = f"""
You are an expert career coach and professional writer.
Write a compelling, personalized cover letter for the following:

Candidate Name: {candidate_name}
Candidate Skills: {candidate_skills}
Job Description: {job_description}

The cover letter should be:
- Professional and engaging
- Tailored to the specific job
- Highlight relevant skills
- Be 3-4 paragraphs long
- End with a strong closing statement
"""
    response = model.generate_content(prompt)
    return response.text

def analyze_job_fit(job_description, candidate_skills):
    prompt = f"""
Analyze how well this candidate fits the job and give a score out of 100.

Job Description: {job_description}
Candidate Skills: {candidate_skills}

Provide:
1. Fit Score (out of 100)
2. Matching skills
3. Missing skills
4. Recommendation
"""
    response = model.generate_content(prompt)
    return response.text

def main():
    print("=" * 50)
    print("   JOB APPLICATION HELPER AGENT")
    print("=" * 50)
    
    candidate_name = input("\nEnter your name: ")
    candidate_skills = input("Enter your skills (comma separated): ")
    
    print("\nPaste the job description (press Enter twice when done):")
    lines = []
    while True:
        line = input()
        if line == "":
            break
        lines.append(line)
    job_description = "\n".join(lines)
    
    print("\n🔍 Analyzing job fit...")
    fit_analysis = analyze_job_fit(job_description, candidate_skills)
    print("\n📊 JOB FIT ANALYSIS:")
    print(fit_analysis)
    
    print("\n✍️ Generating cover letter...")
    cover_letter = generate_cover_letter(job_description, candidate_name, candidate_skills)
    print("\n📄 YOUR COVER LETTER:")
    print(cover_letter)
    
    with open("cover_letter.txt", "w") as f:
        f.write(cover_letter)
    print("\n✅ Cover letter saved to cover_letter.txt")

if __name__ == "__main__":
    main()