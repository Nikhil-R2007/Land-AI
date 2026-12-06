from services.granite_service import generate_granite_response


def main() -> int:
    try:
        answer = generate_granite_response(
            "Introduce yourself as the LandWise AI assistant."
        )
    except (RuntimeError, ValueError) as error:
        print(f"IBM Granite connection failed: {error}")
        return 1

    print(answer)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
