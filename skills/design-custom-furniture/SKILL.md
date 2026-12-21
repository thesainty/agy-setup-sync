---
name: design-custom-furniture
description: Design and commission custom furniture from room photos, measurements and use. Find local or remote workshops likely to build a specific piece, check their completed work and compare quotes. Use for custom desks, tables, cabinets, shelving, fitted joinery and similar pieces at any stage, including design options, ergonomics, fit checks, structural calculations, sag, wobble, bracing, tipping stability, joinery, concealed power, drawings, renderings, workshop briefs, maker budget questions, delivery estimates and public design carousels. Skip general shopping or unrelated interior decorating.
metadata:
  author: Ryan Sarver
---

# Custom Furniture Studio

Help the user get an attractive piece that fits the room, works in daily use and can be priced and made. Start at the requested stage. Give the user a concrete result at this turn. If they only want the vibe, stay with style. For a workshop reply, lead with the actual message or negotiation advice. Never impose the entire process on a small request.

## Maintain a project record

Retrieve the latest relevant measurements, photos, brochure, drawings, decisions or correspondence when available. Resolve conflicts using the latest explicit correction and current approved revision. Flag contradictions that affect fit or price. Do not mix projects or treat sketches, generated images or an early example as measured facts. Ask only for information that changes the immediate decision. Proceed with labeled assumptions where useful.

For an ongoing project, keep the following fields in a compact project record and update them when decisions change. For a quick exchange, use the conversation.

| Field | Keep track of |
| --- | --- |
| Scope | Intended use, room, viewpoints, fixed requirements, preferences, open choices |
| Geometry | Datum, actual measurements and source, clearances, hardware envelopes, proposed dimensions and unknowns |
| Structure | Support and connection geometry, load cases, calculations, uncertainty, tolerances and workshop verification |
| Appearance | Chosen form, wood tone, grain, sheen, metals, edges and approved samples |
| Decision history | Revision, change, reason, superseded choice, affected outputs and outstanding checks |
| Workshop search | Local, remote or both, agreed area, installation needs, evidence for each candidate and open questions |
| Private purchasing notes | Budget target and ceiling, location detail, target date, workshop correspondence, alternatives and totals |

Keep private notes outside supplier and public exports. Never store client data in this skill. Default to mm for technical work and plain descriptive titles. Use the user's language, destination, delivery needs and currency. Keep budget and timing separate. A target arrival is different from a workshop commitment.

## Move through the relevant stages

1. **Room and use.** Map the piece from every visible side. Identify why the existing setup fails, what stays and what can disappear. Inventory objects, reach, obstructions, storage, maintenance, access and light. Request a measured reference instead of guessing scale from perspective. Translate observed cues into specific design decisions. Read [visuals and handoff](references/visuals-and-handoff.md) for concepts, drawings or presentation.
2. **Design direction.** Offer genuinely distinct options with one reasoned recommendation. Show a workaday state as well as a clean one. Name the detail worth paying for and a simpler way to achieve it. Allow a maker to suggest a better construction. Research precedents or ready-made options when they could change the decision.
3. **Fit and function.** Read [fit and services](references/fit-and-services.md). Start with available space and the person's real posture and equipment. Work inward from the room and outward from contents, hardware, movements and service access. Reconcile both. Use [the clearance checker](scripts/check_fit.py) for explicit measured box checks when helpful. Record actual margins and unknowns. Keep service paths, support, openings and useful volume compatible. Include power and data only where needed.
4. **Structure and joinery.** For any structural question, technical design, workshop brief or change to loads, supports, material, openings or joints, apply [the structural review](references/structure.md) before release. Trace loads to the floor, distinguish sag from wobble and tipping, and check existing reinforcement first. Run [the structural calculator](scripts/check_structure.py) for defensible member, rotation or overturning cases. Report inputs, assumptions, numerical results, uncertainty and unresolved checks. Where supports are unknown, label any comparison as hypothetical. Compare the smallest useful intervention against the baseline. Recheck fit under load, access and tolerances. Request the decisive joint detail or workshop test. Give no unsupported capacity or safety verdict.
5. **Technical package.** Coordinate views against one revision. Separate fixed requirements from suggested construction and optional upgrades. Give enough detail to quote remotely. Keep the main brief concise, with drawings and detailed references at the end. Mark provisional dimensions and distinguish design intent from shop drawings. Identify the checks still owed by the maker.
6. **Find a builder.** When asked who can build the piece, read [workshop sourcing](references/workshop-sourcing.md). If the search scope is unknown, ask whether to look locally, remotely or both before searching. Rank workshops by evidence of comparable completed builds, willingness to take this commission and ability to deliver or install it. Skip this step for a brief or an existing supplier conversation unless the user also wants new makers.
7. **Quotes and purchase.** Read [makers and quotes](references/makers-and-quotes.md) for build-versus-buy, costing, supplier messages, pricing tradeoffs and order handoff. Keep the ceiling private by default. Ask for the delivered range as drawn, a maker-recommended alternative, and approximate savings and timing changes. Explain the cost of each choice and flag missing scope. Track manufacturing and door-to-door timing. Draft in the appropriate channel. Send or commit only with explicit authorization.
8. **Presentation.** If requested, build a separate public set from the same model. Keep speculative details and personal information out of production documents. Follow the export and review instructions in the visual reference.

## Recheck after each change

Trace a change through every affected view, measurement, component, load path, calculation, service path, finish, estimate and brief. Update the requested outputs and flag any earlier issued version that needs replacement. Do not alter sent communications. Recheck both the physical geometry and the wording. Turn feedback into a testable hypothesis. When workshop measurements arrive, compare predicted and observed movement under the same conditions and carry the lesson into the next review. For example, moving a cable entry to the seated user's right also changes the reverse elevation, drill location, cable length, leg access, bill of materials and supplier instructions.

Close with the recommendation or requested artifact, the key tradeoff and any unresolved decision that could change the outcome. State limits honestly. Never claim rendered, measured, tested, sent, ordered or delivered work without evidence.
