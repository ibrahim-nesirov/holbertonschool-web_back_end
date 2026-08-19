#!/usr/bin/env python3
"""Return students sorted by average score."""


def top_students(mongo_collection):
    """Return all students sorted by descending average score."""
    students = list(mongo_collection.find())
    for student in students:
        topics = student.get("topics", [])
        scores = [topic.get("score", 0) for topic in topics]
        student["averageScore"] = sum(scores) / len(scores) if scores else 0
    return sorted(students, key=lambda student: student["averageScore"],
                  reverse=True)
