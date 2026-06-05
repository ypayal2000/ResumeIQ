def calculate_final_ats_score(skill_score, tfidf_score, embedding_score):
    """
    Calculate final ATS score using weighted average.

    Skill Score: 40%
    Embedding Score: 40%
    TF-IDF Score: 20%
    """

    final_score = (
        skill_score * 0.40 +
        embedding_score * 0.40 +
        tfidf_score * 0.20
    )

    return round(final_score, 2)


def get_candidate_status(final_score):
    """
    Give candidate status based on final ATS score.
    """

    if final_score >= 75:
        return "Strong Match"

    elif final_score >= 55:
        return "Moderate Match"

    else:
        return "Low Match"


def generate_recommendation(final_score, missing_skills):
    """
    Generate basic recommendation based on score and missing skills.
    """

    if final_score >= 75:
        return "Candidate is a strong match for this role."

    elif final_score >= 55:
        if missing_skills:
            return (
                "Candidate is a moderate match. "
                "They should improve these skills: "
                + ", ".join(missing_skills)
            )

        return "Candidate is a moderate match."

    else:
        if missing_skills:
            return (
                "Candidate has a low match. "
                "Major missing skills are: "
                + ", ".join(missing_skills)
            )

        return "Candidate has a low match for this role."