---
title: Area 1 Shared Base - Plan
type: feat
date: 2026-12-26
topic: area-1-shared-base
artifact_contract: ce-unified-plan/v1
product_contract_source: ce-brainstorm
execution: code
---

# Area 1 Shared Base - Plan

## Vocabulary

These words have the same meaning in all files. (session-settled: user-approved — chosen over several words for one thing: the terms were confusing)

| Term | Definition |
|---|---|
| Work | One of the six texts, with its author, translator and source type. A translator's notes are a work of their own, if they are added later. |
| Passage | Everything from one number in a work to the next, such as Apollodorus 1.8.3. It is reviewed as a unit and has one review file. |
| Figure | A person, god, nymph, creature, group, category, place or thing, shared by all works. It holds only a label, a note, its types, whether it is male or female, and the categories it is part of; its names, parents and deeds are facts. |
| Mark | Words at one place in a passage, their type, and the figure they mean there. If unclear, it holds several candidates. |
| Fact | One thing a passage says about figures: a kind, its roles, a quote, a claim, "said by" and a review status. |
| Kind | The sort of a fact, such as origin or death. It defines the roles, what facts are compared by, and when two of them are a conflict. |
| Candidate kind | A note on an "other" fact that says which kind it may become later. |
| Role | The part a figure plays in a fact, such as child or killer. |
| Claim | Whether a fact is stated, denied, foretold or a lie. |
| Said by | Who makes the claim: the author of the work, an author it cites, a character who speaks, or someone unnamed. |
| Event | Something that is told as a story, under one name, shared by all works. |
| Account | One telling of an event in one work. It is a fact of the kind "event" and can cover several passages. |
| Conflict | Two facts that answer the same question differently, or origin facts that together make a figure its own ancestor. It is computed, never stored. |
| Version | One answer to a question, with all facts that give this answer. It is computed from the conflicts, never stored. |
| Possible conflict | Two sources give different answers, and each of them gives only one, but both could be true. How characters count is described in "Characters as sources". It is computed, never stored. |

- "Passage" is never called "paragraph".
- "Kind" is only for facts, "type" for everything else, such as works, figures and marks.
- "Reference" is only what an answer shows, the link to a quote. Words in a text that could mean several figures are an "unclear mark".
- "Statement" is only a sentence in an answer (R2), never a part of the fact model.

## Relations

These rules say how the parts above are connected. (session-settled: user-approved — chosen over a short table: its wording was ambiguous)

**Marks and figures**

1. The words of a mark stand in a single passage. A mark never runs from one passage into the next.
2. One mark can lie inside another. "The sons of Thestius" is a mark, and "Thestius" inside it is a mark of its own.
3. A mark means one figure: the one its words stand for at that place. A group or a category counts as one figure, so "the sons of Thestius" means one figure, not four.
4. If you cannot decide which figure the words stand for, the mark lists all possible figures instead of one. It is then an unclear mark.
5. The same figure can be meant by many marks, in every work.
6. If the words of a mark do not name the figure, the mark points to another mark that shows who it is. That mark can stand in the same passage or an earlier one. In Apollodorus 1.8.3, "her brothers" points to "the sons of Thestius". A mark either points to another mark or holds the figure itself, never both, so a corrected name reaches every mark that points to it (AE18). If no passage names the figure, the mark holds the figure itself.

Each mark has one of these types. Claude proposes it, and the owner confirms it with the passage.

| Type of mark | Example |
|---|---|
| Name | "Ocypetes" (*Theogony* 265); also another name, such as "Cytherea", and the name of a group, a people or a place |
| Family description | "the sons of Thestius" (Apollodorus 1.8.3) |
| Other description | "the maid with glancing eyes" (*Theogony* 306), "a white foam" (*Theogony* 176) |
| Pronoun | "he", "her" |

**Facts**

7. A fact is read in one passage, and its quotes come from that passage. If two passages say the same thing, they give two facts. Only an account can be read in several passages, all from the same work.
8. A fact has one kind, and the kind decides which roles the fact can have.
9. A role is filled with marks from the fact's own passage. For an account, the marks can come from any of its passages. A role holds marks, a number, exact words or an entry from a short list, and the kind says which. Marks, numbers and entries can be compared. Exact words are only shown. A role without a figure or with an unsure one is one of three cases:
   - Empty: the passage says nothing about this role.
   - "Nobody", with the words that say so: the passage says that there was no one. "Hera gave birth to Hephaestus without intercourse with the other sex" (Apollodorus 1.3.5) means that he had no father.
   - An unclear mark (relation 4): the passage means someone, but it is unclear who.
10. A fact covers one child, one figure that died, one transformed figure, one member or one couple, depending on its kind (see Key Decisions). Its other roles can hold several figures if they act together: Achilles was shot "by Alexander and Apollo" (Apollodorus E.5.3), so this death has two killers.
11. A fact has at least one quote. Only an account has no quote of its own, because its facts have quotes. It has several quotes when the words that support it stand apart in the passage.
12. A fact says who makes the claim. Several names are possible for the same claim: "Hesiod and Acusilaus say that she was a daughter of Piren" (Apollodorus 2.1.3) is one fact with two names.

**Events and groups**

13. An event is shared by all works, and each of its accounts belongs to that one event.
14. A work has one account of an event for each telling it contains. Apollodorus tells the boar hunt himself and adds a second telling with "But some say" (1.8.3), so the *Bibliotheca* has two accounts of it.
15. A figure can be a member of many groups and categories, and each membership is a fact. Meleager is one of the boar hunters (1.8.2) and one of the Argonauts (1.9.16).

**Works that comment on another work**

16. The notes of a translator are a work with the source type "translator's commentary", and its author is the translator. Each note is a passage with its own review file, and it says which passage of another work it comments on. An ancient author named in a note is a cited author, as in every other work.

## Figures

- Each figure has a permanent ID. Its label and note only help to recognise it.
- If a label exists already, the new figure needs a short note. The app suggests the father, such as "Glaucus, son of Minos" (Apollodorus 3.10.3). The owner can change the note where the father does not work: Danaus has two daughters called Hippodamia (Apollodorus 2.1.5).
- The note is never shown in an answer, because it has no quote. If an answer has to tell two figures apart, it uses an origin fact with its reference.
- A figure has one or more types. The river Scamander is a god who fights Achilles (*Iliad* 21.298) and a place (Apollodorus E.4.7), and has one entry with both types.
- Each entry says whether the figure is male, female or changing, such as Tiresias. It can be empty. This is our own order too, and it is needed for questions such as "list the daughters of Zeus".
- A type is our own order and not a claim of a text. It is not part of any fact, so the owner can correct it without approving facts again. An answer that uses a type says that it is our own order.

| Type | Means |
|---|---|
| Person | mortal by birth |
| God | divine by birth, also Titans, rivers and powers such as Night |
| Nymph | a type of its own: nymphs "rank neither with mortals nor with immortals" (*Homeric Hymn* 5.247) |
| Group | particular figures who act together, such as the Argonauts or the sons of Neleus |
| Category | a sort of beings or an office, such as nymphs, Cyclopes or seers; its members are not fixed |
| Creature | an animal or a monster, such as Cerberus, the horse Arion or the Sphinx |
| Place, thing | in their usual meaning |

### Categories

- Who belongs to a category is a membership fact. The words can differ: a seer, a soothsayer and a prophet are all members of "seers". As with epithets, words that only name a figure this way, such as "a nymph Idaea" (Apollodorus 3.12.1), give a fact only once per work.
- What a text says about a category does not hold for every member.
- "Nymph" is both a type and a category. The type is our own order, and the app needs it for the list of half-bloods. A membership fact in the category "nymphs" shows that a text calls her a nymph.
- A category can be part of a larger one. This is our own order, as with events, and not a fact. Naiads, Nereids and Oceanids are part of water nymphs, and water nymphs are part of nymphs.
- If the members of a category are the children of one figure, the entry of the category names this figure. The members follow from the origin facts and need no membership facts. The Nereids are the daughters of Nereus: 45 names in Apollodorus 1.2.7, fifty in *Theogony* 240.
- From the start, passages are read for these sorts of beings: nymphs, Cyclopes, Titans, Giants, Muses, Fates, Graces, Furies, Harpies, Gorgons, Sirens, Centaurs and Satyrs. Offices such as seer, herald, priest, singer or healer are added later.
- A category can be added at any time. The passages already finished are then read again for this category only, as with a new kind (F5).

