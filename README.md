# Train a drone to pass five gates

A simulated drone moves forward one column per tick. It can accelerate up, coast or accelerate down. Can it clear all five gates from five different starting heights? This is a discrete side-view simulator with no hardware interface.

## Run locally

Use Python 3.10+ and the standard library.

```sh
git clone https://github.com/musaceylan/drone-racing.git
cd drone-racing
python3 main.py
python3 test_main.py
```

Each line lists the altitude at every tick. The default seed finishes **5/5** on the training course. Look at positions 4, 8, 12, 16 and 20, counting the start as position 0. Each must be within one cell of the corresponding gate center.

## How learning works

The Q-table maps a position, altitude, vertical speed and action to an expected discounted return. Each update moves the selected entry a quarter of the way toward the immediate reward plus 0.95 times the best next value. A crash ends the episode with −10. Clearing an intermediate gate gives +5 and finishing gives +20.

## Experiment

Run `python3 main.py --episodes 50`. With seed 42 the greedy policy now finishes **0/5**. Increase the episode count in stages and inspect the first missed gate. The evaluation freezes the table and switches off exploration.

**Interview prompt** · Would this policy pass an unseen track? The state includes the column but no gate geometry. A good score on this fixed track only measures how well the policy learned this layout. Try encoding distance and altitude relative to the next gate.

---

Part of the [Zero-to-Agent ML projects](https://github.com/musaceylan/zero-to-agent/tree/main/ml-projects). Project idea inspired by [Dylan Tombs](https://www.instagram.com/reel/DhnMk9ah_2R/).
