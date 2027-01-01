# Monster Harvesting: Design Notes

Working notes for an optional appendix on harvesting parts from a monster's carcass. It will go in the [house rules](colver-5e-homebrew-gmb.md) as Appendix H, just before Dynamic Initiative, which becomes Appendix I. This file holds the decisions, the reasons, and what is still open. Once the appendix is written, the appendix is right if the two disagree.

**Status:** the DC is settled. Nothing has been added to the house rules yet.

## Principles

- **Our own system.** Published and online harvesting rules are data points, not a standard to match.
- **It must work on any monster.** A DM should be able to apply it without looking the monster up in a list.
- **Killing it doesn't mean you can harvest it.** The hardest parts can be out of reach even for a level 20 character. The DM has plenty of ways to help: levels past 20, special abilities, and so on. Don't lower a DC just because it is hard to reach.

## Decided

### The DC

**DC = Anatomy + CR/4 + size + Handling**

CR/4 is rounded to the nearest whole number, and halves round up.

### Anatomy

Anatomy is the kind of part. It sets the base DC.

| Anatomy | Base DC | Examples |
|---|--:|---|
| Meat | 5 | Anything edible. A bad roll taints it |
| Appendage | 8 | Claw, horn, tooth, beak, tail, wing, bone, skull |
| Fluid | 11 | Blood, venom, sap, slime, ink, ectoplasm |
| Integument | 14 | Hide, scales, feathers, shell, bark, plating |
| Internal Organ | 17 | Heart, eye, liver, gizzard, gland |
| Fundamentum | 20 | The part that holds the monster's magic, or an unlaid egg |

- **Before:** Four classes: Appendage 5, Integument 10, Internal Organ 15, Fundamentum 20. Blood and bones were Internal Organs.
- **Spacing:** Steps of 3 keep the old low of 5 and high of 20 with no ties. Steps of 4 or 5 put the Fundamentum out of reach too early. We may revisit these numbers.
- **Meat:** It gives the scale an easy start that almost anyone can try.
- **Fluid:** Collecting it is a different job from cutting out an organ. Without it, oozes and ghosts have almost nothing to harvest.
- **Integument above Fluid:** Taking a hide off in one usable piece is skilled work.
- **Bones and skulls are Appendages:** They are sturdy and don't spoil.
- **Fundamentum beats location:** A part that holds the monster's magic is its Fundamentum, even if it is also an eye or a horn. A monster *usually* has one. A dragon can have two: its breath organ and an egg.
- **Eggs:** This means an unlaid egg, cut from inside the carcass. Getting it out whole is about the hardest job there is.
- **Name:** Was "Harvest Class." Class already means character class.

### Size

+1 for each step away from Medium.

| Tiny | Small | Medium | Large | Huge | Gargantuan | Colossal | Titanic |
|--:|--:|--:|--:|--:|--:|--:|--:|
| +2 | +1 | 0 | +1 | +2 | +3 | +4 | +5 |

- **Before:** Gargantuan was +4 and Colossal was +8.
- **Why it changed:** CR already makes big monsters harder. Bigger mostly means more work, which time and helpers can cover.
- **Small creatures:** They are harder because everything is tiny and delicate.
- **Colossal and Titanic:** They aren't defined in the house rules yet. See [issue 15](https://github.com/revloc02/revloc02-dnd-homebrew/issues/15).

### Handling

Handling is how hard this particular part is to take whole.

| Very Easy | Easy | Normal | Hard | Very Hard | Mythic |
|--:|--:|--:|--:|--:|--:|
| -4 | -2 | 0 | +2 | +4 | +8 |

Use Normal unless there is a reason not to. Each good reason moves the part one step:

- It is unusually fragile or unusually sturdy.
- It is dangerous to handle.
- The way the monster died damaged it, such as a hide burned by *Fireball*.
- The monster is a fiend. Its body starts to dissolve at death, so the harvester is racing the clock.

Notes:

- **Before:** One number, "Misc Mod," changed both the DC and the price. It is now two: Handling changes only the DC, and Rarity changes only the price. Rare parts aren't always hard to take, and hard ones aren't always valuable.
- **Mythic:** The last jump is bigger on purpose, for the few parts that should be a feat to get at all. We turned down an even +6. It was called "Nearly Impossible."
- **Normal:** Was "Medium," which is also a creature size.

### Worked examples

| Part | Anatomy | CR/4 | Size | Handling | DC |
|---|--:|--:|--:|--:|--:|
| Adult black dragon, hide | 14 | 4 | 2 | 0 | 20 |
| Adult black dragon, unlaid egg | 20 | 4 | 2 | 8 | 34 |
| Tarrasque (Colossal), claw | 8 | 8 | 4 | 0 | 20 |
| Tarrasque (Colossal), heart | 20 | 8 | 4 | 8 | 40 |

### Rolls

Each part the party goes after is its own roll, against its own DC.

- **Turned down:** Each character picks one part per carcass. One roll for the whole carcass, compared to every part's DC.

## Still open

- Whether a part can be tried more than once, and how others can help
- Which skill goes with which creature type
- What happens on a failure, and by how much
- Whether to keep a quality roll
- How long it takes, and how soon parts spoil
- Value: the formula, and the numbers for Rarity
- Who buys parts, and what they are good for
- What shouldn't be harvested: people, good creatures
