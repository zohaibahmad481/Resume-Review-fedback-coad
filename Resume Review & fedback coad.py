from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Set


RECOMMENDED_JUNIOR_SKILLS = {
	"python",
	"javascript",
	"html",
	"css",
	"git",
	"github",
	"sql",
	"rest api",
	"flask",
	"django",
	"pandas",
	"numpy",
	"problem solving",
	"communication",
	"teamwork",
	"data structures",
	"algorithms",
	"oop",
}


@dataclass
class Resume:
	name: str = ""
	target_role: str = ""
	education: str = ""
	experience: str = ""
	projects: str = ""
	skills: List[str] = field(default_factory=list)
	certifications: str = ""
	internships: str = ""
	github_or_portfolio: str = ""
	resume_text: str = ""


def ask(prompt_text: str) -> str:
	return input(prompt_text).strip()


def normalize_skill_list(raw_skills: str) -> List[str]:
	if not raw_skills:
		return []
	parts = [part.strip().lower() for part in raw_skills.replace("/", ",").split(",")]
	return [part for part in parts if part]


def collect_resume() -> Resume:
	print("Resume Input Session")
	print("Enter short, honest answers. You can skip any field by pressing Enter.\n")

	resume = Resume()
	resume.name = ask("1. Full name: ")
	resume.target_role = ask("2. Target role: ")
	resume.education = ask("3. Education details: ")
	resume.experience = ask("4. Work experience or internship summary: ")
	resume.projects = ask("5. Projects you have built: ")
	resume.skills = normalize_skill_list(ask("6. Skills (comma-separated): "))
	resume.certifications = ask("7. Certifications or courses: ")
	resume.internships = ask("8. Internships or volunteering: ")
	resume.github_or_portfolio = ask("9. GitHub or portfolio link: ")
	resume.resume_text = ask("10. Paste full resume text (optional): ")
	return resume


def extract_mentions(text: str) -> Set[str]:
	lower_text = text.lower()
	mentioned = set()
	for skill in RECOMMENDED_JUNIOR_SKILLS:
		if skill in lower_text:
			mentioned.add(skill)
	return mentioned


def build_feedback(resume: Resume) -> List[str]:
	feedback: List[str] = []

	combined_text = " ".join(
		[
			resume.name,
			resume.target_role,
			resume.education,
			resume.experience,
			resume.projects,
			", ".join(resume.skills),
			resume.certifications,
			resume.internships,
			resume.github_or_portfolio,
			resume.resume_text,
		]
	).strip()

	mentioned_skills = extract_mentions(combined_text)
	listed_skills = set(resume.skills)
	all_skills = mentioned_skills | listed_skills

	if not resume.target_role:
		feedback.append("Add a clear target role so the resume feels focused.")

	if not resume.education:
		feedback.append("Include education details with degree, institute, and passing year.")

	if not resume.projects:
		feedback.append("Add 2 to 4 projects. Junior resumes are stronger when projects show real work.")

	if not resume.experience and not resume.internships:
		feedback.append("Mention internships, freelance work, volunteering, or labs if you do not have full-time experience.")

	if not resume.github_or_portfolio:
		feedback.append("Add a GitHub or portfolio link so employers can verify your work.")

	if len(all_skills) < 5:
		feedback.append("Your skill section looks thin. Add both technical and soft skills.")

	missing_skills = sorted(RECOMMENDED_JUNIOR_SKILLS - all_skills)
	if missing_skills:
		feedback.append(
			"Likely missing skills for a junior profile: " + ", ".join(missing_skills[:8]) + "."
		)

	if resume.resume_text and len(resume.resume_text.split()) < 60:
		feedback.append("The pasted resume text is very short. Add more detail and measurable outcomes.")

	if resume.projects and any(word in resume.projects.lower() for word in ["made", "built", "created", "deployed"]):
		feedback.append("Good: your project section already shows action words. Keep that style.")

	return feedback


def score_resume(resume: Resume) -> int:
	score = 0
	if resume.target_role:
		score += 10
	if resume.education:
		score += 15
	if resume.experience or resume.internships:
		score += 15
	if resume.projects:
		score += 20
	if resume.github_or_portfolio:
		score += 10
	if len(resume.skills) >= 5:
		score += 15
	if resume.certifications:
		score += 5

	total_keywords = len(extract_mentions(" ".join([resume.resume_text, resume.projects, resume.experience, ", ".join(resume.skills)])))
	score += min(total_keywords * 2, 10)
	return min(score, 100)


def main() -> None:
	resume = collect_resume()
	feedback = build_feedback(resume)
	score = score_resume(resume)

	print("\nHR Review")
	print("=" * 40)
	print(f"Candidate: {resume.name or 'Not provided'}")
	print(f"Target role: {resume.target_role or 'Not provided'}")
	print(f"Resume score: {score}/100")

	print("\nStrengths / Improvements")
	if feedback:
		for item in feedback:
			print(f"- {item}")
	else:
		print("- Your resume already covers the core junior-level basics.")

	print("\nBest next improvements")
	print("- Keep the resume to one page.")
	print("- Add numbers to projects and experience, such as users served, features built, or time saved.")
	print("- Tailor keywords to the job description before applying.")


if __name__ == "__main__":
	main()
