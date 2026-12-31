
import pandas as pd
import re
from typing import Dict


class CompetitorAnalysisAgent:

    def __init__(self):
        self.name = "Competitor Analysis Agent"
        self.dataset_path = "datasets/unicorn/Unicorn_Companies.csv"

        self.industry_mapping = {
            "ai": [
                "Artificial Intelligence",
                "Machine Learning",
                "AI"
            ],
            "healthcare": [
                "Healthcare",
                "Health",
                "Biotech",
                "Medical"
            ],
            "health": [
                "Healthcare",
                "Health",
                "Biotech",
                "Medical"
            ],
            "finance": [
                "Fintech",
                "Finance",
                "Payments"
            ],
            "fintech": [
                "Fintech",
                "Finance",
                "Payments"
            ],
            "education": [
                "Edtech",
                "Education"
            ],
            "edtech": [
                "Edtech",
                "Education"
            ],
            "security": [
                "Cybersecurity",
                "Security"
            ],
            "cybersecurity": [
                "Cybersecurity",
                "Security"
            ]
        }

        self.location_mapping = {
            "usa": ["United States", "USA", "US"],
            "india": ["India"],
            "uk": ["United Kingdom", "UK"]
        }

    def analyze_competitors(
        self,
        industry: str,
        location: str
    ) -> Dict:

        df = pd.read_csv(
            self.dataset_path,
            low_memory=False
        )

        # Validate required columns
        required_columns = ["Industry", "Country"]

        for column in required_columns:
            if column not in df.columns:
                raise ValueError(
                    f"Required dataset column missing: {column}"
                )

        # Clean dataset columns
        df["Industry"] = (
            df["Industry"]
            .fillna("")
            .astype(str)
        )

        df["Country"] = (
            df["Country"]
            .fillna("")
            .astype(str)
        )

        # Industry matching
        industry_key = industry.lower().strip()

        keywords = self.industry_mapping.get(
            industry_key,
            [industry]
        )

        def matches_industry(value):

            value = value.lower()

            for keyword in keywords:

                keyword = keyword.lower().strip()

                pattern = (
                    r"(?<![a-z0-9])"
                    + re.escape(keyword)
                    + r"(?![a-z0-9])"
                )

                if re.search(pattern, value):
                    return True

            return False

        filtered = df[
            df["Industry"].apply(matches_industry)
        ].copy()

        # Country filtering
        if location:

            location_key = location.lower().strip()

            countries = self.location_mapping.get(
                location_key,
                [location]
            )

            country_pattern = (
                r"(?<![a-z])(?:"
                + "|".join(
                    re.escape(country.lower())
                    for country in countries
                )
                + r")(?![a-z])"
            )

            filtered = filtered[
                filtered["Country"]
                .str.lower()
                .str.contains(
                    country_pattern,
                    regex=True,
                    na=False
                )
            ].copy()

        # Handle empty results
        if filtered.empty:

            return {
                "agent": self.name,
                "industry": industry,
                "location": location,
                "competitors_found": 0,
                "top_competitors": [],
                "competition_level": "Low"
            }

        # Convert valuation into a common unit (millions)
        if "Valuation ($B)" in filtered.columns:

            def parse_valuation(value):

                if pd.isna(value):
                    return 0

                value = (
                    str(value)
                    .strip()
                    .replace("$", "")
                    .replace(",", "")
                )

                multiplier = 1

                if value.upper().endswith("B"):
                    multiplier = 1000
                    value = value[:-1]

                elif value.upper().endswith("M"):
                    value = value[:-1]

                try:
                    return float(value) * multiplier

                except (ValueError, TypeError):
                    return 0

            filtered["valuation_number"] = (
                filtered["Valuation ($B)"]
                .apply(parse_valuation)
            )

            filtered = filtered.sort_values(
                "valuation_number",
                ascending=False
            )

        # Select available output columns
        available_columns = [
            column
            for column in [
                "Company",
                "Industry",
                "Country",
                "Valuation ($B)",
                "Total Raised"
            ]
            if column in filtered.columns
        ]

        # Select top five companies
        top_companies_df = (
            filtered[available_columns]
            .head(5)
            .copy()
        )

        # Replace NaN and missing values with None
        # so the FastAPI response can be serialized as JSON.
        top_companies_df = (
            top_companies_df
            .astype(object)
            .where(
                pd.notna(top_companies_df),
                None
            )
        )

        top_companies = (
            top_companies_df
            .to_dict("records")
        )

        # Determine competition level
        competition_level = (
            "High"
            if len(filtered) > 10
            else "Moderate"
        )

        return {
            "agent": self.name,
            "industry": industry,
            "location": location,
            "competitors_found": int(len(filtered)),
            "top_competitors": top_companies,
            "competition_level": competition_level
        }


competitor_agent = CompetitorAnalysisAgent()
