"""
Demo data module for the Contract Clause Analyzer.

Provides realistic pre-built analysis results, Q&A responses, and document
metadata so the application can demonstrate its full functionality without
requiring an OpenAI API key.
"""

from models import (
    AnalysisResult, Clause, RiskLevel, DocumentInfo, ClauseCategory
)
from datetime import datetime
import uuid


# Full realistic software services agreement text for display purposes
DEMO_CONTRACT_TEXT = """
SOFTWARE SERVICES AGREEMENT

This Software Services Agreement ("Agreement") is entered into as of January 15, 2025 ("Effective Date"), by and between TechVentures Global Inc., a Delaware corporation with its principal offices at 1200 Innovation Drive, Suite 400, San Jose, CA 95134 ("Client"), and CloudNine Solutions Ltd., a corporation organized under the laws of the State of New York with offices at 350 Fifth Avenue, Suite 7200, New York, NY 10118 ("Service Provider").

RECITALS

WHEREAS, the Client desires to engage the Service Provider to develop, deploy, and maintain certain proprietary software solutions, including but not limited to a cloud-based enterprise resource planning (ERP) platform, customer relationship management (CRM) integrations, and data analytics dashboards; and

WHEREAS, the Service Provider possesses the expertise, personnel, and infrastructure necessary to deliver such services in accordance with industry best practices;

NOW, THEREFORE, in consideration of the mutual covenants and agreements set forth herein, and for other good and valuable consideration, the receipt and sufficiency of which are hereby acknowledged, the parties agree as follows:

1. INDEMNIFICATION

Service Provider shall indemnify, defend, and hold harmless Client and its officers, directors, employees, agents, successors, and assigns from and against any and all losses, damages, liabilities, deficiencies, claims, actions, judgments, settlements, interest, awards, penalties, fines, costs, or expenses of whatever kind, including reasonable attorneys' fees, arising out of or resulting from (a) any breach of any representation, warranty, or obligation of Service Provider under this Agreement; (b) any negligent or wrongful act or omission of Service Provider or its personnel in connection with the performance of the Services; or (c) any claim by a third party that the Services or any deliverable provided hereunder infringes or misappropriates such third party's intellectual property rights. Client's total indemnification obligations shall not exceed the aggregate fees paid under this Agreement during the twelve (12) month period immediately preceding the event giving rise to the claim. This indemnification provision shall survive termination or expiration of this Agreement for a period of three (3) years.

2. LIMITATION OF LIABILITY

IN NO EVENT SHALL EITHER PARTY BE LIABLE TO THE OTHER PARTY FOR ANY INCIDENTAL, INDIRECT, SPECIAL, CONSEQUENTIAL, OR PUNITIVE DAMAGES, REGARDLESS OF THE NATURE OF THE CLAIM, INCLUDING BUT NOT LIMITED TO LOST PROFITS, REVENUE, DATA, OR USE, WHETHER ARISING IN CONTRACT, TORT (INCLUDING NEGLIGENCE), STRICT LIABILITY, OR OTHERWISE, EVEN IF SUCH PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES. THE SERVICE PROVIDER'S TOTAL AGGREGATE LIABILITY ARISING OUT OF OR RELATED TO THIS AGREEMENT SHALL NOT EXCEED THE TOTAL FEES ACTUALLY PAID BY CLIENT TO SERVICE PROVIDER DURING THE SIX (6) MONTH PERIOD IMMEDIATELY PRECEDING THE EVENT GIVING RISE TO THE CLAIM. This limitation of liability is a fundamental element of the basis of the bargain between the parties.

3. TERMINATION

Either party may terminate this Agreement for convenience upon ninety (90) days' prior written notice to the other party. Either party may terminate this Agreement immediately upon written notice if the other party: (a) commits a material breach of this Agreement and fails to cure such breach within thirty (30) days after receiving written notice thereof; (b) becomes insolvent, files a petition in bankruptcy, or makes an assignment for the benefit of creditors; or (c) ceases to conduct business in the normal course. Upon termination, Service Provider shall deliver all work product completed to date and Client shall pay for all Services rendered and expenses incurred through the effective date of termination. Any provisions that by their nature should survive termination shall remain in full force and effect.

4. INTELLECTUAL PROPERTY ASSIGNMENT

All work product, inventions, discoveries, developments, improvements, software code, documentation, and materials created, conceived, or reduced to practice by Service Provider in connection with the performance of Services under this Agreement ("Work Product") shall be the sole and exclusive property of Client. Service Provider hereby irrevocably assigns to Client all right, title, and interest in and to the Work Product, including all intellectual property rights therein. Service Provider shall execute any documents and take any actions reasonably requested by Client to perfect, protect, or enforce Client's rights in the Work Product. Service Provider retains a non-exclusive, royalty-free license to use its pre-existing tools, frameworks, and methodologies that may be incorporated into the Work Product, provided that such license does not limit Client's rights in the Work Product.

5. CONFIDENTIALITY

Each party ("Receiving Party") agrees to hold in strict confidence all Confidential Information received from the other party ("Disclosing Party"). "Confidential Information" means any non-public information, technical data, trade secrets, or know-how disclosed by the Disclosing Party, whether in written, oral, electronic, or visual form, including but not limited to: business plans, financial data, customer lists, software source code, algorithms, system architectures, product roadmaps, and pricing strategies. The Receiving Party shall not use the Confidential Information for any purpose other than performing its obligations under this Agreement and shall restrict disclosure to employees and contractors who have a need to know and who are bound by obligations of confidentiality at least as restrictive as those contained herein. These obligations shall remain in effect for five (5) years from the date of disclosure.

6. FORCE MAJEURE

Neither party shall be liable for any failure or delay in performing its obligations under this Agreement to the extent that such failure or delay results from circumstances beyond the reasonable control of that party, including but not limited to: acts of God, natural disasters, epidemics or pandemics, war, terrorism, riots, embargoes, acts of civil or military authority, fire, floods, earthquakes, nuclear accidents, strikes or shortages of transportation, facilities, fuel, energy, labor, or materials, or failures of telecommunications or information technology infrastructure. The affected party shall promptly notify the other party in writing of the force majeure event and use commercially reasonable efforts to mitigate its effects and resume performance as soon as practicable.

7. PAYMENT TERMS

Client shall pay Service Provider in accordance with the fee schedule set forth in Exhibit A attached hereto. All invoices shall be submitted monthly in arrears and shall be due and payable within thirty (30) days of receipt. Late payments shall accrue interest at the rate of one and one-half percent (1.5%) per month, or the maximum rate permitted by applicable law, whichever is less. Service Provider reserves the right to suspend performance of Services if any undisputed invoice remains unpaid for more than forty-five (45) days after the due date. All fees are exclusive of applicable taxes, which shall be the responsibility of Client unless Client provides a valid tax exemption certificate.

8. WARRANTY

Service Provider warrants that: (a) the Services will be performed in a professional and workmanlike manner consistent with generally accepted industry standards; (b) the Services will materially conform to the specifications set forth in the applicable Statement of Work for a period of ninety (90) days following delivery ("Warranty Period"); (c) the Services and Work Product will not infringe any third party's intellectual property rights; and (d) Service Provider has the legal right and authority to enter into this Agreement and perform its obligations hereunder. If Client notifies Service Provider of a warranty defect during the Warranty Period, Service Provider shall, at its own expense, promptly correct the defect. THE FOREGOING WARRANTIES ARE EXCLUSIVE AND IN LIEU OF ALL OTHER WARRANTIES, WHETHER EXPRESS, IMPLIED, OR STATUTORY, INCLUDING WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE.

9. NON-COMPETE AND NON-SOLICITATION

During the term of this Agreement and for a period of twelve (12) months following its termination or expiration, Service Provider agrees that it shall not, directly or indirectly: (a) provide services that are substantially similar to the Services to any direct competitor of Client within the enterprise resource planning market; or (b) solicit for employment or hire any employee or contractor of Client who was involved in the performance or oversight of Services under this Agreement. Service Provider acknowledges that this restriction is reasonable in scope and duration given the sensitive nature of the work performed and the Confidential Information to which Service Provider will have access.

10. DATA PROTECTION AND PRIVACY

Service Provider shall comply with all applicable data protection and privacy laws and regulations, including but not limited to the General Data Protection Regulation (GDPR), the California Consumer Privacy Act (CCPA), and any other applicable state, federal, or international data protection laws. Service Provider shall implement and maintain appropriate technical and organizational security measures to protect any personal data processed in connection with the Services against unauthorized access, disclosure, alteration, or destruction. Service Provider shall promptly notify Client, and in no event later than forty-eight (48) hours after discovery, of any data breach or security incident involving Client's data. Service Provider shall not transfer personal data outside the jurisdiction in which it was collected without Client's prior written consent and appropriate safeguards in place.

11. GOVERNING LAW AND JURISDICTION

This Agreement shall be governed by and construed in accordance with the laws of the State of Delaware, without regard to its conflict of laws principles. Any dispute arising out of or relating to this Agreement shall be subject to the exclusive jurisdiction of the state and federal courts located in Wilmington, Delaware.

12. DISPUTE RESOLUTION

Any dispute, controversy, or claim arising out of or relating to this Agreement, or the breach, termination, or invalidity thereof, shall first be submitted to mediation in accordance with the Commercial Mediation Procedures of the American Arbitration Association ("AAA"). If the dispute cannot be resolved through mediation within sixty (60) days of the initiation of such proceedings, either party may submit the dispute to binding arbitration administered by the AAA under its Commercial Arbitration Rules. The arbitration shall be conducted by a single arbitrator in Wilmington, Delaware. The arbitrator's decision shall be final and binding and may be entered as a judgment in any court of competent jurisdiction.

IN WITNESS WHEREOF, the parties have executed this Agreement as of the Effective Date.

TECHVENTURES GLOBAL INC.
By: ___________________________
Name: Sarah J. Mitchell
Title: Chief Technology Officer
Date: January 15, 2025

CLOUDNINE SOLUTIONS LTD.
By: ___________________________
Name: David R. Chen
Title: Managing Director
Date: January 15, 2025
"""


