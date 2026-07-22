import re
from typing import List

class ClauseSplitter:
    @staticmethod
    def split(text: str) -> List[str]:
        if not text:
            return []

        patterns = [
            r'(?=\b(?:ARTICLE|Section|Clause)\s+\d+[\.\s])',
            r'(?=\n\s*\d+\.\s+)',
            r'(?=\n\s*\d+\.\d+\s+)'
        ]

        for pattern in patterns:
            split_text = re.split(pattern, text, flags=re.IGNORECASE)
            clauses = [s.strip() for s in split_text if s.strip()]
            if len(clauses) > 1:
                return clauses

        clauses = [p.strip() for p in re.split(r'\n\s*\n', text) if p.strip()]
        if len(clauses) > 1:
            return clauses

        return [text.strip()]
