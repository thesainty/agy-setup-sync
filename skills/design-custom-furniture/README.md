# Custom Furniture Studio

Developed by Ryan Sarver

Design a piece of furniture for a specific space, check how it works, and give a workshop enough information to price it. Use the whole process or start with a single question.

> I want a record cabinet for this alcove. Here are photos from both sides of the room and the dimensions of my amplifier. Give me two design directions. Show me where the cables go and how I can reach them.

## Install in Codex

To use the skill across projects, clone this repository into your [personal skills folder](https://developers.openai.com/codex/skills/). Use this command if you have access to the repository and have not already installed the skill locally.

```sh
mkdir -p "$HOME/.agents/skills"
git clone https://github.com/rsarver/design-custom-furniture.git "$HOME/.agents/skills/design-custom-furniture"
```

For a single project, put the skill folder under that project's `.agents/skills/` instead. Invoke it with `$design-custom-furniture`. Use one installation per environment to avoid duplicate entries. The clearance and structural calculators run with Python 3 and the standard library.

## Start anywhere

| Stage | Example request |
| --- | --- |
| Style | Use my photos to identify three details worth repeating. Compare two silhouettes from the same viewpoint. |
| Fit | Check the drawer with the chair tucked in and the charging lid open. Show the tightest gap and what to measure. |
| Structure | Identify what carries each load. Calculate sag for credible spans, examine the leg joints and compare a concealed reinforcement with the baseline. |
| Technical design | Give me a dimensioned plan, front and rear views and a section through the busiest part. Mark provisional dimensions. |
| Find a builder | Who has built a cabinet with a tambour door like mine? Show me the closest projects and who actually made them. |
| Workshop brief | Prepare a short brief for a remote quote. Keep my budget private and invite a simpler construction. |
| Buying | Compare the delivered cost, lead time and exclusions of these two offers. What would standard legs save? |
| Presentation | Create a public set from the approved design. Use descriptive headings and remove private project details. |

The [skill](SKILL.md) covers [fit and services](references/fit-and-services.md), [structural review](references/structure.md), [visuals and handoff](references/visuals-and-handoff.md), [workshop sourcing](references/workshop-sourcing.md) and [makers and quotes](references/makers-and-quotes.md). Image generation, CAD, web research and communications depend on tools in the host environment.

## Find a workshop

> Use $design-custom-furniture to find someone to make one walnut record cabinet from my drawings. The tambour door needs to slide around the corner. I’m in Utrecht, Netherlands, and can assemble it myself.

The skill asks whether to search **locally, remotely or both** if you haven't already specified a preference. It looks for completed pieces that demonstrate the difficult details, checks whether the workshop accepts your kind of commission and looks into delivery or installation at your destination.

With web access, you get a shortlist with links to comparable builds, the reason each maker fits and a question to resolve any important uncertainty. Promising leads with missing evidence appear separately. You decide whom to contact.

## Try a fit check

From the repository root, run the [example desk](examples/desk.json) through the [clearance checker](scripts/check_fit.py).

```sh
python3 scripts/check_fit.py examples/desk.json
```

| Check | Available | Required | Margin |
| --- | ---: | ---: | ---: |
| Lid beside the leather pad | 15 mm | 10 mm | 5 mm |
| Chair arm inside the knee opening | 15 mm | 10 mm | 5 mm |
| Drawer travel clear of the chair | 45 mm | 10 mm | 35 mm |

Move the pad's left edge from 505 to 495 mm in a copy of the input. The first gap shrinks to 5 mm and the checker reports a 5 mm shortfall. Exit codes are 0 for pass, 1 for review and 2 for invalid input. Run the tests with `python3 -m unittest discover -s tests`.

The checker evaluates only the box pairs and margins you specify. Confirm moving parts, hardware, strength, ventilation and electrical details with the workshop before construction.

## Try a structural review

Use the [structural review](references/structure.md) for a design change or a maker’s proposal. First identify what actually supports each component. A crossbar that stiffens a wide top may do little for a loose leg joint. The [calculator](scripts/check_structure.py) supports simply supported beams, cantilevers, prescribed joint rotation and static moments about a specified support edge.

```sh
python3 scripts/check_structure.py examples/structure.json
```

The [sample cases](examples/structure.json) illustrate three separate questions.

| Question | Example result | What remains to check |
| --- | ---: | --- |
| How much does an isolated rail bend under an added central load? | 0.795 mm | Actual supports, full loads, section properties and joint slip |
| What is the remaining restoring moment about one edge? | 29.5 N·m | Other directions, sliding, uneven floors and dynamic loading |
| What movement corresponds to 0.1° over a 700 mm height? | 1.22 mm | Actual joint stiffness and displacement under a specified force |

A successful run means the arithmetic completed. The results are preliminary and apply only to the stated assumptions. They provide no assembly load rating or proof of compliance. Use supplier data and qualified review for the actual build. The test suite includes analytical cases, eccentric loads, invalid inputs, clearance and overlap checks.

## Project privacy

Keep room photos, measurements, budgets and correspondence in a separate project workspace. The included example uses illustrative dimensions. Review the supplier brief and public images separately before sharing.
