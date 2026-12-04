def read_input(filepath: str) -> list[str]:
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read().splitlines()


def get_unique_ids(id_list: list[str]):
    return list(set(id_list))

def get_counts(id_list: list[str]):
    counts = []
    unique_ids = get_unique_ids(id_list)
    for item_id in unique_ids:
        counts.append({
            "id": int(item_id),
            "counts": id_list.count(item_id)
        })
    return sorted(counts, key=lambda x: x["counts"], reverse=True)

def multiply_most_ids(id_json: list[dict]) -> int:
    return id_json[0]["id"] * id_json[1]["id"] * id_json[2]["id"]

def multiply_least_ids(id_json: list[dict]) -> int:
    return id_json[-1]["id"] * id_json[-2]["id"] * id_json[-3]["id"]


if __name__ == "__main__":
    data = read_input("input.txt")
    counts = get_counts(data)
    print(multiply_most_ids(counts))
    print(multiply_least_ids(counts))