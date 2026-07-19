class AnalysisService:

    def analyze(self, ticker: str):

        raw = DataFetcher(ticker).fetch_all()

        financials = StatementBuilder().build(raw)

        historical = HistoricalProcessor().run(financials)

        forecast = ForecastEngine().run(historical)

        valuation = DCFEngine().run(forecast)

        return AnalysisResult(
            historical=historical,
            forecast=forecast,
            valuation=valuation,
        )