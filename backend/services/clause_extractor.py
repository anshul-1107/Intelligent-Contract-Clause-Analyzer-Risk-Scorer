"""
Clause extractor service using OpenAI GPT-4 for intelligent clause identification.

Sends contract text to GPT-4 with structured prompts to identify, classify,
and extract individual clauses from legal documents.
"""

import json
from typing import List
from openai import OpenAI


class ClauseExtractor:
    """
    Extracts and classifies individual clauses from contract text using GPT-4.
    
    Uses OpenAI's GPT-4 model with JSON mode to reliably extract structured
    clause data including text, category classification, and confidence scores.
    """

    SYSTEM_PROMPT = """You are an expert legal contract analyst. Your task is to analyze the provided contract text and extract individual clauses.

For each clause you identify, provide:
1. **text**: The key text of the clause (2-4 sentences capturing the essential terms)
2. **category**: Classify into one of these categories:
   - Indemnification
   - Limitation of Liability
   - Termination
   - IP Assignment
   - Confidentiality
   - Force Majeure
   - Payment Terms
   - Warranty
   - Non-Compete
   - Data Protection
   - Governing Law
   - Dispute Resolution
   - Other
3. **confidence**: Your confidence in the classification (0.0 to 1.0)

Return your analysis as a JSON object with a single key "clauses" containing an array of clause objects.

Example format:
{
  "clauses": [
    {
      "text": "The clause text here...",
      "category": "Indemnification",
      "confidence": 0.95
    }
  ]
}

Important guidelines:
- Extract ALL significant clauses from the contract
- Be thorough - do not miss any important contractual provisions
- Focus on legally significant terms and obligations
- Provide accurate confidence scores based on how clearly the text fits the category
- If a clause spans multiple topics, classify by the primary/dominant topic"""

    def __init__(self, api_key: str):
        """
        Initialize the clause extractor with an OpenAI API key.
        
        Args:
            api_key: Valid OpenAI API key for GPT-4 access.
        """
        self.client = OpenAI(api_key=api_key)

    def extract_clauses(self, text: str) -> List[dict]:
        """
        Extract and classify clauses from contract text using GPT-4.
        
        Sends the full contract text to GPT-4 with a detailed system prompt
        instructing the model to identify individual clauses, classify them
        into predefined categories, and return structured JSON.
        
        Args:
            text: The full text content of the contract to analyze.
            
        Returns:
            List[dict]: List of clause dictionaries, each containing:
                - text (str): The clause text
                - category (str): The clause category
                - confidence (float): Classification confidence (0.0-1.0)
                
        Raises:
            Exception: If the OpenAI API call fails or returns invalid data.
        """
        if not text or not text.strip():
            raise ValueError("Contract text is empty. Cannot extract clauses from empty text.")

        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                response_format={"type": "json_object"},
                messages=[
                    {"role": "system", "content": self.SYSTEM_PROMPT},
                    {
                        "role": "user",
                        "content": (
                            f"Please analyze the following contract and extract all "
                            f"significant clauses:\n\n{text}"
                        )
                    }
                ],
                temperature=0.1,
                max_tokens=4000
            )

            response_text = response.choices[0].message.content
            result = json.loads(response_text)

            clauses = result.get("clauses", [])
            
            if not clauses:
                raise ValueError(
                    "GPT-4 did not identify any clauses in the contract text. "
                    "The text may not contain recognizable contractual language."
                )

            # Validate and normalize each clause
            validated_clauses = []
            for clause in clauses:
                validated_clause = {
                    "text": clause.get("text", "").strip(),
                    "category": clause.get("category", "Other"),
                    "confidence": min(1.0, max(0.0, float(clause.get("confidence", 0.5))))
                }
                if validated_clause["text"]:
                    validated_clauses.append(validated_clause)

            return validated_clauses

        except json.JSONDecodeError as e:
            raise Exception(
                f"Failed to parse GPT-4 response as JSON: {str(e)}. "
                f"The model may have returned malformed output."
            )
        except Exception as e:
            if "api_key" in str(e).lower() or "authentication" in str(e).lower():
                raise Exception(
                    "OpenAI API authentication failed. Please check your API key."
                )
            elif "rate_limit" in str(e).lower():
                raise Exception(
                    "OpenAI API rate limit exceeded. Please wait and try again."
                )
            raise Exception(f"Clause extraction failed: {str(e)}")