### Peoples

A people such as the Cephallenians is one entry of the type "category", shared by all works. It gets a mark only where a fact needs it: a kingship, a number of ships, or a name that comes from a figure. The same holds for all other categories. All other places are found by searching for the word.

More marks can be added later for a single people (R12). These cases may need a mark at every place:

| Case | Example |
|---|---|
| A name has two meanings | "Argives" means all Greeks in the *Iliad*, and the people of Argos in Apollodorus 2.4.4 |
| One people has several names | In *Iliad* 8.212, the same men are called "Danaans" and "Argives" |
| The people is meant, but its name is not used | "they that held Argos and Tiryns" (*Iliad* 2.559) |
| The owner wants to count how often a people is mentioned | the count comes from the marks, so it is too low without them |

### Heroes

"Heroes" is a category that the owner fills with "part of": groups such as the Argonauts and the leaders who went to Troy, and single persons such as Perseus. The review files say nothing about it.

- "Part of" is always our own order, and membership is always a fact from a text. A figure can be part of several categories.
- When the owner asks for heroes, the app replaces each group by its members, and sorts them by the number of works and then by the number of passages that mention them. These numbers are counted from the marks and not stored.
- A hero who comes from a group is shown with the membership fact as reference, such as Hercules in the list of Argonauts (Apollodorus 1.9.16). If the owner put a person on the list, the answer says so.

### Notable objects

An object gets an entry only if it is one particular object, and at least one of these is true:

1. It has a name, such as the Argo.
2. A text says who made it, such as the shield of Achilles (*Iliad* 18.478).
3. It passes between figures that the text names, such as the necklace of Harmonia (Apollodorus 3.4.2).
4. The story depends on it, such as "Ariadne's thread" (Ovid 8.169).
5. A text says what it is worth, such as the tripod for twelve oxen (*Iliad* 23.700).

- The rule also holds for animals. The horses Balius and Xanthus have names (Apollodorus 3.13.5), so they get entries. "An ox great and rich with fat" (*Iliad* 23.740) gets none.
- The owner can always add an object or an animal that the rule leaves out.
- A handover of a thing without an entry, such as "ten talents of gold" (*Iliad* 19.238), holds its exact words. It is stored and shown, but never compared.

### Half-bloods

A half-blood is a person with one divine and one mortal parent. The app works it out from the types and the origin facts, for each version separately (R24).

- Every god counts as the divine parent, also sea goddesses, rivers and winds. Achilles is a half-blood, although his mother is "a lesser goddess" (*Iliad* 20.103).
- Children of a nymph and a mortal are shown in a separate part of the list.
- The type says what a figure is by birth. Hercules stays a person, although he later "obtained immortality" (Apollodorus 2.7.7); that he became a god is a transformation with a quote.
- An answer always names the divine parent.

## Kinds

Every fact has one of these kinds. (session-settled: user-directed — chosen over keeping only the names in R14)

| Kind | Definition | Example |
|---|---|---|
| Origin | How a figure came to exist: who its parents are, or what it arose from. | "Aeacus married Endeis …, by whom he had two sons, Peleus and Telamon" (Apollodorus 3.12.6) |
| Marriage | Two figures are husband and wife, or become husband and wife. | "Zethus married Thebe" (Apollodorus 3.5.6) |
| Death | A figure dies: through another figure, by its own hand or in any other way. | "Eurytus was killed by Dionysus with a thyrsus" (Apollodorus 1.6.2) |
| Transformation | A figure gets another form or becomes something else. | "he turned her into a bear" (Apollodorus 3.8.2) |
| Event | One telling of an event in one work. This is the account. | The Calydonian boar hunt (Apollodorus 1.8.2–1.8.3) |
| Membership | A figure belongs to a group or a category. | Meleager is one of the boar hunters (Apollodorus 1.8.2) |
| Place | Where a figure comes from, was born, lives, died or is buried, or which place it founded. | "she was born in billowy Cyprus" (*Theogony* 176) |
| Kingship | A figure rules over a place or a people. | Amphictyon, "who reigned over Attica after Cranaus" (Apollodorus 1.7.2) |
| Handover | A thing, an animal or a person passes from one figure to another, as a gift, by sale or in another way. | Hermes received a sceptre from Zeus: "Zeus gave it to the messenger Argeïphontes" (*Iliad* 2.84) |
| Number | A number the text states: how many, how old, how long. | "seven sons" (Apollodorus 3.5.6) |
| Name or epithet | Another name of a figure, or the reason for a name. | "Cytherea because she reached Cythera" (*Theogony* 176) |
| Other | An action or a relation that fits no other kind, with its original wording. | "Atalanta was the first to shoot the boar in the back with an arrow" (Apollodorus 1.8.2) |

In the tables of roles below, "a group" also means a category. A group in a role also says whether the fact holds for every member, see "Groups and their members".

### Roles of origin

| Role | Holds | Remark |
|---|---|---|
| Child | marks | always exactly one figure or one group; also a thing, such as the shield of Achilles, made by Hephaestus (*Iliad* 18.478) |
| Father | marks, or "nobody" | |
| Mother | marks, or "nobody" | |
| Arose from | marks | a thing, a place or a figure, such as "a white foam" or "From Chaos" (*Theogony* 116) |
| Made by | marks | someone who makes the figure and is not called its parent |
| How | exact words | such as "without intercourse with the other sex" |

### Roles of marriage, death and transformation

| Kind | Role | Holds | Remark |
|---|---|---|---|
| Marriage | Husband | marks | exactly one figure |
| | Wife | marks | exactly one figure |
| | Details | exact words | such as "a second wife" (Apollodorus 3.12.5) |
| Death | Who died | marks | exactly one figure or one group |
| | Killer | marks, or "nobody" | several if they act together; the figure itself if it died by its own hand; empty if the passage names no killer |
| | How | exact words | weapon, cause or accident, such as "with a thyrsus" (Apollodorus 1.6.2) |
| Transformation | Who changed | marks | exactly one figure or one group |
| | Into | marks | several if the text lists them, such as "a lion, a snake, and a bee" (Apollodorus 1.9.9) |
| | Changed by | marks, or "nobody" | the figure itself if it changes itself; empty if the passage names no one |
| | How | exact words | such as "on praying to Zeus" (Apollodorus 3.5.6) |

### Roles of the other kinds

| Kind | Role | Holds | Remark |
|---|---|---|---|
| Place | Who | marks | exactly one figure or one group |
| | Where | marks | a place |
| | Link | short list | comes from, born, lives, died, buried, founded; can be empty |
| Kingship | Ruler | marks | one figure, or several who rule together |
| | Over | marks | a place or a group |
| | After | marks | the ruler before, if the passage names one |
| Handover | What | marks, or exact words if the thing has no entry | a thing, an animal or a person, such as the horses Balius and Xanthus (Apollodorus 3.13.5) or Eurycleia (*Odyssey* 1.421) |
| | From | marks | can be empty |
| | To | marks | can be empty |
| | How | short list | given, stolen, inherited, lent, taken by force, dedicated, sold, ransomed, exchanged; can be empty |
| | In return | marks, a number with its unit, or exact words | the price, such as the silver bowl for Lycaon (*Iliad* 23.740), 20 oxen for Eurycleia (*Odyssey* 1.421), or "a goodly price" (*Odyssey* 15.415); can be empty |
| Number | Of whom | marks | one figure or group, or several together, such as both parents |
| | What is counted | short list | can be empty |
| | Which ones | exact words | only if the number counts a part, such as "born to me of the self-same womb" |
| | Number | a number with its unit | |
| | When | exact words | mainly for an age (R22) |
| Name or epithet | Who | marks | exactly one figure or one group |
| | Name | exact words | the name or the epithet |
| | Reason | exact words | such as "because she reached Cythera" (*Theogony* 176) |
| | Named after | marks | such as Thebe in "Thebe, after whom the city of Thebes is named" (Apollodorus 3.5.6) |
| Membership | Member | marks | exactly one figure |
| | Group | marks | exactly one group or category |
| | Of whom | marks | can be empty, such as Hephaestus in "a priest of Hephaestus" (*Iliad* 5.9) |
| Other | Involved | marks | all figures in it, in any number |
| | Candidate kind | short list | can be empty |

