"""
Risk scorer service using OpenAI GPT-4 for clause risk assessment.

Evaluates individual contract clauses for risk level, assigns numerical
scores, and provides detailed justifications for each assessment.
"""

import json
from typing import List
from openai import OpenAI


class RiskScorer:
    """
    Scores the risk level of individual contract clauses using GPT-4.
    
    Each clause is evaluated on a 1-10 scale with a risk level classification
    (LOW, MEDIUM, HIGH, CRITICAL) and a detailed justification explaining
    the reasoning behind the assessment.
    """

    SYSTEM_PROMPT = """You are an expert legal risk analyst specializing in contract review. Your task is to assess the risk level of individual contract clauses.

For each clause, provide:
1. **risk_score**: A numerical score from 1 to 10 where:
   - 1-3: Low risk (standard, balanced terms favorable to both parties)
   - 4-5: Medium risk (some concerns but generally acceptable)
   - 6-7: High risk (significant concerns that should be addressed)
   - 8-10: Critical risk (severe issues that could cause major legal/financial exposure)

2. **risk_level**: One of: "low", "medium", "high", "critical"

3. **risk_justification**: A detailed 2-3 sentence explanation of why this risk score was assigned. Reference specific language in the clause, industry standards, and potential consequences.

Return your analysis as a JSON object with keys: risk_score, risk_level, risk_justification.

Consider these factors when scoring:
- Asymmetry of obligations between parties
- Deviation from industry-standard terms
- Potential financial exposure
- Enforceability concerns
- Ambiguous or overly broad language
- Missing protective provisions
- Regulatory compliance implications"""

    def __init__(self, api_key: str):
        """
        Initialize the risk scorer with an OpenAI API key.
        
        Args:
            api_key: Valid OpenAI API key for GPT-4 access.
        """
        self.client = OpenAI(api_key=api_key)

    def score_clause(self, clause_text: str, category: str) -> dict:
        """
        Score the risk of a single contract clause using GPT-4.
        
        Args:
            clause_text: The text content of the clause to evaluate.
            category: The clause category (e.g., 'Indemnification', 'Termination').
            
        Returns:
            dict: Contains 'risk_score' (int 1-10), 'risk_level' (str),
                  and 'risk_justification' (str).
                  
        Raises:
            Exception: If the OpenAI API call fails or returns invalid data.
        """
        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                response_format={"type": "json_object"},
                messages=[
                    {"role": "system", "content": self.SYSTEM_PROMPT},
                    {
                        "role": "user",
                        "content": (
                            f"Please assess the risk of the following {category} clause:\n\n"
                            f"\"{clause_text}\"\n\n"
                            f"Provide your risk assessment as JSON with risk_score, "
                            f"risk_level, and risk_justification."
                        )
                    }
                ],
                temperature=0.2,
                max_tokens=500
            )

            response_text = response.choices[0].message.content
            result = json.loads(response_text)

            # Validate and normalize the response
            risk_score = int(result.get("risk_score", 5))
            risk_score = max(1, min(10, risk_score))

            risk_level = result.get("risk_level", "medium").lower()
            valid_levels = {"low", "medium", "high", "critical"}
            if risk_level not in valid_levels:
                # Derive risk level from score if invalid
                if risk_score <= 3:
                    risk_level = "low"
                elif risk_score <= 5:
                    risk_level = "medium"
                elif risk_score <= 7:
                    risk_level = "high"
                else:
                    risk_level = "critical"

            risk_justification = result.get(
                "risk_justification",
                "Risk assessment completed but no detailed justification was provided."
            )

            return {
                "risk_score": risk_score,
                "risk_level": risk_level,
                "risk_justification": risk_justification
            }

        except json.JSONDecodeError as e:
            raise Exception(
                f"Failed to parse risk assessment response as JSON: {str(e)}"
            )
        except Exception as e:
            if "api_key" in str(e).lower() or "authentication" in str(e).lower():
                raise Exception(
                    "OpenAI API authentication failed. Please check your API key."
                )
            raise Exception(f"Risk scoring failed for {category} clause: {str(e)}")

    def score_all(self, clauses: List[dict]) -> List[dict]:
        """
        Score the risk of all clauses in a list.
        
        Iterates through each clause, sends it to GPT-4 for risk assessment,
        and augments the clause dictionary with risk_score, risk_level,
        and risk_justification fields.
        
        Args:
            clauses: List of clause dictionaries, each containing at minimum
                     'text' and 'category' keys.
                     
        Returns:
            List[dict]: The same clause list with added risk assessment fields:
                - risk_score (int): 1-10 risk score
                - risk_level (str): 'low', 'medium', 'high', or 'critical'
                - risk_justification (str): Explanation of the risk assessment
                
        Raises:
            Exception: If any individual clause scoring fails.
        """
        scored_clauses = []
        
        for clause in clauses:
            clause_text = clause.get("text", "")
            category = clause.get("category", "Other")
            
            try:
                risk_result = self.score_clause(clause_text, category)
                scored_clause = {**clause, **risk_result}
                scored_clauses.append(scored_clause)
            except Exception as e:
                # If individual scoring fails, assign a default medium risk
                scored_clause = {
                    **clause,
                    "risk_score": 5,
                    "risk_level": "medium",
                    "risk_justification": (
                        f"Automated risk assessment could not be completed: {str(e)}. "
                        f"A default medium risk score has been assigned. "
                        f"Manual review is recommended."
                    )
                }
                scored_clauses.append(scored_clause)
        
        return scored_clauses
