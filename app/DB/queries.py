from app.DB.connection import load_data, save_data

def save_summary(original_text, summary):
    summaries = load_data()

    new_summary = {
        "id": len(summaries) + 1,
        "original_text": original_text,
        "summary": summary
    }

    summaries.append(new_summary)
    save_data(summaries)

    return new_summary