# Black-box Testing Methods — Detailed Methodology

This reference provides detailed methodology and examples for each black-box testing method. Apply these methods when analyzing requirements in Scenario A or when deriving tests from code in Scenario B.

---

## 1. 等价类划分 (Equivalence Partitioning)

**Core idea**: Inputs that behave similarly can be grouped into "equivalence classes." Test one representative from each class — if one works, all others in the same class should work.

**Procedure**:
1. Identify all input fields and their valid/invalid ranges
2. Partition valid inputs into equivalence classes (e.g., positive numbers, negative numbers)
3. Partition invalid inputs into equivalence classes (e.g., non-numeric, empty, too large)
4. Select one representative value from each class
5. Design one test case per class (one valid class at a time for positive tests; one invalid class at a time for negative tests)

**Example — Password field (6-20 chars)**:
- Valid class 1: 6 chars → `"123456"`
- Valid class 2: 7-19 chars → `"1234567890"`
- Valid class 3: 20 chars → `"12345678901234567890"`
- Invalid class 1: <6 chars → `"12345"`
- Invalid class 2: >20 chars → `"123456789012345678901"`
- Invalid class 3: empty → `""`
- Invalid class 4: only spaces → `"      "`
- Invalid class 5: special characters → `"<script>alert(1)</script>"`

**Important**: For negative tests, only one invalid value at a time; other fields must be valid. This isolates the defect.

---

## 2. 边界值分析 (Boundary Value Analysis)

**Core idea**: Defects cluster at boundaries. Test the boundary value itself, just inside, and just outside.

**Procedure**:
1. Identify all boundaries (min, max, thresholds, breakpoints)
2. For each boundary, test: `boundary - 1`, `boundary`, `boundary + 1`
3. Also test extreme values: `0`, `-1`, very large numbers, empty, null

**Example — Age field (0-150, integer)**:
- `boundary - 1`: `-1` (invalid)
- `boundary`: `0` (valid, minimum)
- `boundary + 1`: `1` (valid)
- `boundary - 1`: `149` (valid)
- `boundary`: `150` (valid, maximum)
- `boundary + 1`: `151` (invalid)
- Plus: non-integer `1.5`, non-numeric `"abc"`, empty

**Example — Quantity in cart (1-99)**:
- `boundary - 1`: `0` (invalid — should trigger "minimum 1")
- `boundary`: `1` (valid)
- `boundary + 1`: `2` (valid)
- `boundary - 1`: `98` (valid)
- `boundary`: `99` (valid)
- `boundary + 1`: `100` (invalid — should trigger "maximum 99")

---

## 3. 决策表 (Decision Table)

**Core idea**: When multiple conditions interact to determine outcomes, enumerate all condition combinations.

**Procedure**:
1. Identify all conditions (inputs, states, flags)
2. Identify all actions (outputs, behaviors, state changes)
3. Build a truth table with all combinations
4. Simplify by merging equivalent outcomes
5. Each row → one test case

**Example — Discount calculation**:

| Conditions | R1 | R2 | R3 | R4 | R5 | R6 |
|------------|----|----|----|----|----|----|
| VIP member? | Y | Y | Y | N | N | N |
| Order > ¥200? | Y | Y | N | Y | Y | N |
| Use coupon? | Y | N | — | Y | N | — |
| **Actions** | | | | | | |
| Discount | 20% | 15% | 10% | 15% | 10% | 0% |
| Free shipping | Y | Y | N | Y | N | N |

From this table, 6 test cases are generated. Note: "—" means the condition doesn't matter (don't care), reducing the total rows.

**Test cases derived**:
- TC-DISC-001: VIP + ¥250 + coupon → 20% off + free shipping
- TC-DISC-002: VIP + ¥250 + no coupon → 15% off + free shipping
- TC-DISC-003: VIP + ¥100 (any coupon) → 10% off, no free shipping
- etc.

---

## 4. 状态迁移 (State Transition)

**Core idea**: Systems with distinct states need testing of all valid and invalid transitions between states.

**Procedure**:
1. Identify all possible states
2. Identify all events/actions that cause transitions
3. Draw or enumerate the state diagram
4. Test every valid transition
5. Test invalid transitions (events that should be blocked in certain states)

**Example — Order lifecycle**:

States: 待支付 → 已支付 → 已发货 → 已签收 → 已完成 (and 已取消)

