from src.titan.models.analysis_result import AnalysisResult


def main():

    result = AnalysisResult(
        company_name="Infosys",
        ticker="INFY.NS"
    )

    print(result)

    print()

    print(result.summary())

    print()

    print(result.to_dict())

    print()

    print(result.to_json())


if __name__ == "__main__":
    main()