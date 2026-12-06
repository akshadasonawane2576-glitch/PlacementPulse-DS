def calculate_readiness(assessment_percentage, skill_gap_percentage, interview_practice_score):
    """
    Calculate an overall placement-readiness score.

    Inputs are percentages from 0 to 100.
    skill_gap_percentage represents the percentage of required skills
    that still need improvement; lower is better.
    """

    assessment_percentage = max(0, min(100, assessment_percentage))
    skill_gap_percentage = max(0, min(100, skill_gap_percentage))
    interview_practice_score = max(0, min(100, interview_practice_score))

    skill_readiness = 100 - skill_gap_percentage

    overall_score = (
        assessment_percentage * 0.40
        + skill_readiness * 0.35
        + interview_practice_score * 0.25
    )

    if overall_score >= 80:
        level = "Placement Ready"
        recommendation = (
            "Keep practising interviews and applying for suitable roles."
        )
    elif overall_score >= 60:
        level = "Nearly Ready"
        recommendation = (
            "Strengthen your weaker skills and continue interview practice."
        )
    else:
        level = "Needs Improvement"
        recommendation = (
            "Focus on fundamentals, complete assessments, and practise consistently."
        )

    return {
        "overall_score": round(overall_score, 1),
        "skill_readiness": round(skill_readiness, 1),
        "level": level,
        "recommendation": recommendation,
    }
