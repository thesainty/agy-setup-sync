# Road 3: painted window by window

The way to a place that looks painted by hand from far **and** from near, in which people walk, sit and disappear behind things.

Proven on one place so far: a glasshouse library of two floors with a garden, 1630 x 1110 art pixels, 23 seats, day and night, about 85 pictures, a little over US$2 (all detours included; our guess for a second place is about half). It was drawn, thrown away and drawn again until it held; what is written here is what was left over.

![the same corner: ground laid back to one colour per material, and finished](../samples/game/flat_to_final.webp)

**The idea in four sentences.** One place is painted as *one* ground, in small windows that each see their finished neighbour. Everything that moves, is sat on or hides people is a thing of its own. Small things are painted *inside* the finished scene, so light and colour fit by themselves. Space comes first, then beauty: a door in the wrong place stays wrong, however well it is painted.

**Take it when** there is an image model at hand and the place shall look rich when somebody zooms in. **Do not take it when** nothing may be paid, or when morning, sunset and night must be three real lights: that is Road 1.

Contents: 1 Order of work · 2 Space · 3 The pictures you send · 4 Ground in waves · 5 Things · 6 Small things · 7 Taking it over · 8 Rules of drawing · 9 In front, behind, seats, night · 10 Last look · 11 What went wrong and why · 12 Money

`W` below stands for `python3 SKILL/scripts/window_tools.py`.

---

## 1. Order of work

| | Step | Done when |
| --- | --- | --- |
| 1 | **Three sketches** of the whole place, freely designed, 16:9 | the person has chosen one |
| 2 | **Bare greybox** at true scale: walls, openings, steps, floors, water, paths. No furniture | sizes and ways are right |
| 3 | **Space**: groups of things as plain blocks, walk map, seats | section 2 holds |
| 4 | **Ground**: one flat colour per material, painted in waves of windows | every tile looks good at 3x |
| 5 | **Things of their own** at exact size | a person stands beside each of them |
| 6 | **Small things**, painted in the finished scene | each can be named at 3x |
| 7 | **Light, depth, seats, night**, a page to walk about in | a person sat on every seat |
| 8 | **Last look**, tile by tile at 4x | section 10 has no finding left |

Show steps 1, 3, the first finished corner of step 4, and 8. In between go on by yourself.

The greybox of step 2 stays **empty**. A greybox full of furniture boxes ties the painter's hands, and the result looks like boxes.

---

## 2. Space (before anything is painted)

1. **Size of the whole first**, house and outdoors together. A thin strip of garden looks cramped, a huge one looks empty. Here: garden about 1.3 times the floor of the house.
2. **Groups of two to five things** that belong together, open floor between them. Rich corners, a calm middle. Nothing is put somewhere "to fill a gap".
3. **How full?** Share of the picture with busy detail about 25 to 37 %. Above half it feels stuffed, near 20 % nobody designed it.
4. **Ways:** 1.4 m wide everywhere (two people side by side), 0.7 m only directly at a seat. Chairs, pots, lamps and trunks count as obstacles.
5. **Seats somebody would really choose:** back to a wall, bed or hedge, at least 3 m of view in front, 45 cm for the legs, never the face to a wall. That a seat can be *reached* is not enough.
6. **A door sits in the wall**, its front level with the outer face of the wall. What stands nearer to us (a pier) covers the post behind it.
7. **Everything square stands with a corner towards us** (its top is a 2:1 diamond), also flower tubs and crates.
8. **Sizes against each other:** a garden arbour is smaller than a tree, a wheel of a bicycle reaches 40 % of a person. True metres are not enough beside figures with big heads: `W beside --picture scene.png --figure person.png --at X,Y --out look.png`, for every single thing.

---

## 3. The pictures you send

**One window is always 384 x 216 art pixels, enlarged 7 times** (2688 x 1512, ordered as 16:9, 2K).

```bash
W card --picture flat.png --at 1062,640 --out R.png        # picture 1: the window
W grid R.png ref.png                                       # both must say "good"
#   order picture 1 = R.png, picture 2 = ref.png, words    -> R_answer.webp   (ask for PNG or lossless WebP, never JPEG)
W grid R_answer.webp                                       # good, or do not use it
W back --answer R_answer.webp --out R_1x.png               # judge THIS one, never the big answer
```

