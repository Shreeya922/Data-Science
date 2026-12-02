
# Q11: Job Posting Parser
# Clean job posting text and analyze job requirements.

postings = [
    "Data Analyst | Kathmandu | 60000 | python, sql, excel",
    "  web developer|Pokhara|45000|html, css, javascript ",
    "ML Engineer | Lalitpur | 95000 | Python, Machine Learning, SQL"
]

my_skills = {"python", "sql", "html"}

jobs = []

# Part 1: Clean and organize the job postings
for posting in postings:

    # Split the posting using |
    parts = posting.split("|")

    # Remove extra spaces
    title = parts[0].strip().title()
    city = parts[1].strip().title()

    # Fix ML Engineer title formatting
    title = title.replace("Ml", "ML")

    salary = int(parts[2].strip())

    # Convert skills into lowercase list
    skills = [
        skill.strip().lower()
        for skill in parts[3].split(",")
    ]

    job = {
        "title": title,
        "city": city,
        "salary": salary,
        "skills": skills
    }

    jobs.append(job)

# Part 2: Display job information
for job in jobs:

    matching_skills = my_skills.intersection(job["skills"])

    match_count = len(matching_skills)
    total_skills = len(job["skills"])

    print(
        f"{job['title']:15} {job['city']:9} "
        f"NPR {job['salary']:>7,}  "
        f"match {match_count}/{total_skills}"
    )

# Part 3: Jobs requiring Python
python_jobs = [
    job["title"]
    for job in jobs
    if "python" in job["skills"]
]

print(f"Jobs needing Python: {python_jobs}")

# Part 4: Find the highest-paying job
highest_job = max(jobs, key=lambda job: job["salary"])

print(f"Highest salary: {highest_job['title']}")

# Part 5: First title in capital letters
first_title = jobs[0]["title"]

print(
    f"Title in capitals: {first_title.upper()} "
    f"| letters: {len(first_title.replace(' ', ''))}"
)