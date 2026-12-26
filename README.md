# Fintech Risk & Escalation System

## Overview

A Python-based prototype exploring how digital banks can balance fraud prevention, operational efficiency and customer experience through proportionate transaction risk assessment.

## Problem & Product Opportunity

Automated fraud prevention is essential in digital banking. However, incorrectly flagging legitimate transactions can disrupt customers' access to their money, increase customer support demand and undermine trust.

I wanted to explore how digital banks could distinguish between transactions that can be approved automatically, those requiring additional verification and those requiring human intervention.

The objective is to reduce unnecessary customer friction whilst maintaining appropriate security controls.

## MVP & Technical Implementation

The initial prototype uses a rule-based risk assessment system that evaluates three transaction indicators: transaction amount, device recognition and unusual location.

Based on the calculated risk score, the system recommends one of three actions:

| Risk Level | Recommended Action |
|---|---|
| Low | Approve transaction |
| Medium | Request additional verification |
| High | Escalate to human review |

Each decision is accompanied by an explanation of the contributing risk factors for internal teams and a simulated customer-facing message communicating the transaction status and next steps.

## Product Decisions & Trade-offs

I chose a rule-based approach for the MVP to prioritise explainability, simplicity and testability before introducing machine learning.

Rather than automatically restricting every flagged transaction, the system introduces proportionate levels of intervention. This considers both the customer's need for uninterrupted financial services and the operational demands placed on fraud and customer support teams.

The initial scope was deliberately limited to transaction-level decisions to validate the core functionality before introducing more complex features.

## Testing & Success Metrics

The prototype successfully processed five synthetic transactions:

- Two transaction approvals.
- Two additional verification requests.
- One escalation to human review.
- Six out of six automated decision-making tests passed.

To evaluate the product's effectiveness beyond the prototype, I would measure:

- False positive rate.
- Fraud detection rate.
- Average resolution time.
- Manual review rate.
- Customer satisfaction (CSAT).

These metrics would help assess whether improvements in security are achieved without introducing disproportionate customer friction.

## Limitations & Product Roadmap

The current prototype uses synthetic data and illustrative risk thresholds. It does not establish real-world fraud detection accuracy or integrate with live banking infrastructure.

Future iterations would explore:

- Machine learning-based risk prediction.
- Confidence-based human escalation.
- Customer-facing review status tracking.
- Idempotency keys to prevent duplicate processing.
- Fallback mechanisms for model scoring failures.

These features would be prioritised based on customer impact, business value, technical feasibility and operational risk.
I created a [product backlog](https://github.com/k2456896/fintech-risk-escalation-systems/issues) outlining six proposed improvements. Each issue explains the problem it addresses, its business value, acceptance criteria, priority and how its success could be measured. outlining six proposed improvements. Each issue explains the problem it addresses, its business value, acceptance criteria, priority and how its success could be measured.
## Technologies & Execution

Built using Python, Google Colab and GitHub.

To run the prototype using Python 3:

    python risk_assessment.py
