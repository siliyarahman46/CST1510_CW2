def build_data_summary(df):
    if df.empty:
        return "The dataset is empty."

    summary = [
        f"Number of rows: {len(df)}",
        f"Columns: {', '.join(df.columns)}",
    ]

    for column in df.select_dtypes(include="number").columns:
        summary.append(
            f"{column}: average {df[column].mean():.2f}, "
            f"minimum {df[column].min()}, "
            f"maximum {df[column].max()}"
        )

    return "\n".join(summary)
from openai import OpenAI, OpenAIError


def ask_ai(question, df, api_key, history=None):
    client = OpenAI(
        api_key=api_key,
        base_url="https://api.groq.com/openai/v1"
    )

    messages = [
        {
            "role": "system",
            "content": (
                "Answer using the following data summary:\n"
                + build_data_summary(df)
            )
        }
    ]

    if history:
        messages.extend(history)

    messages.append({"role": "user", "content": question})

    try:
        reply = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=messages,
            temperature=0.2
        )
        return reply.choices[0].message.content
    except OpenAIError as error:
        return f"Request failed: {type(error).__name__}"