# Q2. Route the inbox

## 1. Code

See `q2_route.py` (standard library only: `csv`, `io`). `route(rows, threshold)` returns:

```
{"auto_routed": int, "wrong_team": int, "manual_queue": int,
 "by_predicted": {CATEGORY: {"auto_routed": int, "correct": int}}}
```

Assumptions: "at or above" means `confidence >= threshold`. A blank, non-numeric or out-of-range confidence (E23) goes to the manual queue. "Wrong team" counts only auto-routed emails whose predicted category differs from the true one.

## 2. Output

```
threshold 0.6: auto_routed=21 wrong_team=6 manual_queue=3
    CLAIM         auto_routed= 8  correct= 7
    REFUND        auto_routed= 7  correct= 4
    POLICY_CHANGE auto_routed= 6  correct= 4
threshold 0.7: auto_routed=18 wrong_team=4 manual_queue=6
    CLAIM         auto_routed= 7  correct= 6
    REFUND        auto_routed= 7  correct= 4
    POLICY_CHANGE auto_routed= 4  correct= 4
threshold 0.8: auto_routed=14 wrong_team=2 manual_queue=10
    CLAIM         auto_routed= 5  correct= 5
    REFUND        auto_routed= 6  correct= 4
    POLICY_CHANGE auto_routed= 3  correct= 3
threshold 0.9: auto_routed=7 wrong_team=1 manual_queue=17
    CLAIM         auto_routed= 3  correct= 3
    REFUND        auto_routed= 2  correct= 1
    POLICY_CHANGE auto_routed= 2  correct= 2
launch policy (CLAIM 0.75, POLICY_CHANGE 0.70, REFUND manual): auto_routed=10 wrong_team=0 manual_queue=14
    CLAIM         auto_routed= 6  correct= 6
    REFUND        auto_routed= 0  correct= 0
    POLICY_CHANGE auto_routed= 4  correct= 4
```

## 3. Launch policy

<!-- policy:start -->
Launch with per-category thresholds: CLAIM 0.75, POLICY_CHANGE 0.70, REFUND always manual; blank confidence manual. On the sample this auto-routes 10 of 24 with no misroutes, versus 14 with two misroutes at 0.8. At 4,000 emails daily, that costs about 33 extra agent-hours to avoid about 333 two-day delays: six agent-minutes per delay. REFUND predictions are wrong even at 0.92, so no threshold makes them safe yet. Caveat: thresholds are fitted to 24 emails; zero errors in ten still allows roughly 26% true error. Run in shadow mode first, audit a daily sample, and retune after a few hundred labels.
<!-- policy:end -->

## 4. Two tests a careless `route` fails

1. `route([{..., "confidence": "0.80"}], 0.8)` must auto-route 1 email: an implementation using `>` instead of `>=` sends it to manual (E14 in the sample).
2. `route([{..., "confidence": ""}], 0.0)` must send 1 email to manual: a plain `float("")` crashes on E23, and `float(c or 0)` treats blank as 0 and auto-routes it.
