# Monster Harvesting: Design Notes

Working notes for an optional appendix on harvesting parts from a monster's carcass. It will go in the [house rules](colver-5e-homebrew-gmb.md) as Appendix H, just before Dynamic Initiative, which becomes Appendix I. This file holds the decisions, the reasons, and what is still open. Once the appendix is written, the appendix is right if the two disagree.

**Status:** the DC and the skills are settled, except that the base DC for Meat is being looked at again. Nothing has been added to the house rules yet.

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
| Meat | 7 | Anything edible. A bad roll taints it |
| Appendage | 10 | Claw, horn, tooth, beak, tail, wing, bone, skull |
| Fluid | 13 | Blood, venom, sap, slime, ink, ectoplasm |
| Integument | 16 | Hide, scales, feathers, shell, bark, plating |
| Internal Organ | 19 | Heart, eye, liver, gizzard, gland |
| Fundamentum | 22 | The part that holds the monster's magic, or an unlaid egg |

- **Before:** Four classes: Appendage 5, Integument 10, Internal Organ 15, Fundamentum 20. Blood and bones were Internal Organs.
- **Spacing:** Steps of 3 from 5 to 20 kept the old low and high with no ties. Steps of 4 or 5 put the Fundamentum out of reach too early. Then every number went up by 2, to cancel out the +2 for a Best Fit skill (see Skills). We may revisit these numbers.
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
| Adult black dragon, hide | 16 | 4 | 2 | 0 | 22 |
| Adult black dragon, unlaid egg | 22 | 4 | 2 | 8 | 36 |
| Tarrasque (Colossal), claw | 10 | 8 | 4 | 0 | 22 |
| Tarrasque (Colossal), heart | 22 | 8 | 4 | 8 | 42 |

### Rolls

Each part the party goes after is its own roll, against its own DC.

- **Turned down:** Each character picks one part per carcass. One roll for the whole carcass, compared to every part's DC.

### Skills

Pick **one** skill from **either** table, then roll once. Nothing stacks.

**Use your head: what is the creature?** Roll the skill with its usual ability. A Best Fit skill gives +2 to the roll if you are proficient in it.

| Creature | Fits | Best Fit: +2 to your roll |
|---|---|---|
| Aberration | Medicine | Arcana |
| Beast | Animal Handling, Survival | Nature |
| Celestial | Medicine | Religion |
| Construct | Arcana | Investigation |
| Dragon | Arcana | Survival |
| Elemental | Nature | Arcana |
| Fey | Arcana | Nature |
| Fiend | Arcana | Religion |
| Giant, Humanoid | Survival | Medicine |
| Monstrosity | Nature | Survival |
| Ooze | Nature | Arcana |
| Plant | Survival | Nature |
| Undead | Medicine | Religion |

**Use your body: what is the part?** Roll the ability shown, plus your proficiency bonus if you have the skill or tool.

| Part | Roll with | Fits | Why |
|---|---|---|---|
| Meat | CON | Survival, cook's utensils | Hours of heavy, messy butchering |
| Appendage | STR | Athletics, carpenter's tools | Sawing, prying, breaking |
| Fluid | CON | Medicine, alchemist's supplies | Fumes, stench and splatter |
| Integument | STR | Athletics, leatherworker's tools | Hauling off a heavy hide |
| Internal Organ | CON | Medicine, poisoner's kit | Elbow-deep, without losing your lunch |
| Fundamentum | - | Creature table only | You have to understand the monster |

- **Before:** Skills went by creature type only, so every roll was INT or WIS.
- **Aim:** Offer as many skills as possible without being too generous, and list enough of them that the DM can see what else would be reasonable.
- **CON:** The rules underuse it, and butchering a monster takes a strong stomach. Pairing a skill with a different ability is an optional rule (PHB p. 175).
- **DEX is left out on purpose:** It already does too much in this game.
- **Fundamentum:** Strong arms can get you a horn. The best part takes someone who understands the creature.
- **A bonus, not a penalty:** Players see +2 for Best Fit instead of -2 for the rest. The base DCs went up by 2, so a trained harvester's odds stayed the same.
- **Proficiency:** The +2 means "I've studied this kind of monster." Without this limit, anyone could claim it by picking the right row.
- **Layout:** People skim. Say "pick one" before the tables, put a big OR between them, and keep Best Fit on the right.

## Still open

- Whether a part can be tried more than once, and how others can help
- The base DC for Meat
- What happens on a failure, and by how much
- Whether to keep a quality roll
- How long it takes, and how soon parts spoil
- Value: the formula, and the numbers for Rarity
- Who buys parts, and what they are good for
- What shouldn't be harvested: people, good creatures
