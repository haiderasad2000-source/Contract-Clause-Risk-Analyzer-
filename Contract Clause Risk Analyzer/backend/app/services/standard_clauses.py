from typing import List, Dict

STANDARD_CLAUSES = [
    {
        "category": "Indemnity",
        "text": "Each party shall indemnify, defend, and hold harmless the other party from and against any claims, losses, damages, and expenses arising out of or related to the indemnifying party's breach of this Agreement."
    },
    {
        "category": "Liability",
        "text": "In no event shall either party be liable to the other for any indirect, incidental, consequential, or punitive damages arising out of this Agreement, except for breach of confidentiality or willful misconduct."
    },
    {
        "category": "Confidentiality",
        "text": "Recipient shall hold all Confidential Information in strict confidence and shall not disclose or use such Confidential Information except as necessary to perform its obligations under this Agreement."
    },
    {
        "category": "Termination",
        "text": "Either party may terminate this Agreement with prior written notice of thirty (30) days to the other party, or immediately upon the other party's material breach that is not cured within fifteen (15) days of written notice."
    },
    {
        "category": "Governing Law",
        "text": "This Agreement shall be governed by and construed in accordance with the laws of the State of Delaware, without regard to its conflict of laws principles."
    },
    {
        "category": "Intellectual Property",
        "text": "All intellectual property rights in any deliverables created by a party shall remain the exclusive property of that party, subject to any licenses expressly granted in this Agreement."
    },
    {
        "category": "Payment",
        "text": "Client shall pay Contractor the fees as set forth in the attached Schedule A, within thirty (30) days of receipt of invoice."
    },
    {
        "category": "Warranty",
        "text": "Contractor warrants that the deliverables will conform to the specifications and be free from defects in materials and workmanship for a period of one (1) year from acceptance."
    },
    {
        "category": "Assignment",
        "text": "Neither party may assign this Agreement without the prior written consent of the other party, except that a party may assign this Agreement to an affiliate or to a successor in connection with a merger or acquisition."
    },
    {
        "category": "Force Majeure",
        "text": "Neither party shall be liable for any delay or failure to perform resulting from causes outside its reasonable control, including but not limited to acts of God, war, terrorism, or governmental action."
    }
]

def get_standard_clauses() -> List[Dict]:
    return STANDARD_CLAUSES