### Roles of event

A fact of the kind "event" is an account.

| Role | Holds | Remark |
|---|---|---|
| Event | an event | shared by all works; an event can be part of one larger event |
| Passages | one or more passages of one work, in their order | |
| Place | marks | can be empty |
| Facts | the facts of this account, in the order of the text | a fact can stand in several accounts, because an account only points to it |

- The participants are not stored. They are the figures and groups that the facts of the account name. An answer can add a list of the members of a group, but does not say that each of them was there.
- A story gets an event if at least two facts belong together as one story, and the owner would ask for it by a name. A death with no story around it stays a single fact.
- "Part of" is our own order, not a claim of a text, so it stands in the file of the event and is not a fact. The fight with the Nemean lion is part of the labours of Hercules.
- Two accounts of one event are compared fact by fact. The accounts themselves are never a conflict.
- An account has a claim and "said by" like every fact, so an invented story is an account with the claim "lie".

### Conflicts between origins

Two origin facts about the same child are a conflict if one of these is true:

1. Both name a father, and the two have no figure in common. "Nobody" against any figure also counts. The same holds for the mother.
2. One fact says what the child arose from or who made it, and names no parent, while the other names a parent. This does not count if the thing is that parent or belongs to that parent.
3. Neither fact names a parent, and they name different things or different makers, with nothing in common.

Origin facts about different children are a conflict if together they make a figure its own ancestor. This can take more than two facts, from several sources. If the same source says all of them, R28 holds them back.

- An empty role is never a conflict.
- A thing belongs to a figure if its words contain a mark that means this figure. In "the top of his head" (Apollodorus 1.3.6), "his" means Zeus. "A white foam" (*Theogony* 176) contains no such mark.

### Conflicts between marriages, deaths and transformations

Two facts of the same kind are a conflict if one of these is true:

1. Both stand in the same passage, are said by different people, and share the husband or the wife, the figure who died, or the figure who changed. Example: "Laomedon, who married Strymo …; but according to some his wife was Placia" (Apollodorus 3.12.3).
2. Two deaths of the same figure both name a killer, and the killers have no figure in common.
3. Two transformations of the same figure have the same result, and those who caused them have no figure in common. Example: Callisto became a bear through Zeus (Apollodorus 3.8.2) or through Juno (Ovid 2.466).

Two marriages or two transformations are a possible conflict if two sources give different answers for the same figure, and each of them gives only one:

| Question | What the sources say | Result |
|---|---|---|
| Hephaestus's wife | *Iliad* 18.368: Charis; *Theogony* 945: Aglaea; *Odyssey* 8.256: Aphrodite | possible conflict |
| Procne's new form | Apollodorus 3.14.8: nightingale; Ovid 6.667: swallow | possible conflict |
| Zeus's wife | *Iliad*: Hera; *Theogony*: Metis, Themis, Hera and others | nothing, because the *Theogony* names several |

### Conflicts between facts of the other kinds

| Kind | Conflict | Possible conflict |
|---|---|---|
| Place | same passage, different sources, same figure and link | two sources name one different place each, for the same figure and link |
| Kingship | same passage, different sources, same ruler | none |
| Handover | same passage, different sources, same thing and same receiver, different giver | two sources name one different giver each, for the same thing and the same receiver |
| Number | same figures and same thing counted, different number, "which ones" empty in both, and only one answer can be true | the same, but "which ones" is filled in one of them |
| Name or epithet | same passage, different sources, same figure | none |
| Membership | a stated and a denied membership of the same figure in the same group | none |
| Other | none | none |

- For children, sons, daughters, ships and body parts, only one answer can be true. For age, duration and value, several can: Achilles at nine and at fifteen is no conflict (AE5), and the same thing can be worth more at another time or to someone else.
- "Which ones" is filled only if the number counts a part. Priam had fifty sons, and "nineteen were born to me of the self-same womb" (*Iliad* 24.485) counts a part of them. In "six lusty sons" (*Iliad* 24.596), "lusty" describes all of them, so the role stays empty. If it is unsure whether a word picks out a part, the role is filled.
- If a group is missing a member in one work, this is no conflict, because that work only says less (R21).

### Which kind fits

- **Disguise:** a figure that appears in the likeness of another one is a transformation. Athena "in the likeness of Mentor" (*Odyssey* 2.267) changes into Mentor.
- **Origin or transformation:** if a figure with its own identity changes, it is a transformation, such as Callisto, who became a bear. If something nameless becomes new figures, it is an origin with "arose from", such as "the stones which Deucalion threw became men" (Apollodorus 1.7.2).
- **Becoming a god:** a transformation into the category "gods". Aeneas is changed by Venus, "transforming him into a god" (Ovid 14.581).
- **Union without a marriage:** if an origin of the same passage already names both as father and mother, the union needs no fact of its own.
- **Handover, marriage or kingship:** a bride or a kingdom is not a handover. They are a marriage and a kingship.
- **Handover of a person:** only captives, slaves and prizes are handed over, such as Lycaon, Eurycleia and Briseis. Carrying off a lover or a bride, such as Helen or Ganymede, is an "other" fact with the candidate kind "abduction".
- **Price or value:** a price that is paid stands in the handover, in "in return". A worth without a sale is a number that counts "value", such as the tripod at "the worth of twelve oxen" (*Iliad* 23.700). The app never converts oxen into talents, because no text gives a rate.
- **Price as punishment** is not a price: "the wooers had paid the full price of all their transgressions" (*Odyssey* 13.184).
- **Gifts for a bride** stay in the marriage, in its role "details": "first he gave an hundred kine" (*Iliad* 11.218).
- **Journey:** "she came to Delos" (Apollodorus 1.4.1) is not a place fact. It belongs to the account of the event.

### Short lists

Four parts of a fact are filled from a short list: the candidate kind, the link to a place, how something was handed over, and what a number counts.

- The owner keeps the list and can add an entry at any time. An entry is never free text.
- If nothing on the list fits, the entry stays empty. The fact is complete, and its words are in the quote, but it is not compared with other facts.
- After a new entry is added, the app lists the facts with an empty entry, so that the owner can fill it and approve them again.

| List | Starts with |
|---|---|
| Candidate kind | sibling, union without a marriage, parent in name, abduction |
| Link to a place | comes from, born, lives, died, buried, founded |
| How something was handed over | given, stolen, inherited, lent, taken by force, dedicated, sold, ransomed, exchanged |
| What a number counts | children, sons, daughters, ships, age, duration, body parts, value |

### Candidate kinds

An "other" fact can carry a candidate kind, so that similar facts can become a kind of their own later.

The list starts with these four:

| Candidate kind | Example |
|---|---|
| Sibling | "Ischys, brother of Caeneus" (Apollodorus 3.10.3) |
| Union without a marriage | Dawn "had bedded with Ares" (Apollodorus 1.4.4) |
| Parent in name: adoptive, foster or nominal | "he had a putative son Menesthius, though in fact Menesthius was the son of the river Sperchius" (Apollodorus 3.13.4) |
| Abduction: a lover or a bride is carried off | "Alexander carried off Helen" (Apollodorus E.3.1) |