**The most expensive lesson:** the example picture (picture 2) must have pixels of the same size as picture 1. We sent a small detail enlarged 21 times; the model painted on *its* squares, and six pictures came back with squares half as large again, or too small. Brought to the grid they had pixels of two sizes and soft edges, and they were already built in before we measured. So picture 2 is a whole window as well: a collage of finished pieces of your own place, all at the same 7 times. After that, 14 of 14 were right at the first try.

![left: painted on another grid, brought to ours; right: on the right grid](../samples/game/wrong_grid_right_grid.webp)

More rules for the pictures:
- **What is wanted must look unfinished**: plain flat colour. A full picture that shall only be "polished" comes back unchanged (3 to 9 % of the pixels).
- **What is finished stays in the window** as an anchor and is named as such: "everything in it stays exactly as it is, pixel for pixel, except …".
- **The example shows only what is wanted.** Walls in the example grow in your lawn, books in the example come back three times.
- A window of half the size enlarged twice as much comes back painted twice as fine: mud.
- **Say in words** how large the parts are, counted in squares, and what is unclear ("the brown field behind the column is floor").

The block of words that goes at the end of every order:

> Light from the upper left. Outline exactly one square wide, a dark tone of the thing's own colour, never black; a line between two things belongs to the one in front. No half squares, no blur, no gradients, no dithering, no checkerboard, no lonely single squares, no noise. No people, no letters, no frame.
> THE GRID, most important: both images are 384 squares wide and 216 high, every square has the same size in both. The answer has exactly this same grid, every square as big as the squares in image 1, not bigger and not smaller.

---

## 4. The ground, in waves

1. Lay **all** ground back to one flat colour per material: floor, tiles, lawn, path, paving. What the design needs is already in it: the inlay round the tree, the path as a band, beds as brown fields with an edge.
2. Cover the place with windows that overlap by 60 pixels or more.
3. **Wave 1:** only windows that do not touch each other. **Wave 2:** their neighbours, which now see the finished ones in the overlap. And so on. Never two windows that touch in one wave.
4. Take over only the material that was asked for, and only where nothing is finished yet. Leaves and grass that grow over an edge come along.
5. Patterns run on by themselves (herringbone, tiles). Where the tone differs a little, match the median per material in the overlap.
6. Sun patches, the shade below a gallery and under trees are multiplied **after** painting.

**Flower beds are ground, not things.** Flowers cut from somewhere and laid on the lawn always look cut out. Draw the bed as a brown shape with an edge and have it planted: groups of one kind that flow into each other, low at the edge and high at the back, grass against the stones. A tree gets a ring of low flowers.

![sent, answered, set in](../samples/game/sent_answer_placed.webp)

---

## 5. Things of their own

Chairs, tables, stairs, railings, lamps, trees, a porch: everything that hides people or is sat on.

1. A **measuring block** on flat magenta (`#FF00FF`) at exact place, size and angle in a 384 x 216 window, 2 to 8 things on it. Picture 2 as in section 3.
2. The block gives **size, place and angle, not the design.** The words describe the design.
3. Old blocks with new words give a new design that fits at once: seats and ways keep working.
4. Cut it off the magenta by colour distance. Things with purple or pink flowers lose them with an ordinary key: measure the distance to pure magenta, then replace pink rims with the thing's own dark tone.
5. **The structure must be readable first, the plant second.** An arbour with leaves over the whole roof is a tree. One third is enough.

**Long thin things look like a saw.** Slats, rails and steps at 2:1 with a hard dark line beside a hard light line are the reason. Cure: members four to five pixels thick with three tones, round ends, an outline only outside, inner joints one tone darker and interrupted, no gaps to look through between the steps.

---

## 6. Small things

Books, cups, tools and flowers decide how rich the place feels from near. Paint them **inside the finished scene**: empty the shelf or table to flat colour, then let the window be filled.

1. **Few and big.** A book is 4 to 6 pixels wide, three to five in a group, then a gap. A blossom 6 to 11 pixels, with petals and a middle.
2. **A closed outline** of one pixel.
3. **Three or four tones and one bright spark.**
4. **Strong light against dark** inside the thing.
5. **Mixed kinds:** a plant, a box, a plate between the books.
6. **One little story:** the leaning book, the open drawer, the blanket over the chair.
7. **Never the same order twice.**
8. A thing that must be recognised (a newspaper) gets a small block with its few big parts, and the words "nothing smaller than this".

