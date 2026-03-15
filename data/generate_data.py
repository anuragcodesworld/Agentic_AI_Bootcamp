"""
Synthetic data generator for KLU Student AI Agent.
Produces structured student data across 4 domains:
  - Competitive Programming (LeetCode, CodeChef, HackerRank)
  - LMS Academics (5 subjects with assignments)
  - Fests (Samyak, Surabhi)
  - KLSAC (club activities)
"""

import json
import random
from datetime import datetime, timedelta

random.seed(42)

# ---------- Helpers ----------

STUDENT_NAMES = [
    "Aarav Sharma", "Diya Patel", "Rohan Reddy", "Sneha Iyer", "Vikram Rao",
    "Ananya Das", "Karthik Nair", "Priya Gupta", "Arjun Kumar", "Meera Joshi",
    "Siddharth Menon", "Kavya Singh", "Rahul Verma", "Lakshmi Pillai", "Aditya Bhat",
    "Neha Kapoor", "Varun Desai", "Pooja Malhotra", "Harsh Chauhan", "Divya Rangan",
]

SUBJECTS = [
    "Physics", "Chemistry", "Mathematics",
    "Data Structures", "Computer Architecture",
]

ASSIGNMENT_NAMES = {
    "Physics": ["Wave Optics Lab Report", "Electromagnetism Problem Set", "Thermodynamics Assignment", "Quantum Mechanics Quiz"],
    "Chemistry": ["Organic Reactions Worksheet", "Titration Lab Report", "Periodic Trends Analysis", "Chemical Bonding Essay"],
    "Mathematics": ["Linear Algebra Problem Set", "Calculus Integration Drill", "Probability Assignment", "Differential Equations HW"],
    "Data Structures": ["Linked List Implementation", "Binary Tree Traversal", "Graph Algorithms Coding", "Sorting Benchmark Report"],
    "Computer Architecture": ["Pipeline Hazard Analysis", "Cache Simulation", "MIPS Assembly Lab", "Memory Hierarchy Report"],
}

CODECHEF_STARS = ["1-star", "2-star", "3-star", "4-star", "5-star"]

FEST_DATA = [
    {
        "fest_name": "Surabhi",
        "dates": "March 7th–8th, 2026",
        "registration_fees": "₹500 per participant",
        "event_lineup": [
            "Battle of Bands", "Street Dance Showdown", "Stand-Up Comedy Night",
            "Fashion Walk", "Short Film Festival", "Art Exhibition",
        ],
    },
    {
        "fest_name": "Samyak",
        "dates": "April 18th–20th, 2026",
        "registration_fees": "₹300 per participant",
        "event_lineup": [
            "Hackathon", "Robo Wars", "Code Sprint", "Paper Presentation",
            "Tech Quiz", "IoT Workshop", "AI/ML Panel Discussion",
        ],
    },
]

KLSAC_CLUBS = [
    "Coding Club", "Robotics Club", "Literary Club",
    "Photography Club", "Music Club", "Drama Club",
]


# ---------- Generators ----------

def generate_cp_data() -> list[dict]:
    """Generate competitive programming profiles."""
    docs = []
    for name in STUDENT_NAMES:
        student_id = f"KLU{random.randint(2100000, 2200000)}"

        # LeetCode
        lc_solved = random.randint(50, 600)
        lc_rank = random.randint(10000, 500000)
        docs.append({
            "text": (
                f"{name} (ID: {student_id}) has solved {lc_solved} problems on LeetCode "
                f"and holds a global rank of {lc_rank}."
            ),
            "metadata": {
                "name": name, "id": student_id, "platform": "LeetCode",
                "rank": lc_rank, "questions_solved": lc_solved,
            },
        })

        # CodeChef
        cc_solved = random.randint(30, 400)
        star = random.choice(CODECHEF_STARS)
        elo = random.randint(1200, 2200)
        cc_rank = random.randint(5000, 300000)
        docs.append({
            "text": (
                f"{name} (ID: {student_id}) is a {star} coder on CodeChef with an "
                f"ELO rating of {elo}. They have solved {cc_solved} problems and "
                f"hold a rank of {cc_rank}."
            ),
            "metadata": {
                "name": name, "id": student_id, "platform": "CodeChef",
                "rank": cc_rank, "questions_solved": cc_solved,
                "star_rating": star, "elo_rating": elo,
            },
        })

        # HackerRank
        hr_solved = random.randint(20, 300)
        hr_rank = random.randint(5000, 200000)
        docs.append({
            "text": (
                f"{name} (ID: {student_id}) has solved {hr_solved} challenges on "
                f"HackerRank and is ranked {hr_rank} globally."
            ),
            "metadata": {
                "name": name, "id": student_id, "platform": "HackerRank",
                "rank": hr_rank, "questions_solved": hr_solved,
            },
        })

    return docs