Flow F5 describes how a candidate becomes a kind.

### Extending the model

The model can grow if something notable comes up during annotation:

| What comes up | Where it goes | Effect on approvals |
|---|---|---|
| Something that fits no kind | an "other" fact, with a new candidate kind | none |
| Many similar "other" facts | a new kind (F5) | only these facts are approved again |
| A new sort of beings, an office or a sort of things | a new category | none |
| A new entry in a short list | the list | only the facts that get the entry are approved again |
| A new role in an existing kind | the kind; the role stays empty in earlier facts | only the facts where it is filled are approved again |
| A new rule for conflicts | the kind, because conflicts are computed | none |

### Groups and their members

Each group in a role of a fact says whether the fact holds for every member of it: yes or no. It is "no", unless the words show it and the owner confirms it with the passage. If it is "no", the app concludes nothing about single members.

- **Yes:** Hercules "slew Neleus and his sons, except Nestor" (Apollodorus 2.7.3).
- **No:** "Orpheus restrained the Argonauts" at the Sirens (Apollodorus 1.9.25). Tiphys is an Argonaut, but he had already died (1.9.23).

A group with "yes" can also hold an exception and a list of members. All three stand at the group they describe:

```yaml
f3:
  kind: death
  who-died: { group: m5, every-member: true, except: [m6], members: { passage: ap-1.9.9, source: author } }
  killer: [m1]
  quote: "he slew Neleus and his sons, except Nestor"
  claim: stated
```

**Exceptions.** An exception is part of the fact and not a fact of its own, so both are approved, flagged and rejected together. It says only that the figure is left out of this one fact. The Lemnian women "murdered their fathers and husbands", except Thoas (Apollodorus 1.9.17). Later they "put him to death" (3.6.4), and this is no conflict.

**Members.** Claude proposes the list, from the same work, and the owner picks and confirms it with the passage. It is stored as a passage and a source, and means every member that this passage names, said by this source.

- Apollodorus 1.9.9 names Taurus as a son of Neleus, so "Who killed Taurus?" is answered with both quotes.
- One work can contain several versions. Apollodorus lists Hercules among the Argonauts (1.9.16), and Herodorus denies it (1.9.19). For the children of Niobe, one passage has a list by Apollodorus and names by Telesilla (3.5.6).
- A member that is added to the passage later counts at once.
- Without a list, the app concludes nothing about single members.

**Two groups in one fact.** Each has its own exception: "they slew their bridegrooms as they slept, all but Hypermnestra; for she saved Lynceus" (Apollodorus 2.1.5). Hypermnestra stands at the killers, Lynceus at the dead. The app replaces only one group by its members at a time. It can say that Idas was killed by the daughters of Danaus, but never by which of them.

The rule is not used for memberships, for numbers, names and origins of the group itself, such as "seven sons", and not for categories.

### Versions

- Two facts that are a conflict belong to different versions.
- A line of ancestors or descendants never contains the same figure twice. The app stops at the fact that would bring a figure back, and shows this fact and its source as a conflict. All these facts stay approved. The same holds for results worked out from a line, such as half-bloods.
- A fact that says less supports every version it fits, with a note on what it leaves out. For Helen's origin, "the daughter of Zeus" (*Iliad* 3.421) supports both Zeus and Leda, and Zeus and Nemesis (Apollodorus 3.10.7), with the note "names only the father".

## Claim

Every fact is one of four:

- **Stated:** the normal case.
- **Denied:** someone says that it is not true. "Herodorus says that Hercules did not sail at all at that time" (Apollodorus 1.9.19) denies that he was one of the Argonauts.
- **Lie:** a character says it, and the work itself shows that it is not true, through the poet's words or through the story. "I am the son of Apheidas" (*Odyssey* 24.303) is a lie of Odysseus. We never judge which version of a myth is true.
- **Foretold:** an oracle, a prophecy or fate says that it will happen: "his daughter would give birth to a son who would kill him" (Apollodorus 2.4.1). What really happens later is a stated fact of its own.

Rules:

- Trees and counts use only stated facts.
- A denied fact is a conflict with a stated fact of the same kind that has the same figures in the same roles. The stated fact may name more figures. This does not hold for "other" facts: they have no fixed roles, so the app cannot know whether two of them speak about the same action.
- A lie is never compared. An answer shows it only as what the character claims.
- A foretold fact is never a conflict. An answer says that it was foretold.
- If a passage denies something and gives its own answer, only this answer becomes a fact. "Perieres was not the son of Aeolus but of Cynortas" (Apollodorus 1.9.5) gives the origin with Cynortas.

## Said by

| Part | Holds | When |
|---|---|---|
| Work | comes from the passage | always |
| Cited author | entries in the list of authors, or exact words such as "some say"; several are possible | if the work cites someone |
| Cited work | exact words, such as "in the Eriphyle" (Apollodorus 3.10.3) | if the passage names a title |
| Speaker | a mark | if a character says it. If a character quotes someone, the speaker is the one whose words they are. |

- Two facts are "said by different people" if their cited author or their speaker differs. If no cited author is given, the author of the work says it himself.
- An alternative that the author gives with only "or" counts as said by someone else, and the word "or" stands as its cited author. Example: Hippolyte was killed "by her ally Penthesilia, or by Theseus" (Apollodorus E.5.2).
- A source is the work, the author it cites and the character who speaks. Two facts have the same source if all three are the same. "Some say" in two different passages is never the same source, because nobody knows who is meant.
- **Characters as sources.** For a possible conflict, a work counts together with all its characters: it "gives only one answer" if nobody in it gives another. This holds for marriages, transformations, places and handovers. For a conflict in one passage, for opposite facts (R28) and for lists of members, each character counts separately. Cited authors always count separately. Example: in the *Iliad*, the herald calls Helen "the wedded wife of glorious Menelaus" (7.379), and she says "my husband is godlike Alexander" (24.760). The poem names two husbands, so there is no possible conflict.
- The list of authors is separate from the list of figures. An entry says which of our works the author wrote. Unnamed sources are not in the list.
- A cited claim and the author's own text are always two facts and are never merged. An answer calls them "Homer, according to Apollodorus" and "Homer, *Iliad*".
- For each claim of a cited author who also wrote one of our works, the app compares our text with it. A cited name is compared with the confirmed marks of the type "name" for the same figure. For a different name, an answer says "our translation has Ocypetes", because the difference can come from the translator.

| In our text of the cited author | Result |
|---|---|
| A confirmed name or an approved fact says the same | agrees |
| It says something else, and the work is fully annotated | differs |
| It says something else, but the work is not finished | differs so far |
| Nothing about it, and the work is fully annotated | does not contain it |
| Nothing about it, and the work is not finished | not known yet |

These examples assume that our text is fully annotated:

| Apollodorus cites | Our text | Result |
|---|---|---|
| Homer: Niobe had six sons and six daughters (3.5.6) | six and six (*Iliad* 24.596) | agrees |
| Hesiod "calls her Ocypode" (1.9.21) | "Ocypetes" (*Theogony* 265) | differs |
| Hesiod: Niobe had ten sons and ten daughters (3.5.6) | – | not in our *Theogony* |

## Positions in the Texts

**Words and neighbours.** A mark stores its passage, its exact words and a few words before and after them. Example: "him, Hercules hugged **him**, lifted him aloft" (Apollodorus 2.5.11). The app takes as many neighbouring words as it needs to find exactly one place. A quote needs neighbours only if the same words stand twice in the passage. If the words are not found, the app reports it.

**List of corrections.** The text files stay as they are. A separate list holds what is wrong in them, and the owner approves each entry.