---

## 7. Taking it over

```bash
W take --scene flat.png --at 1062,640 --answer R_answer.webp --mask bed_mask.png --out new.png --layer bed.png
```

The mask is white where something may change, as large as the scene. Outside nothing changes. Give the picture that was *sent* as `--scene`: what differs from it is new. `--layer` saves the new part alone, for things that hide people.

`take` warns when the painted thing goes on outside of the mask. Believe it: a mask four rows too low cut the lid off a box, and nobody saw it for two hours. Look at every take-over at 9x beside the answer.

---

## 8. Rules of drawing

| | |
| --- | --- |
| **Outline** | one pixel, a dark tone of the thing's **own** colour, about half to two thirds as light: leaves dark green, stone warm brown, steel slate blue. One rule for all, not one colour for all. People keep one dark line, so they stand out |
| **Line between two things** | belongs to the one in front |
| **Tones** | three or four per material, joints one tone darker |
| **Large faces** | never empty and never full: long boards, few joints, one knot |
| **Objects are never drawn by a program.** | A program makes blocks, masks, depth, tones and shadows |
| **Numbers** | `back` prints them. Squares with two colours: up to 6 % good, above 20 % paint again. Lone squares: up to 8 % good, flowers up to 12 % |

---

## 9. In front, behind, seats, night

- **Depth for every pixel** instead of layers: `s = u + v` of the ground below the thing (u and v are the two ground axes). A person at `s_p` is hidden by every pixel with a larger `s`. Whatever is drawn last must still ask the depth.
- A thing that people stand *in* (a ring bed with a fountain, a chair) is split: back half, person or fountain, front half.
- **Sitting:** the seat never covers the person. Chair towards us: chair, then person. Chair away from us: seat, person, back rest.
- **Shadows:** round things a round one, square things a diamond, directly under the thing. Nothing floats.
- **Night** here is a graded day picture: everything cooler and darker, warm pools at every lamp, glowing glass. A thing that stands across the border between inside and outside gets one light, not two. Lamps at a door also light the step. A real sunset was not made this way.
- **Then a page to walk in**, before the game (this kit has no ready page for Road 3; how walking, seats and depth work is in `walkable.md`): sit a person on every seat and put all pictures on one sheet, walk 150 random ways, tap like a finger. That found three faults no picture had shown.

---

## 10. The last look

Cut the place into tiles, enlarge each 4 times, and look at one after the other. Ask at every thing:

1. **Is it cut?** Feet, roots, lids, a straight edge where none belongs.
2. **Who is in front of whom?** Posts and walls, crowns and shelves, pots and wall tops.
3. **How large is it beside a person?**
4. Does it stand on our diamond grid, or flat from the side?
5. Does it have a shadow, and does the shadow have its shape?
6. Do floors meet without a strip that looks like a wall? Broken dark lines at joints?
7. Corners in paths, seams in the lawn?
8. The same thing twice side by side?
9. All of it again at night.

The first three are the ones the maker overlooks and the owner sees at once.

---

## 11. What went wrong and why

| What we saw | Cause | Now |
| --- | --- | --- |
| Good from far, mud from near | whole picture painted at once | windows of 384 x 216 |
| Things look like coloured boxes | the grey model was too finished, the model copied it | bare greybox, blocks only for size |
| Rich things on a poor ground | things painted singly, ground by program | ground painted as one |
| Small shelf ugly beside a lovely tree | details finer than one pixel | rules of section 6, painted in place |
| Pixels of two sizes | example picture with larger squares | `grid` before and after every order |
| "Too crowded", then "too empty" | things placed before the space was measured | section 2 |
| Chairs nobody could sit on | only reachability was tested | seat rules, a person on every seat |
| Arbour larger than the trees | the order asked for "the whole roof" | size against neighbours, structure first |
| Flowers like stickers | cut and laid down | beds planted in the scene |

---

## 12. Money

One picture is about US$0.025. A window of ground, a block with several things, a bed: one picture each. Say the number and the sum before you order, and wait for a yes. One answer per order; a weak one is looked at and understood before it is ordered again. Most of our repeats were our own mistakes in the order, not the model's.
