# Zephyrine Labs: Customer Onboarding and Support Playbook

Owner: Customer Division, led by Catarina Mendonça. This playbook is used by the onboarding, support and customer success teams in Lisbon, Tallinn and Pune.

## The customer journey

Every customer follows the same five-stage journey, which we call the "Five Bells" because a bell is rung at the end of the third stage and again at the fifth.

1. **Discovery.** A sales engineer visits or video-calls the customer to understand the site: its area, crops or stored goods, existing equipment and the problems they want to solve.
2. **Site plan.** We produce a sensor placement plan. As a rule of thumb, a greenhouse needs one Aurora-7 for every 500 square metres, a vineyard needs one per 2 hectares on flat land and one per hectare on slopes, and a cold-storage room needs one per 150 square metres of floor area plus one near each door.
3. **Installation.** Customers install the sensors themselves using the Meridian mobile app, or book a Zephyrine technician. The first sensor to go live triggers the Kettle Bell ritual.
4. **Calibration week.** During the first 7 days the customer success manager reviews data quality daily, tunes alert thresholds and removes false alarms.
5. **Handover.** After 30 days, a handover call reviews the dashboard, agrees the alert rules and introduces the support team. The second bell is rung.

## Onboarding targets

- A customer with fewer than 100 sensors should be live within **10 working days** of signing the contract.
- A customer with 100 to 1,000 sensors should be live within **25 working days**.
- Customers above 1,000 sensors receive a bespoke plan with a named project manager.
- The target for "time to first reading", the time between the customer opening the box and seeing a reading on the dashboard, is **under 20 minutes**.

## Technician visits

Zephyrine technicians charge 95 euros per hour in the EU and 3,200 rupees per hour in India, with a minimum visit of 3 hours. Visits requiring travel of more than 150 kilometres are billed at 0.55 euros per kilometre. Technicians follow the "Field" value: they leave the site tidier than they found it and write a short site note in the customer record describing sensor positions with photographs. A technician always carries a spare set of batteries, a spare Aurora-7 and the AZ-RS-07 radiation shield.

## Support tiers

Support is organised into three tiers:

- **Tier 1:** First-line support handles setup questions, login problems and basic troubleshooting. Tier 1 agents may issue goodwill credits of up to **50 euros** without approval.
- **Tier 2:** Support engineers investigate data anomalies, gateway connectivity and API issues. Tier 2 may issue credits of up to **250 euros**.
- **Tier 3:** Platform and hardware engineers, reached by escalation only. Credits above 250 euros need approval from the Customer Division Lead.

### Response targets

| Plan | First response | Resolution target for normal issues |
|---|---|---|
| Standard | 1 working day | 5 working days |
| Pro | 4 hours (working hours) | 2 working days |
| Enterprise | 1 hour, 24/7 for severity-1 | 1 working day |

Support hours are 08:00 to 18:00 Tallinn time, Monday to Friday. Outside these hours the Pune team provides coverage until 22:00 Tallinn time, and Enterprise customers are covered by an on-call engineer around the clock.

## The "Three Touch" rule

Support agents try to resolve a customer's problem within three touches, meaning three messages from the agent. If the issue is not solved by the third touch, it must be escalated or a call must be offered. The Three Touch rule exists because long email threads frustrate customers and hide the underlying problem. Agents record the touch count in the ticket and Catarina's team reviews tickets that exceed it every Monday.

## Common support scenarios

### Sensor offline

Check the status light first. A fast amber blink means the sensor cannot reach a gateway. Ask whether the gateway has power and an internet connection, and whether anything has recently been installed between the sensor and the gateway, such as a new metal shelf. If the gateway is fine, ask the customer to hold the button for 8 seconds to restart the sensor. If the sensor still does not reconnect after two restarts, arrange a replacement under warranty.

### Strange temperature readings

Readings that jump by more than 5 degrees Celsius in 10 minutes usually mean direct sunlight on the housing or a nearby heat source. Recommend moving the sensor or fitting the radiation shield. Readings that are consistently 1 to 2 degrees higher than a reference thermometer are normal within the stated accuracy tolerance of plus or minus 0.2 degrees only after warm-up; ask the customer to wait 30 minutes after installation before comparing.

### Battery drains quickly

The most common cause is a short reporting interval. A 1-minute interval gives roughly 70 days of life instead of the 412-day rating. The second most common cause is poor radio coverage, which makes the sensor retry transmissions. Cold storage rooms below -20 degrees Celsius also shorten battery life, and we advise customers to use fresh lithium AA cells from a reputable brand.

### Customer asks for a refund

Refunds within **30 days** of delivery are granted for unused hardware in its original packaging. After 30 days, hardware is covered by the 3-year warranty but is not refunded. Subscriptions can be cancelled at any time and are charged until the end of the month in progress. Annual contracts are refunded pro rata only in the case of a prolonged Zephyrine outage as defined in the contract.

## Customer health score

The customer success team calculates a health score between 0 and 100 for every customer each week. The score is composed of four parts: product usage (40 points), data quality (25 points), support sentiment (20 points) and payment history (15 points). A score below **60** marks the customer as at risk and triggers a call within 5 working days; a score above 85 marks the customer as a candidate for a reference or case study.

## Renewals

Annual contracts renew automatically unless cancelled in writing at least **60 days** before the renewal date. The customer success manager starts the renewal conversation **120 days** before the renewal date. Price increases are capped at 6 percent per year for existing customers, a rule the company calls the "Fair Ceiling."

## Customer feedback

Every quarter, the company runs a customer survey based on a single question: "How disappointed would you be if Zephyrine Labs disappeared?" The goal is to keep the proportion of customers answering "very disappointed" above 45 percent. In the third quarter of 2026 this figure was 51 percent.

## Voice and tone

Support communication follows the "Kind and direct" value. Messages should be clear and warm, avoid jargon, and always include a next step. Agents never blame the customer, never use the phrase "as I already mentioned," and always sign with their first name. Template replies are allowed, but an agent must personalise at least the first and last lines.