def get_demo_document() -> DocumentInfo:
    """
    Returns a DocumentInfo object representing the demo software services contract.
    
    This provides metadata about the demo document for display in the UI
    without requiring an actual file upload.
    """
    return DocumentInfo(
        id="demo-contract-001",
        filename="Software_Services_Agreement_TechVentures_CloudNine_2025.pdf",
        file_type="pdf",
        size_bytes=245_760,
        uploaded_at="2025-01-15T10:30:00Z",
        analyzed=True,
        page_count=12
    )


def get_demo_analysis() -> AnalysisResult:
    """
    Returns a fully populated AnalysisResult with realistic clause analysis
    for a software services contract.
    
    Contains 10 clauses with varied risk levels from LOW to CRITICAL,
    covering different clause categories. Each clause has realistic text,
    confidence scores, risk scores, and detailed risk justifications.
    """
    clauses = [
        Clause(
            id="clause-001",
            text="Service Provider shall indemnify, defend, and hold harmless Client and its officers, directors, employees, agents, successors, and assigns from and against any and all losses, damages, liabilities, deficiencies, claims, actions, judgments, settlements, interest, awards, penalties, fines, costs, or expenses of whatever kind, including reasonable attorneys' fees. Client's total indemnification obligations shall not exceed the aggregate fees paid under this Agreement during the twelve (12) month period immediately preceding the event giving rise to the claim.",
            category=ClauseCategory.INDEMNIFICATION.value,
            confidence=0.95,
            risk_score=7,
            risk_level=RiskLevel.HIGH,
            risk_justification="The indemnification clause imposes broad obligations on the Service Provider with a wide scope covering IP infringement, negligence, and breach of warranty. While the Client's indemnification is capped at 12 months of fees, the Service Provider's obligations are uncapped, creating significant asymmetric risk exposure. The 3-year survival period further extends liability beyond the contract term."
        ),
        Clause(
            id="clause-002",
            text="IN NO EVENT SHALL EITHER PARTY BE LIABLE TO THE OTHER PARTY FOR ANY INCIDENTAL, INDIRECT, SPECIAL, CONSEQUENTIAL, OR PUNITIVE DAMAGES. THE SERVICE PROVIDER'S TOTAL AGGREGATE LIABILITY SHALL NOT EXCEED THE TOTAL FEES ACTUALLY PAID BY CLIENT DURING THE SIX (6) MONTH PERIOD IMMEDIATELY PRECEDING THE EVENT GIVING RISE TO THE CLAIM.",
            category=ClauseCategory.LIABILITY.value,
            confidence=0.97,
            risk_score=8,
            risk_level=RiskLevel.HIGH,
            risk_justification="The liability cap is set at only 6 months of fees, which is below the industry standard of 12 months. This severely limits the Client's ability to recover damages for significant service failures or data breaches. The exclusion of consequential damages could leave the Client without recourse for substantial downstream losses such as lost profits or reputational harm."
        ),
        Clause(
            id="clause-003",
            text="Either party may terminate this Agreement for convenience upon ninety (90) days' prior written notice to the other party. Either party may terminate immediately upon written notice if the other party commits a material breach and fails to cure within thirty (30) days, becomes insolvent, or ceases to conduct business. Upon termination, Service Provider shall deliver all work product completed to date.",
            category=ClauseCategory.TERMINATION.value,
            confidence=0.93,
            risk_score=4,
            risk_level=RiskLevel.MEDIUM,
            risk_justification="The termination clause provides reasonable bilateral termination rights with a standard 90-day notice period for convenience termination. The 30-day cure period for material breach is standard. However, the clause lacks specific provisions for transition assistance or data migration upon termination, which could create operational risks for the Client during transitions."
        ),
        Clause(
            id="clause-004",
            text="All work product, inventions, discoveries, developments, improvements, software code, documentation, and materials created by Service Provider in connection with the Services shall be the sole and exclusive property of Client. Service Provider hereby irrevocably assigns to Client all right, title, and interest in and to the Work Product, including all intellectual property rights therein. Service Provider retains a non-exclusive, royalty-free license to use its pre-existing tools and frameworks.",
            category=ClauseCategory.IP_ASSIGNMENT.value,
            confidence=0.96,
            risk_score=5,
            risk_level=RiskLevel.MEDIUM,
            risk_justification="The IP assignment is comprehensive in favor of the Client, which is standard for work-for-hire arrangements. The Service Provider's retained license for pre-existing tools is reasonable but could create ambiguity about the boundary between new work product and pre-existing IP. The clause should more clearly define what constitutes 'pre-existing tools and frameworks' to avoid future disputes."
        ),
        Clause(
            id="clause-005",
            text="Each party agrees to hold in strict confidence all Confidential Information received from the other party. The Receiving Party shall not use the Confidential Information for any purpose other than performing its obligations under this Agreement and shall restrict disclosure to employees and contractors bound by obligations of confidentiality at least as restrictive as those contained herein. These obligations shall remain in effect for five (5) years from the date of disclosure.",
            category=ClauseCategory.CONFIDENTIALITY.value,
            confidence=0.94,
            risk_score=3,
            risk_level=RiskLevel.LOW,
            risk_justification="The confidentiality clause is well-drafted with mutual obligations, clear definitions, and a reasonable 5-year survival period. The restriction to need-to-know personnel with binding confidentiality obligations provides adequate protection. This is a standard and balanced confidentiality provision that aligns with industry best practices."
        ),
        Clause(
            id="clause-006",
            text="Neither party shall be liable for any failure or delay in performing its obligations to the extent that such failure or delay results from circumstances beyond the reasonable control of that party, including acts of God, natural disasters, epidemics or pandemics, war, terrorism, riots, and failures of telecommunications or information technology infrastructure. The affected party shall promptly notify the other party and use commercially reasonable efforts to mitigate and resume performance.",
            category=ClauseCategory.FORCE_MAJEURE.value,
            confidence=0.91,
            risk_score=4,
            risk_level=RiskLevel.MEDIUM,
            risk_justification="The force majeure clause covers a comprehensive list of events including pandemics and IT infrastructure failures. However, it lacks a maximum suspension period after which the non-affected party can terminate, which could leave a party bound to a non-performing agreement indefinitely. Adding a termination trigger after a specified period of force majeure would strengthen this clause."
        ),
        Clause(
            id="clause-007",
            text="All invoices shall be submitted monthly in arrears and shall be due and payable within thirty (30) days of receipt. Late payments shall accrue interest at the rate of one and one-half percent (1.5%) per month. Service Provider reserves the right to suspend performance if any undisputed invoice remains unpaid for more than forty-five (45) days. All fees are exclusive of applicable taxes.",
            category=ClauseCategory.PAYMENT.value,
            confidence=0.92,
            risk_score=6,
            risk_level=RiskLevel.MEDIUM,
            risk_justification="The late payment interest rate of 1.5% per month (18% annualized) is above typical commercial rates and could compound significantly on large invoices. The Service Provider's unilateral right to suspend services after 45 days of non-payment could disrupt critical business operations. The clause should include dispute resolution mechanisms for contested invoices before suspension rights are exercised."
        ),
        Clause(
            id="clause-008",
            text="Service Provider warrants that the Services will be performed in a professional and workmanlike manner and will materially conform to specifications for ninety (90) days following delivery. THE FOREGOING WARRANTIES ARE EXCLUSIVE AND IN LIEU OF ALL OTHER WARRANTIES, WHETHER EXPRESS, IMPLIED, OR STATUTORY, INCLUDING WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE.",
            category=ClauseCategory.WARRANTY.value,
            confidence=0.94,
            risk_score=7,
            risk_level=RiskLevel.HIGH,
            risk_justification="The 90-day warranty period is relatively short for enterprise software services and may not provide sufficient time to discover latent defects. The broad disclaimer of implied warranties, including merchantability and fitness for a particular purpose, significantly reduces the Client's legal protections. For a project of this scale, a 12-month warranty period would be more appropriate."
        ),
        Clause(
            id="clause-009",
            text="During the term and for twelve (12) months following termination, Service Provider shall not directly or indirectly provide substantially similar services to any direct competitor of Client within the ERP market, or solicit for employment any employee or contractor of Client involved in the Services. Service Provider acknowledges this restriction is reasonable given the sensitive nature of the work.",
            category=ClauseCategory.NON_COMPETE.value,
            confidence=0.90,
            risk_score=9,
            risk_level=RiskLevel.CRITICAL,
            risk_justification="The non-compete clause is overly broad and potentially unenforceable in several jurisdictions. A 12-month post-termination restriction covering the entire ERP market could severely limit the Service Provider's ability to conduct business. Many states, including California, have enacted laws restricting non-compete clauses. This clause poses significant legal risk and could be challenged in court, potentially invalidating the entire restrictive covenant."
        ),
        Clause(
            id="clause-010",
            text="Service Provider shall comply with all applicable data protection and privacy laws including GDPR and CCPA. Service Provider shall implement appropriate technical and organizational security measures and shall notify Client within forty-eight (48) hours of any data breach or security incident. Service Provider shall not transfer personal data outside the jurisdiction without Client's prior written consent.",
            category=ClauseCategory.DATA_PROTECTION.value,
            confidence=0.93,
            risk_score=6,
            risk_level=RiskLevel.MEDIUM,
            risk_justification="The data protection clause provides solid baseline protections with a 48-hour breach notification requirement and cross-border transfer restrictions. However, it lacks specific details on the required technical and organizational measures, audit rights for the Client, sub-processor management requirements, and data processing agreement (DPA) provisions mandated under GDPR Article 28. These gaps could result in non-compliance with regulatory requirements."
        ),
    ]

    overall_risk_score = round(sum(c.risk_score for c in clauses) / len(clauses), 1)

    return AnalysisResult(
        doc_id="demo-contract-001",
        filename="Software_Services_Agreement_TechVentures_CloudNine_2025.pdf",
        total_clauses=len(clauses),
        overall_risk_score=overall_risk_score,
        overall_risk_level=RiskLevel.MEDIUM,
        clauses=clauses,
        analyzed_at="2025-01-15T14:22:33Z",
        summary=(
            "This Software Services Agreement between TechVentures Global Inc. and "
            "CloudNine Solutions Ltd. contains 10 analyzed clauses with an overall "
            "medium risk profile. Key concerns include: (1) a critically broad non-compete "
            "clause that may be unenforceable in several jurisdictions; (2) a high-risk "
            "limitation of liability capped at only 6 months of fees, below the industry "
            "standard of 12 months; (3) a short 90-day warranty period insufficient for "
            "enterprise software; and (4) asymmetric indemnification obligations. "
            "Strengths include well-balanced confidentiality provisions, comprehensive "
            "IP assignment terms, and reasonable termination rights. Recommended actions "
            "include renegotiating the non-compete scope, extending the warranty period, "
            "increasing the liability cap, and adding detailed data processing agreement "
            "provisions to the data protection clause."
        )
    )