| Entry | Example | Effect |
|---|---|---|
| Misprint | "Agamamnon" means Agamemnon (*Iliad* 11.218) | A quote shows the words of the file with the note "misprint for Agamemnon". A search for the right word finds the place. |
| Wrong passage number | The file prints 24.453 between *Iliad* 24.525 and 24.552, probably for 24.543 | The app shows the corrected number and notes what the file prints. |

**Comparing words.** Any number of spaces and line breaks counts as one space. Numbers in square brackets inside a passage, such as "[4]", are not part of a quote. They keep their place, so the translator's notes can be linked to them later (R55).

**Headings.** A heading is not part of a passage and can never be a quote. The app reads it from the file, and each passage knows the headings above it. The app uses them to move through a work and choose what to annotate next, to suggest names for events, and to find a story by its heading. Ovid has 117 names of stories, such as "CEYX AND HALCYONE", and the *Theogony* has 15 headings.

**Step before the list is filled:** the suspicious places are compared with the web page the file was copied from, because some errors may have come from saving the file. Only these places are looked up, about 25.

- If the source has the error too, it goes into the list of corrections.
- If only our file has it, the file is corrected once, before anything is annotated. After that, the files in `texts/` are frozen for good. If many errors are ours, the whole file is compared.

These places are known:

- Misprints, at least 15: such as *Iliad* 2.864, 11.218, 14.166, 14.312, 14.486, 14.506, 14.508, 16.317, 16.394, 23.192 and 23.319, and *Odyssey* 4.233, 11.504, 12.111 and 20.157.
- Numbers that do not fit their neighbours:

| Work | Number in the file | Between | Probably |
|---|---|---|---|
| *Theogony* | 545, the first of two | 507 and 545 | 535 |
| *Iliad* | 24.453 | 24.525 and 24.552 | 24.543 |
| *Odyssey* | 8.256, the second of two | 8.256 and 8.285 | 8.266 |
| Ovid | 4.581 | 4.512 and 4.543 | 4.531 |
| Ovid | 11.592 | 11.474 and 11.544 | 11.492 |
| Ovid | 11.708 | 11.573 and 11.616 | open |
| Ovid | 15.457 | 15.531 and 15.552 | 15.547 |

- Ovid 7.219 and 7.713 are printed with a bracket too many.
- After the check, the references to Ovid 4.581 and *Odyssey* 8.256 in this file are corrected too.

## Review Files

**Format.** Review files are YAML. The app writes them and always puts quotation marks around text, so that a number such as "1.10" is not read as 1.1. The beginning of Apollodorus 1.3.5 as an example:

```yaml
passage: ap-1.3.5
confirmed: true
marks:
  m1: { words: "Hera", type: name, figure: hera, after: "gave birth", status: confirmed }
  m2: { words: "Hephaestus", type: name, figure: hephaestus, before: "gave birth to", status: confirmed }
  m3: { words: "he", type: pronoun, named-by: m2, before: "according to Homer", after: "was one of", status: confirmed }
  m4: { words: "her", type: pronoun, named-by: m1, before: "was one of", after: "children by Zeus", status: confirmed }
  m5: { words: "Zeus", type: name, figure: zeus, before: "her children by", status: confirmed }
facts:
  f1:
    kind: origin
    child: [m2]
    mother: [m1]
    father: { nobody: "without intercourse with the other sex" }
    quote: "Hera gave birth to Hephaestus without intercourse with the other sex"
    claim: stated
    status: approved
  f2:
    kind: origin
    child: [m3]
    father: [m5]
    mother: [m4]
    quote: "according to Homer he was one of her children by Zeus"
    claim: stated
    said-by: { author: homer }
    status: proposed
```

An unclear mark lists its candidates, such as "she" in *Theogony* 295: `m1: { words: "she", type: pronoun, candidates: [ceto, callirrhoe], status: left-open }`.

The names of the fields can still change in the detailed design.

**Permanent IDs.** They are readable.

| What | ID |
|---|---|
| Passage | work and number, such as `ap-1.3.5`; for the hymns also the number of the hymn, such as `hy-5.247` |
| Mark, fact | counted up inside the passage, such as `m3` and `f2`; outside the file `ap-1.3.5-f2` |
| Figure | a name, such as `hera`, and `glaucus-2` for the second Glaucus |

- A number is never used again, even if its mark or fact is deleted.
- An ID never changes, even if the label or the passage number is corrected. Each passage gets its ID before anything is annotated.
- Two sessions do not work on the same passage at the same time.

**Folders.**

| Folder | Files |
|---|---|
| `passages` | one per passage, with its marks and facts, such as `ap-1.8.3.yaml` |
| `events` | one per event, such as `calydonian-boar-hunt.yaml`: the event, the larger event it is part of, and all its accounts |
| `lists` | figures, authors, short lists, corrections: one file each |

- An account lists its facts by ID, such as `ap-1.8.3-f2`, and is confirmed after its passages. Each passage can be finished alone.
- Each passage file says which marking rule its passage was marked under, and which kinds, candidate kinds and categories it was read for (F5).

**States of a fact.**

| State | Means | In answers |
|---|---|---|
| Proposed | extracted, but not confirmed by the owner, or changed since the owner confirmed it (R51) | no |
| Approved | the owner confirmed it | yes |
| Rejected | wrong; kept, so that a new extraction of this passage does not propose it again (R34) | no |
| Left open | the owner read it and cannot decide (R31) | no |
| Flagged | the owner reported a mistake, with a note (R32) | no, until the owner fixes, rejects or restores it |

**States of a mark.**

| State | Means |
|---|---|
| Proposed | not confirmed by the owner |
| Confirmed | the owner confirmed it |
| Left open | an unclear mark that the owner read and could not decide (R53) |
| Rejected | the words need no mark; kept, so that a new extraction does not propose it again (R34). No approved fact can rest on it (R51). |

- One confirmation covers all marks and facts of a passage. The list shows the marks with their figures, also those that no fact uses.
- The field "confirmed" in the passage file says that the owner has confirmed the passage at least once. It is needed for passages without marks and facts, such as *Iliad* 7.285. In the example above, `f2` was changed after that, so it is proposed again.
- Whether a passage is finished is not stored. The app works it out from this field and the states (R31).
- The state in the file alone is not enough for an approval. How the app checks that the owner confirmed it is topic 5 in [area 3](2026-12-26-1943-feat-area-3-claude-session-review-plan.md).

**When extraction runs again.**

- **Place of a mark:** its passage and where its words stand there. The neighbouring words only help to find the place, so they are not compared.
- **Meaning of a mark:** its type and the figure it finally leads to. For an unclear mark, all its candidates count, in any order.
- **Content of a fact:** its passage, kind, claim, "said by", and the figures, numbers and entries in its roles.
- **Settings of a group:** "every member", the exception and the list of members.

| The extraction proposes | Result |
|---|---|
| A mark at the same place with the same meaning | nothing, it is the same mark |
| A mark at the same place with another type, figure or set of candidates | a suggested correction |
| A mark with a few words more or less that means the same figure, such as "white-armed Hera" and "Hera" | a suggested correction |
| A mark at another place, also inside another mark with another figure, such as "Thestius" in "the sons of Thestius" | a new mark, proposed |
| A fact with the same content and the same settings, words and quote | nothing, it is the same fact |
| A fact with the same content, but other settings, exact words or another quote | a suggested correction, also if the old fact was rejected |
| A fact with other content | a new fact, proposed |

A suggested correction changes nothing by itself. It is shown next to the old mark or fact, whose state and approvals stay as they are.

- **The owner accepts it:** the change goes through the same steps as every correction (R18, R51, R52).
- **The owner rejects it:** it is saved at the mark or fact, so it is not shown again (R34). If the owner corrects something, the old version is saved in the same way: `rejected: [{ figure: zeus }]`.

**Saving a decision.**

