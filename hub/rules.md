# NORMAL: locked rules for every visual

These rules exist so that shots made by three people with three different AIs look like one film.
Sources of equal standing: April's "Full Detailed Storyline (Revised v4)" and Young's
"Visual Direction v4". If the two disagree about a shot, do not choose. Send feedback to `all`.

## Palette

| Name | Hex | Use |
|---|---|---|
| Ink | `#101310` | Darkest tone, text on light |
| Mat | `#193F34` | The green cutting mat of the lab |
| Paper | `#EDE5D5` | Light backgrounds, paper props |
| Signal | `#E73920` | Vermilion. **Only for the setting that is moving.** Nothing else is ever vermilion |
| Tea | `#BD956B` | Tea, warm accents |
| Night | `#102334` | Dark scenes, night |

## The three production methods

- **Interaction & Motion / 交互与程序动画** (vusal): live web app, real-time data, coded 2D motion, charts and titles.
- **Lab / 实验室** (april): black table, green cutting mat, physical props, continuous overhead action.
- **Animation & Live Action / 动画与实拍** (young): AI and filmed footage, re-enactments, compositing.
- Part 2 uses real menu captures throughout; the green mat does not appear until the return to the lab in shot 2.7.
- The final edit is decided by all three together.

## Handoffs

Each shot's note says who delivers what to whom, in the form "A delivers X to B". Run
`python3 scripts/hub.py brief <member> --full` to see the notes for your shots. A delivery your
member owes is part of the shot.

## Evidence

- Live data shots show the real numbers, even when the difference is small.
- Fictional or re-enacted images are never presented as research evidence.
- Real menus and sources are credited. No invented item counts or generated menu text.