def get_demo_qa_responses() -> dict:
    """
    Returns a dictionary mapping common legal questions to pre-built Q&A responses.
    
    Each response includes the answer text, source references with clause IDs
    and page numbers, and a confidence level. This enables the demo mode to
    provide realistic RAG-style responses without an LLM backend.
    
    Returns:
        dict: Mapping of question keywords/patterns to response dictionaries.
    """
    return {
        "risk": {
            "answer": (
                "The contract has an overall **medium risk** profile with an average risk score "
                "of 5.9 out of 10. The highest risk area is the **Non-Compete clause** (risk score: 9/10, "
                "CRITICAL), which is overly broad and potentially unenforceable in several jurisdictions, "
                "particularly California. The **Limitation of Liability** clause (risk score: 8/10, HIGH) "
                "is also concerning as the liability cap is set at only 6 months of fees, which is below "
                "the industry standard of 12 months. The **Warranty** clause (risk score: 7/10, HIGH) "
                "provides only a 90-day warranty period, which is short for enterprise software services. "
                "On the positive side, the **Confidentiality** clause (risk score: 3/10, LOW) is well-drafted "
                "and follows industry best practices."
            ),
            "sources": [
                {"clause_id": "clause-009", "category": "Non-Compete", "page": 8, "relevance": 0.95},
                {"clause_id": "clause-002", "category": "Limitation of Liability", "page": 3, "relevance": 0.92},
                {"clause_id": "clause-008", "category": "Warranty", "page": 7, "relevance": 0.88},
            ],
            "confidence": "high"
        },
        "termination": {
            "answer": (
                "The agreement provides **bilateral termination rights** with the following provisions:\n\n"
                "1. **Termination for Convenience**: Either party may terminate with 90 days' prior written notice.\n"
                "2. **Termination for Cause**: Either party may terminate immediately if the other party:\n"
                "   - Commits a material breach and fails to cure within 30 days of written notice\n"
                "   - Becomes insolvent or files for bankruptcy\n"
                "   - Ceases to conduct business in the normal course\n\n"
                "Upon termination, the Service Provider must deliver all completed work product, and the Client "
                "must pay for services rendered through the termination date. Key survival provisions include "
                "indemnification (3 years), confidentiality (5 years), and IP assignment terms.\n\n"
                "**Risk Assessment**: The termination clause is rated MEDIUM risk (4/10). While the terms are "
                "generally balanced, the clause lacks specific provisions for transition assistance and data migration."
            ),
            "sources": [
                {"clause_id": "clause-003", "category": "Termination", "page": 4, "relevance": 0.97},
                {"clause_id": "clause-001", "category": "Indemnification", "page": 2, "relevance": 0.72},
                {"clause_id": "clause-005", "category": "Confidentiality", "page": 5, "relevance": 0.68},
            ],
            "confidence": "high"
        },
        "liability": {
            "answer": (
                "The contract contains a **Limitation of Liability** clause with the following key terms:\n\n"
                "- **Consequential Damages**: Both parties exclude liability for incidental, indirect, special, "
                "consequential, and punitive damages regardless of the nature of the claim.\n"
                "- **Aggregate Liability Cap**: The Service Provider's total aggregate liability is capped at "
                "the fees paid during the **6-month period** preceding the event giving rise to the claim.\n"
                "- **Indemnification**: The Client's indemnification obligations are separately capped at "
                "12 months of aggregate fees.\n\n"
                "**Risk Assessment**: This clause is rated HIGH risk (8/10). The 6-month liability cap is "
                "significantly below the industry standard of 12 months and could leave the Client with "
                "insufficient recourse in case of major service failures or data breaches. We recommend "
                "negotiating the cap to at least 12 months of fees and considering carve-outs for data "
                "breaches, IP infringement, and confidentiality violations."
            ),
            "sources": [
                {"clause_id": "clause-002", "category": "Limitation of Liability", "page": 3, "relevance": 0.98},
                {"clause_id": "clause-001", "category": "Indemnification", "page": 2, "relevance": 0.85},
            ],
            "confidence": "high"
        },
        "intellectual property": {
            "answer": (
                "The **Intellectual Property Assignment** clause establishes comprehensive IP ownership terms:\n\n"
                "- **Work Product Ownership**: All work product, inventions, software code, documentation, "
                "and materials created by the Service Provider are assigned to the Client as sole and exclusive property.\n"
                "- **Assignment Scope**: The Service Provider irrevocably assigns all right, title, and interest, "
                "including all IP rights (copyrights, patents, trade secrets).\n"
                "- **Pre-existing IP**: The Service Provider retains a non-exclusive, royalty-free license "
                "to use its pre-existing tools, frameworks, and methodologies incorporated into the Work Product.\n"
                "- **Cooperation**: The Service Provider must execute any documents and take actions reasonably "
                "requested to perfect, protect, or enforce the Client's IP rights.\n\n"
                "**Risk Assessment**: Rated MEDIUM risk (5/10). The assignment is standard for work-for-hire "
                "arrangements, but the boundary between new work product and pre-existing IP could be clearer. "
                "We recommend adding a schedule listing all pre-existing IP to be incorporated."
            ),
            "sources": [
                {"clause_id": "clause-004", "category": "IP Assignment", "page": 5, "relevance": 0.96},
                {"clause_id": "clause-005", "category": "Confidentiality", "page": 6, "relevance": 0.65},
            ],
            "confidence": "high"
        },
        "data protection": {
            "answer": (
                "The contract addresses **Data Protection and Privacy** with the following provisions:\n\n"
                "- **Regulatory Compliance**: The Service Provider must comply with GDPR, CCPA, and all other "
                "applicable data protection laws.\n"
                "- **Security Measures**: Implementation of appropriate technical and organizational security "
                "measures to protect personal data.\n"
                "- **Breach Notification**: The Service Provider must notify the Client within **48 hours** "
                "of discovering any data breach or security incident.\n"
                "- **Data Transfers**: Cross-border data transfers require prior written consent and appropriate safeguards.\n\n"
                "**Risk Assessment**: Rated MEDIUM risk (6/10). While the clause provides solid baseline "
                "protections, several gaps exist:\n"
                "1. No specific technical measures are defined\n"
                "2. No audit rights for the Client\n"
                "3. No sub-processor management requirements\n"
                "4. Missing GDPR Article 28 Data Processing Agreement (DPA) provisions\n\n"
                "We recommend incorporating a full DPA as an exhibit to the agreement."
            ),
            "sources": [
                {"clause_id": "clause-010", "category": "Data Protection", "page": 10, "relevance": 0.97},
                {"clause_id": "clause-005", "category": "Confidentiality", "page": 6, "relevance": 0.73},
            ],
            "confidence": "high"
        },
        "payment": {
            "answer": (
                "The **Payment Terms** in the contract specify the following:\n\n"
                "- **Invoicing**: Monthly invoices submitted in arrears\n"
                "- **Payment Period**: 30 days from receipt of invoice\n"
                "- **Late Payment Interest**: 1.5% per month (18% annualized)\n"
                "- **Service Suspension**: Service Provider may suspend services if an undisputed invoice "
                "remains unpaid for more than 45 days\n"
                "- **Taxes**: All fees are exclusive of applicable taxes, which are the Client's responsibility\n\n"
                "**Risk Assessment**: Rated MEDIUM risk (6/10). The late payment interest rate of 18% "
                "annualized is above typical commercial rates. The unilateral service suspension right "
                "could disrupt critical operations. We recommend adding a dispute resolution process "
                "for contested invoices before suspension rights can be exercised."
            ),
            "sources": [
                {"clause_id": "clause-007", "category": "Payment Terms", "page": 7, "relevance": 0.96},
            ],
            "confidence": "high"
        },
        "non-compete": {
            "answer": (
                "The **Non-Compete and Non-Solicitation** clause contains the following restrictions:\n\n"
                "- **Non-Compete Duration**: During the contract term plus 12 months post-termination\n"
                "- **Non-Compete Scope**: Prohibits providing substantially similar services to any direct "
                "competitor in the entire ERP market\n"
                "- **Non-Solicitation**: Prohibits soliciting or hiring Client employees involved in the Services\n\n"
                "**Risk Assessment**: Rated CRITICAL risk (9/10). This is the **highest-risk clause** in "
                "the agreement for several reasons:\n"
                "1. The scope covering the entire ERP market is overly broad\n"
                "2. California law (Business & Professions Code §16600) generally prohibits non-compete agreements\n"
                "3. Many other states have enacted similar restrictions (e.g., Colorado, Illinois, Washington)\n"
                "4. An overbroad non-compete could be struck down entirely rather than reformed\n\n"
                "We strongly recommend narrowing the scope to specific competing products or clients, "
                "reducing the post-termination period, and adding geographic limitations."
            ),
            "sources": [
                {"clause_id": "clause-009", "category": "Non-Compete", "page": 8, "relevance": 0.99},
            ],
            "confidence": "high"
        }
    }