def generate_lms_data() -> list[dict]:
    """Generate LMS academic data — subjects & assignments."""
    docs = []
    base_date = datetime(2026, 3, 1)

    for name in STUDENT_NAMES:
        student_id = f"KLU{random.randint(2100000, 2200000)}"
        for subject in SUBJECTS:
            num_assignments = random.randint(0, 4)
            assignments = []
            available = list(ASSIGNMENT_NAMES[subject])
            random.shuffle(available)
            for i in range(num_assignments):
                due = base_date + timedelta(days=random.randint(1, 60))
                assignments.append({
                    "name": available[i],
                    "due_date": due.strftime("%Y-%m-%d"),
                })

            if assignments:
                assignment_str = "; ".join(
                    f"'{a['name']}' due {a['due_date']}" for a in assignments
                )
                text = (
                    f"{name} (ID: {student_id}) is enrolled in {subject} with "
                    f"{len(assignments)} pending assignment(s): {assignment_str}."
                )
            else:
                text = (
                    f"{name} (ID: {student_id}) is enrolled in {subject} with "
                    f"no pending assignments."
                )

            docs.append({
                "text": text,
                "metadata": {
                    "student_name": name, "id": student_id,
                    "subject": subject,
                    "assignments": json.dumps(assignments),
                    "num_assignments": len(assignments),
                },
            })

    return docs


def generate_fest_data() -> list[dict]:
    """Generate fest information for Samyak and Surabhi."""
    docs = []
    for fest in FEST_DATA:
        lineup_str = ", ".join(fest["event_lineup"])
        text = (
            f"KLU's {fest['fest_name']} fest is scheduled for {fest['dates']}. "
            f"Registration fee is {fest['registration_fees']}. "
            f"Event lineup includes: {lineup_str}."
        )
        docs.append({
            "text": text,
            "metadata": {
                "fest_name": fest["fest_name"],
                "upcoming_fest_dates": fest["dates"],
                "registration_fees": fest["registration_fees"],
                "event_lineup": json.dumps(fest["event_lineup"]),
            },
        })

    # Add a few student-specific fest registrations
    for name in random.sample(STUDENT_NAMES, 10):
        fest = random.choice(FEST_DATA)
        events = random.sample(fest["event_lineup"], k=random.randint(1, 3))
        events_str = ", ".join(events)
        text = (
            f"{name} has registered for {fest['fest_name']} and will "
            f"participate in: {events_str}."
        )
        docs.append({
            "text": text,
            "metadata": {
                "student_name": name,
                "fest_name": fest["fest_name"],
                "registered_events": json.dumps(events),
            },
        })

    return docs


def generate_klsac_data() -> list[dict]:
    """Generate KLSAC club and event management data."""
    docs = []
    base_date = datetime(2026, 3, 1)

    # Club-level information
    for club in KLSAC_CLUBS:
        meeting_date = base_date + timedelta(days=random.randint(1, 30))
        events_managed = random.randint(2, 10)
        text = (
            f"KLSAC {club} has an upcoming meeting on "
            f"{meeting_date.strftime('%B %d, %Y')}. The club has managed "
            f"{events_managed} events this semester."
        )
        docs.append({
            "text": text,
            "metadata": {
                "club_name": club,
                "upcoming_meetings": meeting_date.strftime("%Y-%m-%d"),
                "event_management_stats": events_managed,
            },
        })

    # Student-level club assignments
    for name in STUDENT_NAMES:
        clubs = random.sample(KLSAC_CLUBS, k=random.randint(1, 3))
        assignments_list = []
        for club in clubs:
            task = random.choice([
                "poster design", "event coordination", "logistics",
                "social media management", "volunteer management",
                "sponsorship outreach", "stage setup",
            ])
            assignments_list.append(f"{task} for {club}")

        assignments_str = "; ".join(assignments_list)
        text = (
            f"{name} is a member of KLSAC and has the following club assignments: "
            f"{assignments_str}."
        )
        docs.append({
            "text": text,
            "metadata": {
                "student_name": name,
                "club_assignments": json.dumps(assignments_list),
                "num_clubs": len(clubs),
            },
        })

    return docs


# ---------- Entrypoint ----------

def get_all_data() -> dict[str, list[dict]]:
    """Return all generated data keyed by collection name."""
    return {
        "cp_stats": generate_cp_data(),
        "lms_academics": generate_lms_data(),
        "fests": generate_fest_data(),
        "klsac": generate_klsac_data(),
    }


if __name__ == "__main__":
    data = get_all_data()
    for collection, docs in data.items():
        print(f"  {collection}: {len(docs)} documents")
    print("Synthetic data generated successfully.")