1. The app writes the files. If one decision changes several files, for example when two figures are merged, it writes all of them or none.
2. It rebuilds the database from all files. There is no other way into the database. The pilot measures how long this takes. If it is too slow, only the changed passages are loaded, and the files stay the same.
3. It makes one Git commit per confirmation, with a message such as "ap-1.8.3: 14 approved, 2 rejected". It never pushes; the owner does.

The repository on GitHub is public, so everything in these files becomes public with a push, including notes on flagged facts.

## Goal Capsule

- **Objective:** Every fact, quote and review decision has one place and one format, so annotating and the chat can be built separately and still agree.
- **Product authority:** The owner. This file covers area 1 only; the other areas are not active scope.
- **Open blockers:** None.

---

## Product Contract

### Summary

Platform, positions in the frozen texts, the fact model, and the format of the review files.
Every other area builds on these.

<!-- ce-section: work-relationships -->
### Needs

Read the [overview](2026-12-26-1546-feat-sourced-myth-chat-plan.md) in full, and these requirements in other files.
The session for this area can extend the list.

- R31, R32, R33 in [area 2](2026-12-26-1943-feat-area-2-planning-and-monitoring-plan.md): finished passages and flags, which the review files must be able to store.
- R18, R34, R51 in [area 3](2026-12-26-1943-feat-area-3-claude-session-review-plan.md): merged figures, kept decisions and valid approvals, which the review files must be able to store.
- R23 in [area 6](2026-12-26-1943-feat-area-6-tech-design-plan.md): counts, which are computed from the facts.
- R3, R9, R10 in [area 7](2026-12-26-1943-feat-area-7-ui-plan.md): references, trees and comparisons, which the examples below use.

### Key Decisions

