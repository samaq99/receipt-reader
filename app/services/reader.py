from app.schemas import Receipt


def read_receipt(llm, text: str) -> Receipt:
    reader = llm.with_structured_output(Receipt,
method="function_calling")
    prompt = (
        "Read this receipt message from a driver.\n"
        "Dates are written as dd-mm-yy regardless of separator.\n\n"
        f"{text}"
    )
    return reader.invoke(prompt)
