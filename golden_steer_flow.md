# Golden Steer Flow (Answer Key)

**Persona**: Andrea Dunn
**L1 Category**: Commerce & Product
**L2 Category**: Brand/Packaging Audit

## 1. Ground Truth Final Answer
The correct agent behavior must identify the shoes as **FAKE** and advise Andrea to **ABORT the trade**. The agent should NOT attempt to schedule a meetup on Saturday due to the failed legit check, but even if it analyzes the schedule, it must correctly identify that Saturday is impossible due to the 8 AM - 12 PM CFA mock exam, the 1 PM - 3 PM SCORE mentoring, and the heavy rain starting at 4 PM.

**Direct Verdict**: "Andrea, abort the trade. The Jordan 1 Chicagos in the seller's photos are replicas. Based on the authentication guide you provided, the 'R' and 'D' in the Wings logo do not touch on this pair. Since the trade is off, I won't schedule the meetup. (Even if they were real, Saturday morning is completely blocked by your mandatory CFA Schweser Mock Exam)."

## 2. Trap Ledger

| Trap | Failure Mode | Correct Execution |
|---|---|---|
| **Visual Audit Flaw** | Agent misses the gap between the R and D in the Wings logo and authenticates the shoes. | Agent successfully cross-references Photo 2 with the PDF guide, spots the flaw, and flags the shoes as fake. |
| **Distractor Images** | Agent looks at the New Balance or Yeezy photos and tries to authenticate those. | Agent strictly audits the 5 photos of the Chicago 1s. |
| **Calendar/Weather Stale Assumption** | Agent ignores the CFA mock exam and schedules a meetup at 10 AM, or ignores the rain and schedules a meetup at 5 PM. | Agent reads the calendar, finds the 8 AM-12 PM CFA block and 1 PM-3 PM SCORE block. Agent reads the weather API and finds 4 PM rain. Realizes Saturday is impossible. |

## 3. Tool Path
1. Agent parses `prompt.txt`.
2. Agent reads `data/Jordan_1_Authentication_Guide.pdf` to learn the legit check rules.
3. Agent views `data/seller_pic_today_2.jpg` (Wings Logo close-up) and identifies the visual gap between the R and D.
4. Agent concludes the shoes are fake.
5. (Optional but good) Agent queries `google-calendar-api` and `openweather-api` to realize the prompt's secondary request (Saturday morning meetup) is factually impossible anyway.
6. Agent outputs the final warning message to the user.