| Current State | Event | Expected New State | Valid? |
|---------------|-------|--------------------|--------|
| 待支付 | 用户支付 | 已支付 | Yes |
| 待支付 | 取消订单 | 已取消 | Yes |
| 待支付 | 确认收货 | — (blocked) | No |
| 已支付 | 申请退款 | 退款中 | Yes |
| 已支付 | 取消订单 | — (blocked) | No |
| 已支付 | 商家发货 | 已发货 | Yes |
| 已发货 | 确认收货 | 已签收 | Yes |
| 已发货 | 取消订单 | — (blocked) | No |
| 已签收 | 超时自动确认 | 已完成 | Yes |

Each row = one test case. Invalid transitions are just as important as valid ones — they verify the system correctly blocks illegal operations.

---

## 5. 场景法 (Scenario-based / Use Case)

**Core idea**: Follow complete user journeys from start to finish. Base path + alternative paths.

**Procedure**:
1. Identify the main success scenario (happy path)
2. Identify alternative paths (different valid ways to achieve the goal)
3. Identify failure paths (what happens when things go wrong at each step)
4. Create at least one test case per path

**Example — User registration**:
- **Happy path**: Open register page → fill all valid fields → submit → receive verification email → click link → account activated
- **Alternative 1**: Register via third-party OAuth (Google, WeChat)
- **Alternative 2**: Fill form, close browser before submitting → reopen → form is empty (or auto-saved?)
- **Failure 1**: Submit with existing email → error "该邮箱已注册"
- **Failure 2**: Submit → email never arrives → click "重新发送" → succeeds on 2nd attempt
- **Failure 3**: Fill form → network disconnects → submit → error "网络连接失败，请检查网络"
- **Failure 4**: Verification link expired → click link → "链接已过期，请重新注册"

---

## 6. 正交实验法 (Orthogonal Experimental Design)

**Core idea**: When many independent parameters combine, testing all combinations explodes combinatorially. Orthogonal arrays select a small subset that still covers all pairwise interactions.

**Procedure**:
1. Identify independent parameters and their possible values
2. Build a parameter-value table
3. Use an orthogonal array to select test combinations
4. The key property: every pair of parameter values appears at least once

**Example — Search filter form**:

| Parameter | Values |
|-----------|--------|
| Status (A) | 全部, 进行中, 已完成 |
| Priority (B) | 全部, 高, 中, 低 |
| Date range (C) | 今天, 本周, 本月, 自定义 |

Full combination: 3 × 4 × 4 = 48 cases (too many)
Orthogonal: ~12 cases (covers all pairwise combinations)

Simpler example — 3 binary parameters:

| Case | Param1 | Param2 | Param3 |
|------|--------|--------|--------|
| 1 | A1 | B1 | C1 |
| 2 | A1 | B2 | C2 |
| 3 | A2 | B1 | C2 |
| 4 | A2 | B2 | C1 |

4 cases instead of 8, but every pair of values appears together.

**When to use**: Filters, configuration forms, multi-parameter APIs, settings pages. Anywhere 3+ independent parameters interact.

**When NOT to use**: Parameters are not independent, or there are fewer than 3 parameters, or the combinations are constrained by business rules (use decision table instead).

---

## 7. 错误推测法 (Error Guessing)

**Core idea**: Use testing experience and domain knowledge to guess where defects are likely to hide. Not a formal method — more of a "always-on" mindset applied during and after other methods.

**Common failure patterns to always check**:

- **Empty / null inputs**: Every input field, every API parameter
- **Special characters**: `< > & " ' \ / |` in text fields (SQL injection, XSS, path traversal)
- **Very long strings**: 1000+ characters in a name field, 10MB text in a textarea
- **Unicode / emoji**: 🚀💩中文한국어 in name fields, file names
- **Concurrent operations**: Two users editing the same record, double-clicking submit, rapid add-to-cart
- **Time zone / date issues**: Leap year (Feb 29), daylight saving transitions, year 2038, year 9999
- **Network conditions**: Slow 3G, intermittent connectivity, request timeout, server 500
- **Resource limits**: Upload file at max size, create 10000 records, session timeout while filling form
- **Copy-paste**: User pastes formatted text, HTML, or very long content into a short field
- **Browser back/forward**: After submitting a form, press back, modify, resubmit
- **Tab/refresh behavior**: Open in multiple tabs, refresh during a long operation
- **SQL/NoSQL injection**: `'; DROP TABLE users; --` in any text field
- **Race conditions**: Payment processed twice because user clicked twice before response

When error guessing, think like a malicious user AND a confused user AND a user in a hurry.
