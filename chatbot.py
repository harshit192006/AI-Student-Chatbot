import pandas as pd
from difflib import get_close_matches

# Load FAQ dataset
faq = pd.read_csv("student_faq.csv")

def get_response(user_input):
    user_input = user_input.lower().strip()

    questions = faq["Question"].str.lower().tolist()

    # Find the closest matching question
    matches = get_close_matches(user_input, questions, n=3, cutoff=0.5)

    if matches:
        best_match = matches[0]
        answer = faq.loc[
            faq["Question"].str.lower() == best_match,
            "Answer"
        ].values[0]
        return answer

    return (
        "🤖 Sorry, I couldn't find an exact answer.\n\n"
        "Try asking about:\n"
        "• Admission\n"
        "• Fees\n"
        "• Hostel\n"
        "• Library\n"
        "• Examination\n"
        "• Placement\n"
        "• Scholarship\n"
        "• Transport"
    )