- **Review files are the master copy of every decision.** (session-settled: user-approved — chosen over Postgres as master with exported files: tables can change without migrating approvals) Governs R35.
- **Every work has a source type.** (session-settled: user-directed — chosen over dropping this idea from the first concept: it shows what type of text tells each version) Governs R54.
- **Translators' footnotes become a source of their own, later.** (session-settled: user-directed — chosen over leaving them out, as the first concept did: they name more ancient authors and versions) Governs R55.
- **An action inside an event that fits no named kind is an "other" fact.** Example: "Atalanta was the first to shoot the boar in the back with an arrow" (Apollodorus 1.8.2). (session-settled: user-directed — chosen over keeping it only in the event's account) Governs R14, R17.
- **A different telling cited inside a work is a separate account.** Example: Apollodorus 1.8.3 tells Meleager's death a second time with "But some say". (session-settled: user-directed — chosen over one account per work that holds both tellings) Governs R17, R19.
- **A fact covers one child, one figure that died, one transformed figure, one member or one couple, depending on its kind, and comes from one passage.** The 14 children in Apollodorus 3.5.6 are 14 origin facts, and the same parentage in another passage is another fact. A group that the text names only as a group counts as one figure. Only an account can cover several passages. (session-settled: user-directed — chosen over one fact per list, and over a shared block with one line per child: each child is approved, flagged and compared alone) Governs R14, R17, R20.
- **Every family description gets a mark.** A family description names a figure by a relative, such as "her brothers" or "the son of Peleus". Other descriptions and pronouns are marked only where a fact depends on them. (session-settled: user-directed — chosen over marking family descriptions only where a fact depends on them, and over marking every description and pronoun now, which is deferred) Governs R13.
- **A passage that tells a parentage always gives an origin fact; words that only name a figure give one only once per work.** Words only name a figure if its name can replace them and the sentence still says the same: "The son of Peleus went his way to his huts" (*Iliad* 1.303). They give a fact only if the work has no approved fact yet for the same child and the same parent. A rejection counts only for its own passage. If the approved fact is rejected later, the app offers another place with such words. This holds for everything that gives a fact only once per work, also epithets, siblings and words for a category. "By whom he had two sons, Peleus and Telamon" (Apollodorus 3.12.6) tells a parentage. (session-settled: user-directed — chosen over a fact in every passage with such words, over no facts from words that only name a figure, and over rejections that count for the whole work) Governs R14, R16, R20.
- **Things are in the list of figures, with the type "thing".** "A white foam" (*Theogony* 176) and "the white foam of thy sea" (Ovid 4.581) are marks that mean the same entry, "foam". A thing gets a mark only where a fact needs it. (session-settled: user-directed — chosen over exact words only, and over exact words with a label in the fact) Governs R13, R16.
- **An "other" fact can carry a candidate kind from a short list.** (session-settled: user-directed — chosen over no note, and over making sibling, union, death and kingship kinds right away) Governs R14, R15.
- **A role can say "nobody".** Apollodorus 1.3.5 gives two answers about the father of Hephaestus: nobody, and according to Homer, Zeus. (session-settled: user-directed — chosen over leaving the role empty: empty and "nobody" mean different things) Governs R16, R21.
- **Origin has a role "made by".** Example: "Prometheus moulded men out of water and earth" (Apollodorus 1.7.1). (session-settled: user-directed — chosen over keeping the maker only in the words of "how") Governs R16.
- **A parent in name only is an "other" fact, not an origin.** It has the candidate kind "parent in name". (session-settled: user-directed — chosen over storing it as an ordinary father or mother, and over an extra role in origin) Governs R16.
- **Origins are compared role by role, and a thing against parents unless it belongs to one of them.** Aphrodite's foam and her parents are two versions, while Athena's birth from Zeus's head and Zeus as her father are one story. (session-settled: user-directed — chosen over comparing role by role only, and over treating every thing as a conflict with parents) Governs R20, R21.
- **Sibling stays a candidate kind.** Most siblings are worked out from their parents. Words that only name a figure as a sibling give a fact only once per work, as with parentage. (session-settled: user-directed — chosen over making it a kind right away) Governs R14, R24.
- **One kind covers every death, with or without a killer.** Example: Zetes and Calais "met their end in chasing the Harpies; but according to Acusilaus, they were killed by Hercules in Tenos" (Apollodorus 3.15.2). (session-settled: user-directed — chosen over a kind for killings only, with other deaths as "other" facts) Governs R14, R21.
- **Union without a marriage stays a candidate kind.** (session-settled: user-directed — chosen over widening marriage to every union) Governs R14, R20.
- **Something nameless that becomes new figures is an origin; a figure that changes is a transformation.** (session-settled: user-directed — chosen over deciding by the verb in the translation) Governs R14, R20.
- **Two sources that each give one different answer are a "possible conflict" if several answers can be true.** The source of a fact is known, but no text says whether Charis, Aglaea and Aphrodite are versions or several marriages of Hephaestus. (session-settled: user-directed — chosen over not showing such cases, over the owner settling each one, and over calling every difference a conflict) Governs R20, R21.
- **A disguise is a transformation.** (session-settled: user-directed — chosen over an "other" fact with the candidate kind "disguise") Governs R14.
- **A place fact says with an entry from a short list how the figure is linked to the place.** The entry can stay empty. (session-settled: user-directed — chosen over storing only the exact words) Governs R14, R21.
- **Kingship is a kind of its own.** (session-settled: user-directed — chosen over "rules" as a link to a place, with "other" facts where no place is named) Governs R14.
- **What a number counts comes from a short list, and an extra role says if it counts only a part.** (session-settled: user-directed — chosen over the exact words, over entries in the list of figures, and over the short list without the extra role) Governs R14, R21, R22.
- **A journey is not a place fact.** (session-settled: user-directed — chosen over a place fact for every "came to") Governs R14.
- **A fact notes the speaker if a character says it.** Example: "The father that begat me is … Peleus, son of Aeacus" (*Iliad* 21.182) is said by Achilles. When the characters of a work count separately is described in "Characters as sources". (session-settled: user-directed — chosen over noting only the work, and over no facts from speeches) Governs R19.
- **A fact can be stated, denied or a lie.** (session-settled: user-directed — chosen over "other" facts with a candidate kind, and over not storing denials and lies as facts) Governs R19, R20, R21.
- **Cited authors are entries in a list of authors, and each citation is checked against our text.** (session-settled: user-directed — chosen over exact words, and over the list without the check: Homer cited in Apollodorus and Homer in our texts must be told apart) Governs R19, R21.
- **An account stores "what happened" as a list of its facts in the order of the text.** (session-settled: user-directed — chosen over only the passages, and over a short summary) Governs R17, R20.
- **A "some say" becomes a second account if two or more facts differ.** If only one fact differs, both facts stand in the same account, each with its "said by": "Prometheus or, as others say, Hephaestus, smote the head of Zeus with an axe" (Apollodorus 1.3.6). (session-settled: user-directed — chosen over always a second account, and over deciding each time) The owner may rethink this rule once real annotating has started. Governs R17, R19.
- **The participants of an account are computed from its facts.** (session-settled: user-directed — chosen over a list of participants stored in the account) Governs R17, R20.
- **An event can be part of one larger event.** (session-settled: user-directed — chosen over a flat list of events) Governs R17.
- **A group with an exception is one fact, and the exception stands at the group.** (session-settled: user-directed — chosen over a separate denied fact, with or without a link to the group fact, over one exception for the whole fact, over one fact for each member, and over only the group) Governs R20, R24.
- **Each group in a fact says whether the fact holds for every member.** (session-settled: user-directed — chosen over deciding it by kind, and over never concluding anything about members) Governs R17, R24.
- **The owner picks the list of members for each group that needs one.** (session-settled: user-directed — chosen over taking all members from the same work and source, and over only the members named in the account) Governs R19, R24.
- **The picked list is stored as a passage and a source.** (session-settled: user-directed — chosen over the IDs of the member facts, and over a separate list with a name) Governs R19, R35.
- **A fact that says less supports every version it fits.** (session-settled: user-directed — chosen over a version of its own, and over showing it apart from the versions) Governs R21.
- **A translator's notes are a work of their own, and each note says which passage it comments on.** Nothing is built for this now. (session-settled: user-approved — it follows from R55) Governs R55.
- **Figures with the same name are told apart by a short note, and the app suggests the father for it.** The father alone cannot identify a figure: Io has three, depending on the source (Apollodorus 2.1.3). (session-settled: user-directed — chosen over only the label, and over invented unique labels) Governs R13, R26.
- **A figure can have several types, and half-bloods are found from the types of the parents.** (session-settled: user-directed — chosen over counting a parent as divine or mortal only where a text says so) Governs R24.
- **Every god counts as the divine parent of a half-blood, and children of nymphs are shown separately.** (session-settled: user-directed — chosen over counting nymphs too, and over only the great gods) Governs R24.
- **Sorts of beings and offices are categories, and belonging to one is a membership fact.** A category can be part of a larger one, so water nymphs can be listed and grouped by sort. (session-settled: user-directed — chosen over a kind of its own, "identity", with a short list) Governs R14, R23.
- **"Heroes" is a category that the owner fills with "part of", without facts.** (session-settled: user-directed — chosen over membership facts for each use of the word "hero", and over showing only the persons mentioned most often) Governs R24.
- **A people or another category gets a mark only where a fact needs it.** (session-settled: user-directed — chosen over a mark at every place, and over no peoples) The cases that may need more are listed under "Peoples". Governs R12, R13.
- **A mark says where its words stand by the words next to them.** (session-settled: user-directed — chosen over character numbers, and over counting equal words) Governs R11.
- **Misprints and wrong passage numbers go into a list of corrections, and the text files stay as they are.** The files are first compared with their source. (session-settled: user-directed — chosen over correcting the text files, over leaving misprints, and over keeping wrong numbers) Governs R11.
- **An error that is only in our file, and not in its source, is corrected in the file once, before anything is annotated.** (session-settled: user-directed — chosen over the list of corrections for these errors too) This is the only exception to the rule that the texts are frozen. Governs R11.
- **Review files are YAML.** (session-settled: user-directed — chosen over JSON and over Markdown) Governs R35.
- **Permanent IDs are readable.** (session-settled: user-directed — chosen over random IDs, and over IDs computed from the content) Governs R35.
- **Accounts are stored in one file per event.** (session-settled: user-directed — chosen over the file of an account's first passage) Governs R17, R35.
- **Marks are confirmed together with their passage.** (session-settled: user-directed — chosen over confirming only the marks that facts use, and over each mark alone) Governs R13, R29.
- **A decision is written to the files first, and then the whole database is rebuilt.** (session-settled: user-directed — chosen over loading only the changed passage, and over the database first) Governs R35.
- **The app makes one Git commit per confirmation, and the owner pushes.** (session-settled: user-directed — chosen over the owner making the commits) Governs R35.
- **A mark holds a figure or points to another mark, never both.** (session-settled: user-directed — chosen over storing both and comparing them) Governs R13, R20.
- **A name fact has a role "named after".** (session-settled: user-directed — chosen over keeping it only in the exact words of the reason) Governs R14.
- **A prophecy is a fact with the claim "foretold".** (session-settled: user-directed — chosen over "other" facts with a candidate kind, and over not storing prophecies) Governs R14, R21.
- **Becoming a god is a transformation into the category "gods".** (session-settled: user-directed — chosen over a membership in that category) Governs R14.
- **The list of figures says whether a figure is male or female.** (session-settled: user-directed — chosen over a part of each origin fact, and over not storing it) Governs R13, R16.
- **"Handover" is a kind of its own.** Example: the necklace "some say was given to Cadmus by Hephaestus, but Pherecydes says that it was given by Europa" (Apollodorus 3.4.2). (session-settled: user-directed — chosen over an "other" fact with a candidate kind, and over not storing owners) Governs R14, R21.
- **A price is part of a handover, and a worth without a sale is a number.** (session-settled: user-directed — chosen over storing only the value as a number, and over a candidate kind) Governs R14, R22.
- **A rule decides which objects get an entry.** (session-settled: user-directed — chosen over an entry for every object in a fact, and over deciding each time) Governs R13.
- **Only captives, slaves and prizes are handed over; an abduction is an "other" fact with a candidate kind.** (session-settled: user-directed — chosen over a handover for every person who is given or taken) Governs R14, R15.
- **A passage file says whether the owner has confirmed the passage.** (session-settled: user-directed — chosen over no field, and over storing that the passage is finished) Governs R31, R35.
- **Each mark has a type, and cited names are compared with the marks of the type "name".** (session-settled: user-directed — chosen over showing both quotes without a result) Governs R13, R19.
- **A loop of origins is a conflict and never stands in one line of ancestors.** (session-settled: user-approved — chosen over holding back opposite facts from different sources) Governs R16, R21.
- **For a possible conflict, the characters count together with their work; in one passage, each counts separately.** (session-settled: user-directed — chosen over counting them always with the work, and over counting them always separately) Governs R19, R21.
- **A different proposal for an existing mark or fact is a suggested correction, and a rejected one is saved.** (session-settled: user-approved — chosen over a rule for facts only that ignores the settings of a group) Governs R13, R34, R51.
- **The model can be extended if something notable comes up during annotation.** (session-settled: user-directed) Governs R15.
- **What a passage tells about a name always gives a fact; an epithet gives one only once per work.** "The Pythian priestess then first called him Hercules, for hitherto he was called Alcides" (Apollodorus 2.4.12) tells about a name. "Swift-footed" is an epithet. Another name, such as Juno for Hera, needs no fact, because the mark already means Hera. (session-settled: user-directed — chosen over a fact for every epithet in every passage, and over no facts for epithets) Governs R14, R20.

### Requirements

**Marks and facts**

- R11. The text of each work is frozen, and every mark and quote stores its position and exact words.
- R12. Marks can be added at any time without changing earlier ones.
- R13. A mark says which figure or place is meant by a name, a pronoun or a description such as "her father" or "Tydeus' son", and facts point to the marks of the figures involved. When the name is elsewhere, the mark also points to the words that identify the figure, even in an earlier passage. Names and family descriptions are always marked, except names of peoples and other categories. Those names, other descriptions and pronouns are marked only where a fact depends on them.
- R14. Each fact belongs to one of the kinds in the section "Kinds", each with named roles.
- R15. A new kind can be added later and extracted from finished passages without changing earlier approvals. Only "other" facts that move to the new kind are approved again.
- R16. An origin can name the roles listed under "Roles of origin"; a tree shows a non-parent origin as an origin.
- R17. An event has a name and one account per work. When a work also cites a different telling of the event, that telling is a separate account and notes whom it is from: a named author or work, or "some say". Each account lists its passages, its place and its facts in the order of the text; its participants are computed from these facts.
- R19. Each fact records the work it was read in, any older author that work cites for it, and the speaker if a character says it.
- R54. Each work has a source type: narrative poetry (*Iliad*, *Odyssey*, *Metamorphoses*), handbook (*Bibliotheca*), cosmology (*Theogony*) or hymn (*Homeric Hymns*). References and comparisons show the type, and an answer can use it to describe a disagreement, such as "the handbook says X, the poets say Y". The type never decides which version is right, and it describes the work that was read, not an older author that work cites.
- R55. A source that comments on another work can be added later without changing existing texts, marks or approvals. A fact read in a translator's footnote is credited to that translator and to any ancient author the note cites, never to the work the note is about.
- R20. Each fact is stored once, and trees, counts and conflicts are computed from the facts.
- R21. A conflict is two different answers to the same question, or origins that together make a figure its own ancestor; naming different parents in different roles, or saying less than another source, is not a conflict.

**Numbers**

- R22. A number stated in a text is stored with its unit and quote, and an age is tied to the event it belongs to.

**Review**

- R35. Every decision is saved in a structured text file in the repository, one per passage and one per event, and the database can be rebuilt from these files at any time.

**Access and operation**

- R43. Everything runs on the owner's Mac, and models and database stay replaceable so it can go online later.

### Key Flows

- F5. Add a kind of fact
  - **Trigger:** The owner sees a category worth annotating that has no kind yet, or decides that a candidate kind becomes a kind.
  - **Actors:** A1, A2, A5
  - **Steps:** The kind and its roles are defined. If it was a candidate kind, the app lists all "other" facts with this candidate and proposes how their figures fill the new roles. The owner approves these facts again, because their content changes (R51); one confirmation can list many (R29). Finished passages are extracted again for that kind only and reviewed. If it was a candidate kind, this is needed only for passages finished before the candidate was on the list.
  - **Outcome:** Counts for the new kind start as incomplete and fill up, and the approvals of all other facts are unchanged.
  - **Covered by:** R15, R23, R34

### Acceptance Examples

- AE1. **Covers R3, R9, R13, R16, R21.** Conflicting origins
  - **When** the owner asks how Aphrodite came to be,
  - **Then** the answer gives two versions. In one she arose from foam (*Theogony* 176: "a white foam spread around them from the immortal flesh, and in it there grew a maiden"; Ovid 4.581: "my birth was from the white foam of thy sea"). In the other she has parents (Apollodorus 1.3.1: Zeus, by Dione). The *Iliad* names both, with a separate reference for each: Zeus, for example in 5.311 ("the daughter of Zeus, Aphrodite"), and Dione in 5.363 ("her mother Dione"). Ovid appears in both versions, but supports only the father in this one, for example in "But Jove, her father, cautioned her" (15.807), with a note that "her" is Aphrodite, named "Cytherea" in 15.779. Leaving out the mother is not a conflict with Apollodorus. The tree shows foam as an origin. More references that support either version are also correct.
- AE2. **Covers R10, R19, R22.** One passage citing older authors
  - **When** the owner asks how many children Niobe had,
  - **Then** Apollodorus 3.5.6 yields four attributed numbers: his own seven sons and seven daughters, Hesiod's ten and ten, Herodorus's two and three, and Homer's six and six. The *Iliad*'s own "six daughters and six lusty sons" is shown next to the number Apollodorus gives for Homer.
- AE5. **Covers R21, R22.** Two ages that do not conflict
  - **When** the owner asks how old Achilles was,
  - **Then** the answer gives nine, when Calchas made his declaration about Troy (Apollodorus 3.13.8), and fifteen, as admiral of the fleet (E.3.16), and does not call them a conflict.
- AE9. **Covers R17, R18.** One event in three works
  - **When** the owner asks about the Calydonian boar hunt,
  - **Then** the accounts in Apollodorus 1.8.2–1.8.3, *Iliad* 9.529 onwards and Ovid 8.262 onwards appear side by side, and both of Apollodorus's versions of Meleager's death are shown.
- AE19. **Covers R10, R19, R54.** Source types in a comparison
  - **When** an answer compares the versions of Aphrodite's origin,
  - **Then** *Theogony* is labelled cosmology, Apollodorus handbook, and the *Iliad* and Ovid narrative poetry, and no version is called more reliable because of its type.
  - **When** an answer gives Hesiod's number of Niobe's children from Apollodorus 3.5.6,
  - **Then** it is labelled as a handbook citing Hesiod, not as cosmology.

Examples in other files that also cover this area: AE11 in [area 2](2026-12-26-1943-feat-area-2-planning-and-monitoring-plan.md); AE18 in [area 3](2026-12-26-1943-feat-area-3-claude-session-review-plan.md); AE17 in [area 6](2026-12-26-1943-feat-area-6-tech-design-plan.md).

### Scope Boundaries

**Deferred for later**

- A mark for every description and every pronoun. By a rough count this adds about 35,600 marks for pronouns alone, and every finished passage has to be read again. Approvals and finished passages stay valid (R12, R51).

### Outstanding Questions

**Deferred to Planning: technical design, to be settled with the owner one topic at a time**

The owner called the model (topics 2 to 4) final on 2026-12-28, and changed it on the same day after a review: groups, sources, rejections, names, confirmed passages, loops in the family tree and repeated extraction. It can still grow, see "Extending the model".

- Topic 1. Platform: Java, Spring Boot and Spring AI versions, and whether Spring AI is needed at all.
- Topic 2 is settled, see "Positions in the Texts". Before anything is annotated, the suspicious places are compared with the source.
- Topic 3 is settled, see the sections from "Vocabulary" to "Said by". Still open:
  - How kinds are represented in Java and in the database. The owner works on this in a separate session.
  - Later, when a translator's notes are added: whether the translator's own opinion counts as a version of a myth, or only what the notes report from ancient authors.
- Topic 4 is settled, see "Review Files".

### Pitfalls of the First Version

The [overview](2026-12-26-1546-feat-sourced-myth-chat-plan.md) says where the `DEV` and `GAP` numbers and the files named below are.

**Wrong data**

| Pitfall | Evidence | Rule now |
|---|---|---|
| Labels were free text | 180 relation labels and 116 entity types | R14 |
| Some facts had no place in the model | Chaos has no parent, so its place in the lineage could not be stored (GAP-001) | R16 |
| "Conflict" had no definition | 576 approved groups, of which 106 had two or more sources | R21 |

**Corrections that did not hold**

| Pitfall | Evidence | Rule now |
|---|---|---|
| One fact was stored in two tables, and one was not reviewed | 162 rejected claims kept a matching row in the other table (GAP-012) | R20 |
| Fixes stopped at one of several files | 39 wrong rows stayed live (GAP-011) | R35 |
| Facts were loaded through Flyway scripts, which must not change after they run | A separate reseed script was needed, then needed its own fix (DEV-065, DEV-076) | R35 |

**Fragile answers**

| Pitfall | Evidence | Rule now |
|---|---|---|
| Citations were ranges that were too wide or shared | DEV-033, DEV-034 | R3, R11 |

### Sources and Research

- Spring AI: [2.1.0 release](https://spring.io/blog/2026/11/20/spring-ai-2-1-0-GA-available-now/).
