def validate_required_fields(record, required_fields):
    errors = []

    for field in required_fields:
        if field not in record:
            errors.append(f"Missing required field: {field}")

    return errors

if __name__ == "__main__":
    sample = {"name": "example"}
    required = ["name", "status"]

    results = validate_required_fields(sample, required)

    if results:
        for r in results:
            print(r)
    else:
        print("Record valid.")