def find_best_demo_response(question: str) -> dict:
    """
    Finds the best matching demo Q&A response for a given question.
    
    Uses simple keyword matching to find the most relevant pre-built
    response from the demo Q&A dataset.
    
    Args:
        question: The user's natural language question.
        
    Returns:
        dict: The best matching Q&A response with answer, sources, and confidence.
    """
    qa_responses = get_demo_qa_responses()
    question_lower = question.lower()
    
    # Score each response based on keyword matches
    best_key = None
    best_score = 0
    
    for key in qa_responses:
        key_words = key.lower().split()
        score = sum(1 for word in key_words if word in question_lower)
        if score > best_score:
            best_score = score
            best_key = key
    
    if best_key and best_score > 0:
        return qa_responses[best_key]
    
    # Default response if no match found
    return {
        "answer": (
            "Based on the analysis of the Software Services Agreement between TechVentures "
            "Global Inc. and CloudNine Solutions Ltd., the contract contains 10 key clauses "
            "with an overall medium risk profile (average score: 5.9/10). The most significant "
            "risk areas are the Non-Compete clause (CRITICAL), Limitation of Liability (HIGH), "
            "and Warranty provisions (HIGH). For detailed analysis of specific clauses, try asking "
            "about termination, liability, intellectual property, data protection, payment terms, "
            "or the non-compete clause."
        ),
        "sources": [
            {"clause_id": "clause-009", "category": "Non-Compete", "page": 8, "relevance": 0.70},
            {"clause_id": "clause-002", "category": "Limitation of Liability", "page": 3, "relevance": 0.65},
            {"clause_id": "clause-008", "category": "Warranty", "page": 7, "relevance": 0.60},
        ],
        "confidence": "medium"
    }
