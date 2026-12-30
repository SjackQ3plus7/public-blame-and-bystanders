# How Does a Public Dispute Change When a Reply Blames an Entire Group?

**Bystander participation and attacks by authors from alternating groups in a paired simulation**

Cody · Working paper v1.1 · 30 December 2026 · AI-assisted revision approved for release · No human peer review

## Abstract

When a public reply blames an entire group instead of one opponent, do more bystanders attack members of the other group? Once the original speakers stop posting and their posts expire, do attacks by authors from alternating groups more often reach the second half of the dispute?

We simulated each eight-person dispute twice, holding visibility ties, visit order and random draws fixed. By assumption, reading an attack on oneself or one’s group raised the probability of attacking at that visit. A late sequence comprised three attacks after the opening posts expired, linked by actual reading, with authors alternating between groups and the third attack occurring in the second half. After comparing nine original settings, we tested three changes separately and together in 8,192 new scenarios. We blocked within-group attacks, fixed the probability of entering the dispute whenever posts were available, and kept ordinary replies visible while preventing readers from responding to them.

With all three changes, group blame increased the mean number of bystanders attacking the other group by 0.179 per dispute in a fixed network and raised late sequence incidence by 0.781 percentage points. In a public pool the corresponding increases were 0.224 bystanders and 1.501 percentage points. In the pool, incidence fell from over 40% to about 11–12% under both openings. It fell further under individual blame, widening the gap by 0.989 percentage points relative to the original rules.

We separately examined two earlier scenarios in which three ordinary replies intervened between an early attack and a late sequence. In a condition that hid all ordinary replies but retained shared draws, scenario 446, selected after inspecting the original results, still had a sequence with the same authors, timing and targets along a different reading path. Scenario 902 from a subsequent replication no longer had a late sequence.

Both average increases persisted across the individual and combined changes under the assumed response to being targeted. Alternating authorship alone does not establish that each author was targeted. These simulations cannot identify retaliatory motives or predict the net effects of interventions on real platforms.

**Keywords**  Public blame, intergroup conflict, bystander participation, observed reading, paired simulation

## 1  Introduction

In a public discussion, A accuses B of shirking responsibility. B could reply, “You’re the one shirking responsibility.” Or B could say, “Everyone in your group shirks responsibility.”

A fellow member of A’s group starts out as a bystander. On reading the second response, that person becomes a target too. Suppose a bystander is more likely to attack when targeted. Widening the accusation could then provoke an immediate attack. Would the difference last through the entire dispute?

Suppose the same bystander would have attacked a few rounds later had B singled out A. That person would count once under either opening. Yet posting earlier could change who else attacks. One reader might see an attack that would never have been written. Another might miss a post they would otherwise have read.

How much of the initial difference persists once A and B stop posting and their posts expire? Even if later authors attack in succession along a single reply path, a different opening might have produced another sequence of attacks. Conversely, an exchange that appears to have settled into ordinary conversation might never have started under the other opening.

We ask whether widening blame draws more bystanders into attacking and whether attacks by authors from alternating groups more often reach the second half after the opening posts expire. The original study counted all bystanders who attacked, including those who attacked only their own group. To examine participation across group lines, the new study focuses on bystanders who attacked the other group at least once.

Even disputes in which bystanders never speak matter for both questions. In scenario 446, selected after inspecting the simulations, bystanders wrote 24 posts under group blame. Under individual blame they wrote none. A sample restricted to discussions with bystander replies could preserve every one of the 24 posts while losing the entire comparison case.

This example illustrates what selection can discard. To estimate the typical difference between openings, we simulate each dispute twice and compare outcomes across all scenarios. We then use individual and post records to check how many additional immediate attackers would have attacked later under the other opening, and whether tracing the surviving chains of attacks identifies the scenarios that gained a late sequence.

Three features of the model might shape these contrasts. An attack on a fellow group member leaves another attack to read. An extra post increases the chance of reading the dispute. An ordinary reply can elicit another post. We vary these rules separately and jointly in fresh scenarios, comparing both how often a late sequence occurs under each opening and how far apart those rates are.

## 2  What observed attacks tell us about the opening

### 2.1  How bystanders become targets

Research on vicarious retribution examines retaliation by a group member against a member of another group who did not directly inflict the original harm (Lickel et al., 2006). Nawata and Yamaguchi (2011) studied punishment of uninvolved individuals in experimentally formed groups. In their second experiment, participants could decline to punish, and the researchers measured retaliatory motivation separately.

Here, bystander status depends solely on a person’s role at the opening. A member of A’s group who reads B’s accusation against the entire group can respond to B as a target. Participation alone leaves open whether that person is defending A or defending themselves. We use reading and posting records to establish whom the accusations covered and who acted.

Existing models of the spread of hate speech incorporate identity payoffs, group norms and changing relationships (Lin et al., 2026). We focus on the behavioral and communication externalities of a public attack. The choice of target changes which bystanders face an accusation. Subsequent posts can also change what others have a chance to read. To trace both changes we hold group membership and visibility ties fixed and give bystanders no psychological states for identification, hostility or anger.

### 2.2  Posts, participants and timing

Cheng et al. (2017) examined how discussion context relates to subsequent trolling. Kumar et al. (2018) identified mobilization through commenting activity after links appeared between communities. Yu et al. (2024) counted civil and uncivil comments by author, downweighting repeated comments by the same person at the margin. A given volume of attacks may reflect repeated posts by a few people or participation by many.

Counting people still requires an observation window. In a word-of-mouth simulation, Libai et al. (2013) compared conditions with and without a campaign to distinguish attracting new adopters from accelerating adoption. We similarly compare each bystander’s first attack under the two openings. Some attack under just one opening. Others attack under both at different times. A bystander who has yet to attack when observation ends is known to have abstained only within that window.

### 2.3  What a reply tree can reveal

Fehl et al. (2012) characterized reciprocal retaliation using at least three successive punishments between the same two people. Public discussion makes another relationship observable. A later author can read an earlier post and attack its author or the author’s group. A sequence may go back and forth between two people or involve someone new.

Agarwal and Falade (2026) traced several generations of comments in existing discussion trees to examine associations between toxicity upstream and in the final comment. Even when the immediately preceding comment was non-toxic, earlier comments could carry predictive information. Whether the final comment would still have appeared had an upstream post changed remains open.

Bakshy et al. (2012) distinguished the source of an information cascade from the effect of exposure, estimating the latter by randomizing opportunities to see information. We vary the scope of the opening accusation. Interaction in the model generates subsequent posts. We record both the reading path along which a sequence formed and whether the same dispute still had a sequence under the other opening. When both do, the authors and paths may differ.

### 2.4  Why sample at the opening?

Bystanders respond after the opening reply. Conditioning on their participation may change the composition of the two samples (Montgomery et al., 2018). Observing posting under both openings also lets us distinguish scenarios in which bystanders post under both, just one or neither opening (Frangakis & Rubin, 2002). We can thus compare three sampling rules directly. We retain all openings, select disputes with bystander posts separately in each condition, or retain only pairs with bystander posts under both openings.

Each post records an action and changes what the next visitor can read. We link each author to the post they read and to their own record under the alternative opening. This lets us distinguish earlier participation from new participation, identify disputes that gained a late sequence and locate those lost when sampling on replies.

## 3  Design and methods

Even if openings can be randomized, researchers usually observe each dispute under just one opening. Group totals can estimate an average difference without identifying how the same person would have behaved under both conditions (Lu et al., 2018). Paired simulation generates both histories under an explicit pairing rule and records every reading event and every decision to remain silent. An eight-person setting lets us inspect where the histories diverge. We use simulation to study collective outcomes under specified rules. The model does not predict effect sizes on real platforms.

### 3.1  Two openings for the same dispute

Groups A and B each have four members. A0 opens by attacking B0 by name. B0 responds publicly. Under individual blame B0 singles out A0. Under group blame B0 accuses all of group A, including A0, A1, A2 and A3. Both replies are attacks subject to the same display rules. Within each pair, the only intervention is to change whom B0’s reply blames.

A0 and B0 continue to visit and read but can no longer post. The other six participants are bystanders. Each of ten rounds puts the eight participants in random order and gives each one visit. Visit 7 means the seventh visit across all participants. It occurs in round one and is that participant’s first visit.

The simulations share participants, visibility ties, visit order and underlying random draws. The same person uses the same action draw at the same visit. Posts written at the same time share their corresponding random ranking draws even when their content differs. Once an earlier visitor posts differently, later visitors may read different content. Shared draws let us compare individuals while allowing discussions to diverge after the first change of action. This coupling determines how we classify an earlier attack or an attack under only one opening.

### 3.2  What bystanders can read

Both opening posts are available only during visits 1–8. New bystander posts are available for up to 16 visits starting with the next visit. A post written at visit 7, for example, remains available through visit 23. If a visitor reads and replies before it expires, the reply has its own lifetime.

Readers can read only posts by others. In the **fixed network**, each person can see posts by one member of their own group and two of the other group. Each group is randomly arranged in a ring. Readers see the next member of their ring and the members at the corresponding and next positions in the opposite ring. Visibility is directed. Seeing an author need not mean that the author sees the reader. In the **public pool**, posts by all seven other people are eligible.

At every visit the model draws a random rank for each eligible post and one unrelated item. The visitor reads only the top item. Items common to both conditions share a rank draw. A new post that ranks first displaces whatever the visitor would otherwise have read. With two eligible dispute posts, each has a one-third chance of being read and the unrelated item takes the remaining third. Reading unrelated content ends participation for that visit. A visitor can read at most one item and write at most one post per visit, and may read the same post again on a later visit.

### 3.3  How readers act

A bystander who reads a dispute post can remain silent, write an ordinary reply or attack. An ordinary reply contains no attack. The model leaves open whether it expresses agreement, seeks conciliation or changes the subject.

On each visit a bystander draws one of two action profiles with equal probability. After an ordinary reply, for example, the attack probabilities are 5% and 20%, averaging 12.5%. Table 1 averages the two profiles. The appendix details the draws.

**Table 1. Bystander action probabilities in the fixed network and baseline public pool**

| Post actually read | Silence | Ordinary reply | Attack |
|---|---:|---:|---:|
| Ordinary reply | 45% | 42.5% | 12.5% |
| Attack on someone else that does not target the reader or their group as a whole | 35% | 27.5% | 37.5% |
| Attack on the reader or the reader’s entire group | 20% | 27.5% | 52.5% |

The last two rows differ by a prespecified rule. When a bystander actually reads an attack on themselves or their group, the model transfers 15 percentage points from silence to attack within the profile drawn for that visit. Ordinary reply draws remain unchanged. The adjustment does not apply if the person missed the attack or if it named only another member of their group.

In the less aggressive profile, for example, a draw in [0, 0.55) yields silence after an attack on someone else, [0.55, 0.85) yields an ordinary reply, and the remaining draws yield an attack. An attack on the reader or their group changes only [0.40, 0.55) to attack. Thus a draw of 0.50 yields silence when someone else is named and an attack when the whole group is blamed.

Suppose A1 and B1 both read B0’s reply blaming all of group A. The accusation covers A1 and excludes B1. A1’s attack probability rises, though the draw still determines the action. B1 may also attack at the unadjusted probability. Attackers usually name the author they have just read, with a 35% chance of widening blame to that author’s entire group. Attacks within groups are allowed.

The scope of blame can change posting only if actual readers respond differently to being targeted. With that response switched off, bystanders act solely according to whether they read an attack or an ordinary reply. The first actions match, so subsequent eligible posts and draws match, and posting stays identical throughout. All 80 public-pool check pairs met this expectation.

The immediate increase in a targeted reader’s attack probability is an input. It leaves open whether that person would attack later anyway and what the next visitor would read if a new post appeared. The probabilities serve to compare possibilities and have not been calibrated to platform data.

### 3.4  Two primary outcomes and supplementary criteria

**Participation.** All six bystanders enter the analysis, including those who never speak or never read a dispute post. The original study counts anyone who attacks at least once, including within-group attacks. Ten attacks by one person still count as one attacker. One bystander in one scenario contributes one person–scenario record. Each of the nine primary settings in the original validation batch yields 1,024 × 6 = 6,144 records paired across openings. Section 3.6 defines the separate count of outgroup attackers in the new sample.

**Count late sequences by scenario.** All three attacks must occur after visit 8. The second author must have read the first attack and the third author the second. Authors’ groups must alternate A–B–A or B–A–B. The first and third authors may be the same person. We count a scenario as having a late sequence if at least one such triple ends at visits 41–80. The alternation concerns authorship. An attack can target a member of the author’s own group.

Why start at visit 41? Direct replies to the opening posts can appear as late as visit 8 and remain readable through visit 24. Replies to those posts can appear as late as visit 24 and remain readable through visit 40. By visit 41 the opening posts and the first two generations of replies have all expired.

A stricter criterion requires three distinct authors. Each must have just read an attack targeting themselves or their group. Checking the first author’s status requires looking back one additional post.

**Trace origins through actual reading.** Starting from the first attack in a triple, we follow the posts that successive authors read, working backward. An unbroken series of attacks reaching a bystander attack in visits 1–8 is a continuing chain. If we encounter an ordinary reply first, we classify the sequence as a restart. A restart marks a break in attacks on that branch alone. Attacks may continue elsewhere. A dispute may contain only continuing chains, only restarts, both origins or no late sequence.

### 3.5  Planned comparisons and follow-up checks in the original study

Two early simulation batches informed the questions. We then fixed the primary outcomes, sample sizes, comparison methods and stopping rules and ran the original validation batch with seed 7294311. The seed determines the batch’s random draws. A seed and scenario number identify a reproducible scenario within a setting.

The formal comparisons cover the fixed network and eight public-pool settings, each with 1,024 pairs. We applied a Bonferroni correction across the 18 comparisons for two primary outcomes to control the nominal familywise error rate at 5%. The pairing unit is the scenario. Differences always subtract individual blame from group blame. For counts we use the sample standard error of the paired differences to construct approximate simultaneous confidence intervals. For the binary sequence outcome we use two-sided exact McNemar tests and report adjusted p values and conservative simultaneous confidence intervals for risk differences. Denominators include scenarios with no bystander posts.

Before running the validation batch we also defined strict sequences, origins, first-attack timing and direct changes in action for descriptive and sensitivity analyses. The nine main settings yielded 9,216 pairs and supplementary settings another 1,760, totaling 10,976. Three local comparisons triggered by prespecified conditions added 512 pairs each, or 1,536 pairs. Settings share scenario numbers. The combined 12,512 pairs therefore cannot be treated as that many independent disputes.

After seeing the original results, we examined sequence authors, changes in origin and the consequences of selecting scenarios by posting status. To check whether one reading path would recur with different random draws, we specified further criteria and used four new seeds in the same fixed-network setting, with 1,024 pairs per batch. We report those batches separately from the original 18 comparisons. Appendix Table C lists the original validation settings and local comparisons.

### 3.6  Testing three rules in a new sample

After the original comparisons, we wrote a separate protocol addressing three challenges to the model. We had already examined the original validation batch and the path checks in Section 6. The new comparisons form a separate family. We recorded the protocol locally before generating the new trajectories. There was no public preregistration.

**Allow only outgroup attacks.** All conditions in the new sample retained the same behavioral assumption. Reading an attack directed at oneself or one’s group shifted 15 percentage points of probability from silence to attack. Only then did the model determine whether that attack could be posted. The original rules allowed attacks on a fellow group member or on the entire group. Excluding such attacks from the count would still leave them available to other readers. We therefore blocked them before posting. The main intervention substituted silence. A supplementary condition preserved the post as an ordinary reply. Neither redirected the attack toward the other group.

**Decide first whether to read the dispute.** With k eligible posts for a particular reader at a visit, the original probability of reading the dispute is k/(k+1). The marginal increase from one more post is 1/[(k+1)(k+2)]. Under the new rule, visitors still read unrelated content if nothing is available. Otherwise a fixed probability determines whether they enter the dispute. If they do, they read the highest-ranked eligible post. We averaged k/(k+1) across all bystander visits with eligible posts under individual blame in the original validation batch. This gave 59.92% in the fixed network and 80.25% in the public pool. Both openings reuse the rank draw for the unrelated item at each visit. Additional conditions set entry to 50% or 75%. Calibration preserves a conditional average. Entry can rise with one post and fall with many. Total exposure remains free to change. Visits stay scheduled throughout, with no permanent exit.

**Visible replies with no response.** Ordinary replies keep their ranking draws and remain available for 16 visits. A visitor who enters the dispute and reads an ordinary reply stays silent and cannot read a second post on that visit. We call this the read-only condition. In a hidden condition the reply is recorded but never shown. In a conversation-only condition the reader may stay silent or write another ordinary reply. Every draw that would have produced an attack produces an ordinary reply instead, preserving the immediate probability of posting. A final condition shortens availability from 16 visits to one with no other change. Ordinary replies carry no semantic label.

**Sample and pairing.** We used seeds 7294316–7294323, with scenario numbers 0–1023 for each. Every scenario served in the fixed network and the public pool. Combining three binary changes gave eight settings, plus the six supplementary settings above. The 14 settings in each of two environments yielded 229,376 paired observations based on 8,192 independent scenario keys. All conditions sharing a key used common draws. Separate checks of scenarios 446 and 902 are excluded from these samples.

**Outcomes.** Blocking within-group attacks directly removes one form of participation counted in the original study. To compare the same behavior across conditions, we now count bystanders who attack a member of the other group or that group as a whole at least once. Table D retains the count of all attackers. The other primary outcome remains the occurrence of a late sequence defined by alternating authorship.

Within each scenario we subtract the outcome under individual blame from that under group blame. This is the opening contrast. To estimate how much a rule change alters that contrast, we subtract the contrast under the original rules from the contrast under the changed rules for the same scenario.

In each environment and for each outcome, we estimate five opening contrasts under the original rules, each single change and all three changes together. We also compare the four modified contrasts with the original, giving 36 intervals in all. We divide the sample standard deviation of the scenario-level differences by the square root of 8,192 and use the standard normal 1 − 0.05/72 quantile of approximately 3.197 for approximate simultaneous 95% intervals. The protocol limits comparisons with fewer than 30 nonzero contributions to descriptive reporting. The minimum observed count was 35, where the normal approximation calls for particular caution. Intervals condition on calibrated entry probabilities and omit calibration uncertainty. The original binary tests and intervals retain their earlier method. We report the two families separately.

Before generating new data, we matched all visits and posts in 4,096 original histories across the two environments and separately checked scenario 902. A separate program then reconstructed outcomes from actual authors, targets and read posts across all 458,752 new histories. We rechecked every eligible set and rank in every 128th scenario within each seed and in all pairs discordant on either the broad or strict sequence measure.

**Table 2. What each comparison can establish**

| Evidence | Question addressed | Question still open |
|---|---|---|
| Assumed action probabilities | Which readers are more likely to attack immediately? | Do real readers react this way? |
| 18 planned comparisons | How much do participation and late sequence incidence change on average under these rules? | Do the increases differ between display environments? |
| Pairing by prespecified criteria | Who attacks earlier and which scenarios meet the strict criterion? | Would individuals keep their classification under another coupling? |
| Post hoc inspection of pairs | Which scenarios does selection by origin or posting miss? | What independent effect does a particular reply have? |
| Four further batches under written criteria | Does a specified reading path recur under different draws? | Does it recur under different behavioral rules? |
| Supplementary parameter and size comparisons | Which rankings reverse under the tested changes? | Which parameters best fit real platforms? |
| 36 comparisons in the new sample | Does the opening contrast persist, and how much does it change? | What happens if bystanders leave or the platform makes group accusations less visible? |

*For participation, the original set of 18 comparisons counts all bystanders who attack. The new set of 36 counts those who attack the other group at least once. We adjust for multiplicity separately within each set of comparisons. Four additional batches used to check reading paths are reported separately. Counts of matching paths and net gains in scenarios with a sequence are distinct.*

## 4  Participation and late sequences in the original validation batch

### 4.1  Participation rose in all nine settings. Only the fixed network showed an adjusted increase in late sequences

Widening blame to the entire group increased the mean number of bystanders who attacked by 0.078 to 0.192 per scenario across the nine settings. All nine approximate simultaneous 95% confidence intervals for the mean differences lay above zero. Table 3 compares two settings with identical behavioral rules and different visibility. Appendix Tables A and B cover all nine.

**Table 3. Primary outcomes in two display environments, 1,024 pairs per row**

| Outcome and environment | Individual | Group | Mean or risk difference | Simultaneous 95% CI |
|---|---:|---:|---:|---:|
| Fixed network, total attackers | 2,544 | 2,741 | +0.192 per scenario | 0.114 to 0.271 |
| Public pool, total attackers | 5,085 | 5,165 | +0.078 per scenario | 0.026 to 0.130 |
| Fixed network, late sequence | 166 | 181 | +1.465 pp | 0.127 to 3.090 |
| Public pool, late sequence | 433 | 440 | +0.684 pp | −0.572 to 1.957 |

*Attacker totals count person–scenario records. Sequence totals count scenarios. Intervals use a normal approximation for mean counts and a conservative construction for risk differences, in the units of the difference column. Throughout, pp denotes percentage points. Public pool refers to the baseline setting.*

In the fixed network, 73 scenarios gained attackers under group blame, 951 had the same number and none lost attackers. The 197 additional person–scenario records were concentrated in those 73 scenarios, averaging 2.70 additional attackers there. Across all 1,024 pairs the increase averaged 0.192.

In the public pool, the mean number of attackers rose from 4.966 to 5.044. The count rose in 35 scenarios, stayed the same in 988 and fell in one. Even a rule that only raises attack probability when a reader is targeted can yield fewer attackers over a whole dispute.

Of the nine late sequence comparisons, only the fixed-network difference survived multiplicity adjustment. Incidence rose from 16.21% to 17.68%. Fifteen scenarios had a sequence only under group blame and none only under individual blame, adjusted *p* = 0.00110. In the baseline public pool incidence rose from 42.29% to 42.97%, adjusted *p* = 0.281.

Baselines under individual blame already differed. Public-pool readers could see more authors and both participation and sequence incidence started higher. Table 3 tests each opening contrast within its own environment. Establishing whether the increase was greater in the fixed network would require a direct comparison of the two increases.

### 4.2  How many immediate attackers would have attacked anyway?

In the baseline public pool, bystanders wrote 11,939 attacks under individual blame and 12,239 under group blame. Counting the first attack per person per scenario, the extra 300 posts comprised a net increase of 80 first attacks and 220 repeat attacks.

The net gain of 80 masks changes in both directions. In Table 4, 81 person–scenario records show attacks only under group blame and one only under individual blame. Among those who attacked under both, 135 attacked earlier under group blame and six earlier under individual blame.

The 81 who attacked only under group blame wrote 160 attacks, including 79 repeats. A1 in scenario 370, the sole bystander who attacked only under individual blame, attacked once. The remaining 141 of the net 220 additional repeat attacks therefore came from bystanders who attacked under both openings.

**Table 4. First attack by the same bystander in the same dispute, in person–scenario records**

| Activity across openings | Baseline public pool | Fixed network |
|---|---:|---:|
| Attacked only under group blame | 81 | 197 |
| Attacked only under individual blame | 1 | 0 |
| Attacked under both, earlier under group blame | 135 | 38 |
| Attacked under both, earlier under individual blame | 6 | 2 |
| First attacked on the same visit under both | 4,943 | 2,504 |
| Never attacked under either | 978 | 3,403 |
| Total | 6,144 | 6,144 |

*Six bystanders per scenario, paired by scenario number, person, visit order and random draws. We compare timing only among those who attack under both openings. “Only” refers to the 80 visits observed. The two cumulative counts alone cannot recover these categories (Section 9.3).*

Some bystanders read the opening response on the same visit in both simulations and switched from silence under individual blame to attack under group blame. Of 128 such records in the public pool, 98 would also have attacked later under individual blame. Only 30 never attacked under individual blame. Counting each immediate switch as an additional attacker over the whole dispute would include 98 cases of earlier action.

The ordering reversed in the fixed network. Of 95 such switches from silence to attack, 28 would have attacked later under individual blame and 67 attacked only under group blame. Even with the same immediate action rule, the result over the full window depends on the opportunities available under the other opening.

The ordering reverses once we set those 128 person–scenario records aside in the public pool. In 37 of the remaining records the bystander attacked earlier under group blame. In 51 the bystander attacked only under group blame. This grouping depends on behavior after the opening. Additional posts change both what is available and which other posts get read, so we cannot attribute all remaining changes to indirect transmission.

### 4.3  Who produced the sequences gained in 15 fixed-network scenarios?

Of the 1,024 fixed-network pairs, 15 had a late sequence only under group blame. We refer to these as scenarios that gained a sequence. All 15 fell within the 73 scenarios that gained attackers. The remaining 58 gained attackers without any change in whether a late sequence occurred.

Our post hoc inspection of authors found that each of the 15 scenarios had at least one sequence author who never attacked under individual blame. In 12 scenarios this overlap follows directly from the criteria.

Under individual blame, seven had no bystander posts and five had only ordinary replies. With zero original attackers in each of those 12, every sequence author under group blame necessarily qualified. Only in the remaining three did the authors’ identities matter for this check. In scenario 680, for example, only A2 attacked under individual blame, while B1, A3 and B3 completed a sequence under group blame. We did not independently vary who could participate while holding the opening fixed. The overlap in these 15 scenarios cannot establish that adding attackers caused the sequences.

How often did a third author enter a sequence? Seven scenarios had only two-person exchanges. Eight contained at least one sequence by three distinct people. Even when the authors differed, none of them need have been targeted by the post they read.

**Table 5. A sequence by three distinct authors in scenario 324**

| Visit | Author | Target of attack just read | Target of author’s next attack |
|---|---|---|---|
| 20 | B3 | All of group A | All of group B |
| 36 | A1 | All of group B | B3 alone |
| 48 | B1 | B3 alone | A1 alone |

B3 belongs to group B and A1 to group A. Each read an attack on the opposite group. The third author, B1, shares a group with B3, but A1 named only B3. Authors alternated B–A–B. None of the three readings triggered the adjustment for being targeted.

Applying the strict criterion to all 1,024 fixed-network pairs identified the same 20 scenarios under both openings, with none unique to either. Scenarios with a late sequence but no strict sequence rose from 146 to 161. The observed increase occurred only under the broader definition.

## 5  Can tracing attacks identify which scenarios gained a sequence?

### 5.1  Of 63 scenarios with a continuing chain, 54 already had a sequence under individual blame

We can trace the origin of a sequence through the posts its authors read. To tell whether its scenario gained a sequence, we must check the entire dispute under the other opening. Table 6 compares these judgments. A continuing chain need only reach a bystander attack within visits 1–8 through consecutive attacks. That bystander need never have read the opening response.

**Table 6. Paired origins of late sequences in the fixed network**

| Individual blame | None | Restart only | Continuing only | Both | Total |
|---|---:|---:|---:|---:|---:|
| None | 843 | 6 | 9 | 0 | 858 |
| Restart only | 0 | 112 | 0 | 1 | 113 |
| Continuing only | 0 | 0 | 50 | 0 | 50 |
| Both | 0 | 0 | 0 | 3 | 3 |
| Total | 843 | 118 | 59 | 4 | 1,024 |

*Cells count matched scenarios. Rows classify individual blame and columns classify group blame. The same classification under both openings need not imply identical authors or reading paths.*

In the first row of Table 6, 15 scenarios had no sequence under individual blame but did under group blame. Nine had only continuing chains and six only restarts. In the latter six, tracing any late sequence backward through consecutive attacks led first to an ordinary reply.

Under group blame, 63 scenarios had a chain of attacks traceable to the early period, 59 with continuing chains alone and four with both origins. Using those 63 to identify gains would include 54 scenarios that already had a sequence under individual blame, find only nine gains and miss six others. The comparison concerns whether any late sequence occurred. Its authors and path can differ across openings.

One scenario retained a sequence but changed its mix of origins. Scenario 509 had only restarts under individual blame and gained a continuing chain under group blame, moving into “both.” The number with a continuing chain thus rose from 53 to 63, a net increase of ten, of which only nine went from no sequence to a sequence. The restart-only count rose from 113 to 118, a net increase of five despite six newly positive scenarios with only restarts.

### 5.2  Which attacks did ordinary replies separate?

We selected scenario 446 retrospectively from those six. At visit 7, A2 read B0’s reply in both simulations. When B0 named only A0, A2 remained silent and no bystander posted throughout the dispute. When B0 blamed all of group A, the accusation included A2, who attacked B0. Figure 1 follows one branch among the 24 bystander posts under group blame.

**Figure 1. One reading path from the opening response to a late sequence in scenario 446**

| Visit | 7 | 13 | 27 | 35 | 46 | 49 | 64 |
|---|---|---|---|---|---|---|---|
| Author | A2 | A1 | B1 | A3 | B2 | A3 | B2 |
| Action | Attack | Ordinary reply | Ordinary reply | Ordinary reply | Attack | Attack | Attack |

*Read from left to right. Each successive author read the preceding post. The figure shows seven of the 24 bystander posts under group blame. Other branches may have received posts between successive visits shown here.*

The attack at visit 7 expired after visit 23. What did B2 read at visit 46? On the branch in Figure 1, three ordinary replies split the 39 visits between attacks into gaps of 6, 14, 8 and 11. Each gap fell within a post’s lifetime.

At visit 46, B2 read the ordinary reply A3 had posted at visit 35. Without any adjustment for being targeted, B2 attacked all of group A. A3 then attacked B2 and B2 attacked group A again. These last three posts form a late sequence.

Consecutive attacks had stopped on this particular branch. During the first eight visits, when the opening posts remained visible, A2 was the only bystander to read B0’s reply. B2 never read it, yet had already attacked B1 on another branch at visit 18. Visit 46 marks the restart of attacks on the branch shown. B2 had attacked before.

Bystander behavior first diverged at visit 7. We varied the scope of the opening accusation and never separately removed the ordinary reply at visit 35. This path alone cannot tell us whether the dispute would still have produced a sequence without that reply.

### 5.3  What if the sample includes only disputes with replies?

Scenario 446 yielded 24 bystander posts under group blame and none under individual blame. A sampling rule requiring bystander participation could keep all 24 or discard them all. What does each rule compare? Table 7 counts both ordinary replies and attacks as posts.

**Table 7. Fixed-network scenarios by bystander posting under the two openings**

| Bystander posts | Pairs | Sequence under individual blame | Sequence under group blame | Difference |
|---|---:|---:|---:|---:|
| Both openings | 811 | 166 | 174 | +8 |
| Group blame only | 28 | 0 | 7 | +7 |
| Individual blame only | 0 | 0 | 0 | 0 |
| Neither opening | 185 | 0 | 0 | 0 |
| Total | 1,024 | 166 | 181 | +15 |

**Select separately in each condition.** This retains 811 scenarios under individual blame and 839 under group blame. All scenarios with a sequence remain. Rates are 166/811 (20.47%) and 181/839 (21.57%), about 1.10 percentage points apart. All 24 bystander posts in scenario 446 survive, while the corresponding silent dispute disappears.

**Require bystander posts under both openings.** Only 811 pairs remain. Sequence rates are 166/811 (20.47%) and 174/811 (21.45%), about 0.99 percentage points apart. Of 213 excluded pairs, 185 had no bystander posts in either condition and 28 had posts only under group blame. These 28 include seven scenarios that gained a sequence, among them scenario 446.

Separate selection compares samples of different composition. Joint selection covers only disputes that would elicit posts under both openings. For the full population of openings, the denominator is 1,024 pairs and the difference is 1.465 percentage points. Both restrictions produced smaller differences in this batch. The direction of change in other samples remains open.

### 5.4  How much do the two omissions overlap?

Relying on unbroken chains of attacks misses six gains. Requiring bystander posts under both openings excludes seven. Five scenarios, including 446, belong to both sets. No bystander replied under individual blame and all late sequences under group blame restarted after ordinary replies.

**Table 8. The 15 fixed-network gains by posting status and origin**

| Under individual blame | Restart only under group blame | Continuing only under group blame | Total |
|---|---:|---:|---:|
| No bystander posts | 5 | 2 | 7 |
| Bystander posts | 1 | 7 | 8 |
| Total | 6 | 9 | 15 |

Scenario 240 had bystander posts under individual blame, yet its new sequences were all restarts. In two other scenarios no bystander replied under individual blame, yet the sequences under group blame traced continuously to early attacks. Both rules retained the remaining seven.

## 6  Do paths through ordinary replies recur with different seeds?

### 6.1  Scope of the follow-up

We chose scenario 446 after seeing the results. Table 6 already shows that changing the opening can yield a late sequence even when attacks on its path were interrupted. With different draws, could we again follow a single reading path from a bystander who switched to attack on reading the opening reply, through ordinary replies, to a late sequence? We specified three conditions before the follow-up.

1. No bystander posts under individual blame at any time.
2. Under group blame there is at least one late sequence and every late sequence restarts after an ordinary reply.
3. At least one sequence traces back to a bystander who read the opening response on the same visit in both simulations, stayed silent under individual blame and attacked under group blame. **An ordinary reply must lie on that same observed reading path** between the switch and the late sequence.

A scenario had to meet all three conditions to qualify. We then checked the order of posts on the same path. Did at least three consecutive ordinary replies immediately follow the initial switch, with attacks continuing uninterrupted thereafter into a late sequence? How often were there exactly three ordinary replies? We counted each scenario once per criterion without requiring the original authors or times.

### 6.2  Eleven of the additional 4,096 pairs qualified

Five scenarios in the original validation batch met the three conditions. Only scenario 446 had exactly three intervening ordinary replies. Each of the two historical batches that informed the research question had one qualifying scenario, neither with that arrangement. Only the 14 historical pairs with a sequence under exactly one opening required path checks. No other pair could meet the first two conditions together. As specified before the check, finding no exact three-reply instance in the historical batches triggered four preselected new seeds with 1,024 pairs each. Network generation, behavioral probabilities and the observation window stayed fixed.

**Table 9. Results by random seed, 1,024 pairs per batch**

| Batch and seed | Individual | Group | Group only | Individual only | Qualifying | At least three | Exactly three |
|---|---:|---:|---:|---:|---:|---:|---:|
| Historical 720281 | 141 | 147 | 7 | 1 | 1 | 0 | 0 |
| Historical 720282 | 176 | 182 | 6 | 0 | 1 | 0 | 0 |
| Validation 7294311 | 166 | 181 | 15 | 0 | 5 | 1 | 1 |
| Additional 7294312 | 169 | 175 | 6 | 0 | 1 | 1 | 0 |
| Additional 7294313 | 152 | 158 | 6 | 0 | 1 | 0 | 0 |
| Additional 7294314 | 156 | 166 | 10 | 0 | 5 | 1 | 1 |
| Additional 7294315 | 151 | 154 | 7 | 4 | 4 | 0 | 0 |

*The four columns after the seed count scenarios with a late sequence by opening. The last three columns successively restrict group-only scenarios to those meeting Section 6.1, then by the number of consecutive ordinary replies. Each column counts scenarios. The historical batches informed the question and the validation batch supplied the example. All three are excluded from the additional sample.*

Across the four additional batches, 29 scenarios had a sequence only under group blame and four only under individual blame, a net gain of 25. Eleven of the 29 met all three conditions, or 11/4,096 (0.27%) of all additional pairs. In just two, at least three ordinary replies immediately followed the switch, four replies in one case and three in the other. Only one of the four new seeds produced the exact three-reply arrangement.

In the last batch, for example, seven scenarios had a sequence only under group blame and four of the seven met the path criteria. Four other scenarios had a sequence only under individual blame. The batch thus gained just three scenarios with sequences on balance. The number of scenarios meeting the path criteria can therefore exceed the net gain for the batch.

### 6.3  Two reading paths, post by post

The four-reply case was scenario 1013 under seed 7294312. The exact three-reply case was scenario 902 under seed 7294314, selected for comparison under the follow-up protocol. Scenario 902 had no bystander posts under individual blame and 13 under group blame. Table 10 shows one observed reading path from each of scenarios 446 and 902.

**Table 10. Two reading paths through three ordinary replies**

| Position on the path | Scenario 446 (seed 7294311) | Scenario 902 (seed 7294314) |
|---|---|---|
| Attack after reading opening reply | Visit 7, A2 | Visit 8, A2 |
| First ordinary reply | Visit 13, A1 | Visit 16, B1 |
| Second ordinary reply | Visit 27, B1 | Visit 32, A2 |
| Third ordinary reply | Visit 35, A3 | Visit 40, A3 |
| First attack of sequence | Visit 46, B2 | Visit 48, A1 |
| Second attack of sequence | Visit 49, A3 | Visit 64, B2 |
| Third attack of sequence | Visit 64, B2 | Visit 74, A1 |

*Read down each scenario column. Each successive author read the post in the preceding row. Each column shows one branch. Rows align positions on the paths without pairing individuals between scenarios.*

In scenario 902, A2 read the opening response at visit 8. A2 remained silent under individual blame, attacked B0 under group blame and later wrote the second ordinary reply on this path. A2 read B1’s post from visit 16 at the last visit when it was still available.

At visit 48, A1 read A3’s ordinary reply and attacked A3. B2 then attacked all of group A and A1 attacked all of group B. Those three attacks formed a late sequence. The three ordinary replies occupy the same positions in both scenarios, though the authors and targets differ (Section 9.4).

All four new seeds produced paths meeting the three criteria. Scenario 902 also reproduced the run of exactly three ordinary replies seen in scenario 446, the only such case in 4,096 pairs (0.024%). A second occurrence establishes that the pattern can recur under different draws. Its frequency and its response to rule changes are separate questions.

## 7  Which findings depend on the behavioral assumptions?

### 7.1  How readily can an attack follow an ordinary reply?

Readers in the model can attack after reading an ordinary reply. Setting that probability to zero closes the only route by which attacks can resume after an ordinary reply. The absence of restarts then follows by construction.

If attacks after ordinary replies remain possible but become less likely, do more bystanders still attack earlier under group blame than attack only under that opening? How often do attacks restart, and how often do they follow an unbroken chain? Table 11 compares four settings in the public pool. We transferred the probability removed from attack to ordinary replies, leaving silence unchanged. This comparison covers the whole pool. We did not re-estimate the frequency of the two selected fixed-network paths under these parameter changes.

**Table 11. First-attack timing and sequence origins as the probability of attacking after an ordinary reply varies in the public pool**

| Attack probability after ordinary reply | Earlier under group blame | Attacked only under group blame | Restart only under group blame | Continuing only under group blame |
|---|---:|---:|---:|---:|
| 12.5% | 135 | 81 | 327 | 102 |
| 5% | 102 | 112 | 161 | 109 |
| 2% | 78 | 131 | 78 | 114 |
| 1% | 65 | 147 | 43 | 114 |

*The two timing and participation columns use shared draws to pair 6,144 person–scenario records per row. The last two columns classify all 1,024 group-blame scenarios in each setting, omitting those with both origins or no sequence. These counts describe origins under one opening. Table 6 also identifies changes from no sequence to a sequence across openings.*

At a mean attack probability of 5% after reading an ordinary reply, more bystanders attacked only under group blame than attacked earlier under group blame. At 2% the corresponding counts were 131 and 78 person–scenario records. The net increase was 129 records, compared with 80 at baseline. Overall participation still rose even as the ordering of new and earlier participation reversed.

The origin ranking reversed between different values. At 5%, scenarios with only restarts still outnumbered those with only continuing chains under group blame. At 2% the counts were 78 and 114. Under individual blame the corresponding counts changed from 162 versus 105 to 79 versus 109.

The rankings reversed at different steps among the values tested. These results identify no common threshold. Even at 12.5%, restricting attention to early sequences ending at visits 9–40 in the public pool under group blame yielded only 103 restart-only scenarios versus 152 with only continuing chains. The observation windows differ in length, so these counts alone cannot establish a rise or decline over time.

### 7.2  Post content, visibility and how many bystanders have yet to join

A bystander who would also attack under individual blame counts once under each opening. An earlier post may still change whether others attack. Under individual blame, 5,085 of 6,144 person–scenario records in the baseline public pool already showed attacks, compared with 2,544 in the fixed network. Both the number yet to participate and opportunities to read differed.

Exploratory 20-person scenarios had 18 bystanders and 200 visits over ten rounds. We compared the same first 192 scenario numbers, giving 192 × 18 = 3,456 person–scenario records per setting. With three authors visible per reader, 1,183 records showed attacks under individual blame. Under group blame, six attacked earlier and 90 attacked only in that condition. With three same-group and five other-group authors visible, 3,066 attacked under individual blame, 50 attacked earlier under group blame and 14 attacked only under group blame. Wider visibility changed both baseline participation and the content available to readers. The reversal cannot be attributed solely to the number who had yet to join.

A further public-pool comparison changed three rules together. The mean attack probability after ordinary replies fell to 2%, only one quarter of intended within-group attacks were retained, and all attacks after the opening named individuals. Across 1,024 pairs, group blame yielded 155 more person–scenario records with attacks and three more scenarios with late sequences.

As planned, we used the first 512 of these pairs as a common reference and removed one restriction at a time. With all three restrictions, group blame produced eight more scenarios with only restarts than with only continuing chains (24 versus 16). Removing the restriction on within-group attacks raised those counts to 35 and 48, respectively, leaving 13 fewer with only restarts. Appendix Table C compares the same scenarios.

In this earlier comparison, an intercepted within-group attack became an ordinary reply. Restricting within-group attacks therefore also increases opportunities for ordinary replies to enter the set of readable posts. The changes cannot be attributed solely to stronger outgroup hostility.

## 8  Participation and late sequences under three rule changes

We now turn to the 8,192 new scenarios in Section 3.6. The first change blocks all within-group attacks and leaves the would-be attacker silent. The second fixes entry probability whenever a post is available. The third keeps ordinary replies visible but prevents readers from responding to them. In this section, ‘all three’ refers to these changes together.

### 8.1  Fewer late sequences, a wider gap between openings

Among 8,192 public-pool pairs, late sequences occurred in 3,630 scenarios under individual blame and 3,672 under group blame with the original rules. With all three changes, the counts fell to 895 and 1,018. The fall was larger under individual blame, 2,735 scenarios compared with 2,654 under group blame. The gap therefore widened from 42 to 123 scenarios, a change of 0.989 percentage points (approximate simultaneous 95% confidence interval 0.442 to 1.535).

**Table 12. Opening contrasts under each intervention**

| Setting | Rule | Difference in bystanders attacking the other group per dispute | Scenarios gained / lost | Incidence gap (percentage points) |
|---|---|---|---|---|
| Fixed | Original | +0.1537 [+0.1298, +0.1775] | 80 / 7 | +0.8911 [+0.5285, +1.2538] |
| Fixed | Block within-group attacks | +0.1594 [+0.1360, +0.1829] | 69 / 4 | +0.7935 [+0.4612, +1.1257] |
| Fixed | Fixed entry | +0.1589 [+0.1349, +0.1829] | 81 / 8 | +0.8911 [+0.5243, +1.2580] |
| Fixed | Read-only replies | +0.1526 [+0.1302, +0.1750] | 70 / 4 | +0.8057 [+0.4711, +1.1402] |
| Fixed | All three | +0.1788 [+0.1554, +0.2022] | 66 / 2 | +0.7812 [+0.4606, +1.1019] |
| Pool | Original | +0.0878 [+0.0693, +0.1063] | 49 / 7 | +0.5127 [+0.2212, +0.8042] |
| Pool | Block within-group attacks | +0.1570 [+0.1309, +0.1830] | 94 / 11 | +1.0132 [+0.6149, +1.4115] |
| Pool | Fixed entry | +0.0664 [+0.0514, +0.0815] | 29 / 6 | +0.2808 [+0.0501, +0.5114] |
| Pool | Read-only replies | +0.1624 [+0.1364, +0.1883] | 123 / 8 | +1.4038 [+0.9599, +1.8477] |
| Pool | All three | +0.2244 [+0.1944, +0.2543] | 141 / 18 | +1.5015 [+1.0122, +1.9907] |

*Each row covers 8,192 pairs. Differences subtract individual from group blame. Brackets give approximate simultaneous 95% confidence intervals. Gains and losses count scenarios with late sequences under group blame alone and individual blame alone, respectively.*

Across the five sets of rules in each environment, group blame increased both the mean number of bystanders attacking the other group and the incidence of late sequences. All 20 simultaneous intervals in Table 12 had lower bounds above zero. The comparisons shared the same scenarios and the same assumed response to being targeted, so they do not constitute 20 independent replications.

In the fixed network the counts fell from 1,318 and 1,391 to 282 and 346. Here the gap narrowed from 73 to 64 scenarios, a change of −0.110 percentage points. The interval from −0.546 to 0.326 percentage points is compatible with a narrower or a wider gap.

**Table 13. Changes in the opening contrast relative to the original rules**

| Setting | Change | Change in the gap in bystanders attacking the other group per dispute | Change in the incidence gap (percentage points) |
|---|---|---|---|
| Fixed | Block within-group attacks | +0.0057 [−0.0063, +0.0178] | −0.0977 [−0.3680, +0.1727] |
| Fixed | Fixed entry | +0.0052 [−0.0163, +0.0268] | 0.0000 [−0.4381, +0.4381] |
| Fixed | Read-only replies | −0.0011 [−0.0123, +0.0101] | −0.0854 [−0.3852, +0.2143] |
| Fixed | All three | +0.0251 [+0.0031, +0.0472] | −0.1099 [−0.5462, +0.3265] |
| Pool | Block within-group attacks | +0.0692 [+0.0497, +0.0887] | +0.5005 [+0.0972, +0.9038] |
| Pool | Fixed entry | −0.0214 [−0.0375, −0.0053] | −0.2319 [−0.5465, +0.0826] |
| Pool | Read-only replies | +0.0746 [+0.0542, +0.0950] | +0.8911 [+0.4222, +1.3600] |
| Pool | All three | +0.1366 [+0.1084, +0.1648] | +0.9888 [+0.4421, +1.5354] |

*Within each scenario we subtract the original opening contrast from the modified contrast. Negative values indicate attenuation. All 36 intervals in Tables 12 and 13 share one multiplicity adjustment.*

With all three changes, the mean difference in the number of bystanders attacking the other group rose from 0.154 to 0.179 per dispute in the fixed network and from 0.088 to 0.224 in the public pool. These increases of 0.025 and 0.137 bystanders per dispute both had simultaneous intervals above zero (Table 13). Thus, in the fixed network the participation gap widened even though the direction of change in the late sequence gap remained uncertain.

In the original validation batch, only the fixed network showed an increase in late sequence incidence that survived multiplicity adjustment. Under the original rules in the new batches, the opening contrasts for late sequences were positive in both environments, with both lower bounds above zero in Table 12. Sample size, seeds, the number of comparisons and interval construction all changed. These results do not imply that the original analysis should have detected the same differences or establish which network amplifies the effect more. By seed, all eight original-rule contrasts were positive in the fixed network, while seven were positive and one zero in the public pool. With all three changes, all eight were positive in each environment.

### 8.2  What replaces a blocked attack?

Under the original rules in the fixed network, person–scenario records with attacks on the other group rose from 16,143 to 17,402. Blocking within-group attacks and substituting silence reduced those totals to 11,705 and 13,011, leaving an opening contrast of 0.159 per scenario. In the public pool the contrast increased from 0.088 to 0.157.

What replaces an intercepted attack matters. In the public pool, substituting silence yielded a late sequence gap of 83 scenarios. Substituting ordinary replies yielded a gap of 29, below the original 42. Both rules eliminated within-group attacks but left different posts for later readers. The second rule is a supplementary comparison. The increase under the first should not be treated as a general consequence of blocking attacks within groups.

### 8.3  Does a fixed chance of entry also fix the total number of reads?

In the fixed network, fixing entry raised the number of scenarios with late sequences from 1,318 to 1,556 under individual blame and from 1,391 to 1,629 under group blame. Equal net increases of 238 left the gap at 73 scenarios. Yet the opening contrast changed in 120 scenarios, increasing in 60 and decreasing in 60. One scenario switched from a sequence under individual blame alone to one under group blame alone. Another switched in the opposite direction. The changes cancelled exactly in aggregate.

In the public pool the gap in the number of bystanders attacking the other group narrowed by 0.021 per dispute, with a simultaneous interval excluding zero. Under fixed entry, 29 scenarios had late sequences only under group blame and six only under individual blame. The net gain of 23 corresponds to a difference of 0.281 percentage points. Only these 35 scenarios contributed a nonzero opening contrast, warranting particular caution with the normal approximation. One of the eight batches showed a net loss of one scenario.

Compared with the net gain of 42 under the original rules, the estimated gap narrowed by 0.232 percentage points. For this comparison, the relevant count is the 62 scenarios in which the opening contrast changed across rules. The simultaneous interval for the change ran from −0.546 to 0.083 percentage points, leaving its direction uncertain.

In the first round of the public pool, bystanders could read both opening posts and any posts left by earlier visitors. With two to seven eligible posts, the original probability of entering the dispute ranged from 66.7% to 87.5%. Fixing it at 80.25% raised the chance of entry with two to four posts and lowered it with five to seven.

Raising a fixed entry probability from 50% to 75% increased the late sequence gap from 55 to 103 scenarios in the fixed network and reduced it from 48 to 33 in the public pool. Fixed entry removes the direct effect of an additional post on entry once one is available. Entry still requires an available post, and the total number of reads can still change.

### 8.4  An ordinary reply can sustain conversation or displace another post

**Table 14. Late sequence incidence under different display and response rules for ordinary replies**

| Setting | Ordinary replies | Individual blame | Group blame | Gap (percentage points) | Attack reads per dispute under group blame |
|---|---|---|---|---|---|
| Fixed | Hide replies | 9.23% | 10.23% | +1.001 | 7.33 |
| Fixed | Read-only replies | 6.70% | 7.51% | +0.806 | 6.15 |
| Fixed | Conversation only | 5.03% | 5.64% | +0.610 | 5.69 |
| Fixed | Original | 16.09% | 16.98% | +0.891 | 8.22 |
| Fixed | One-visit lifetime | 9.25% | 10.27% | +1.013 | 7.29 |
| Pool | Hide replies | 52.83% | 55.22% | +2.393 | 30.59 |
| Pool | Read-only replies | 23.62% | 25.02% | +1.404 | 16.10 |
| Pool | Conversation only | 10.03% | 10.63% | +0.598 | 10.98 |
| Pool | Original | 44.31% | 44.82% | +0.513 | 21.16 |
| Pool | One-visit lifetime | 50.54% | 52.91% | +2.368 | 29.08 |

*The final column averages attack reads by all six bystanders per scenario, including repeats, across 8,192 scenarios. Both rates include all openings. Contrasts outside Tables 12 and 13 are descriptive.*

Compare hidden and read-only replies first. Neither permits a response. Under group blame in the public pool, making these replies visible reduced mean attack reads per dispute from 30.59 to 16.10 and late sequence incidence from 55.22% to 25.02%. When an ordinary reply ranks first, a visitor loses the chance to read an attack at that visit. The estimates also include subsequent changes in what gets posted.

Restoring the original response rules raised late sequence incidence under group blame in the pool to 44.82%. The increase was larger under individual blame, 20.69 percentage points compared with 19.80 under group blame. The gap therefore narrowed. Changing only how long ordinary replies remained visible produced opposite patterns across settings. Shortening availability from 16 visits to one reduced incidence under group blame from 16.98% to 10.27% in the fixed network but raised it from 44.82% to 52.91% in the pool. The outcome records whether a sequence occurred in the specified window. The duration of the dispute remains unknown.

When readers could continue an ordinary conversation but could not attack after reading an ordinary reply, 871 public-pool scenarios under group blame still had late sequences. All traced back to early attacks. The read-only, hidden and conversation-only conditions rule out restarts by construction. How often a continuing chain occurs and how the openings differ still depend on the full exchange. The model cannot distinguish the effects of conciliatory, supportive and off-topic replies.

### 8.5  Different paths to the same three attacks

Under group blame in scenario 446, hiding all ordinary replies increased bystander attacks from 8 to 13 and late sequences from one to three. One sequence contained the same three attacks as in Figure 1. B2 attacked group A at visit 46, A3 attacked B2 at visit 49, and B2 attacked group A again at visit 64.

At visit 46, B2 still read the post A3 had written at visit 35. What had been an ordinary reply was now an attack on group B. Further back along this path, A2 attacked B0 at visit 7, B3 attacked A2 at visit 22 and B1 attacked all of group B at visit 27. A3 read that last attack. The three ordinary replies in Figure 1 were absent from this path. Shared draws let us compare corresponding visits, but the posts available to readers had changed. The draws did not guarantee that the three attacks would recur.

Blocking within-group attacks alone preserved the three ordinary replies and the subsequent sequence in scenario 446. With read-only replies, just two bystander posts remained under group blame and there was no late sequence. Fixed entry changed what A2 read at visit 7. A2 missed the opening response, both openings produced 17 bystander posts and neither produced a late sequence.

In scenario 902 the sequence began when A1 attacked A3, a fellow group member, at visit 48. Blocking within-group attacks rules out that sequence by definition. Inspection of the entire dispute shows that no other branch produced a late sequence either. Fixed entry, read-only replies and hidden replies each separately left the dispute without a late sequence. Both examples were selected from earlier results. Each change applied throughout the dispute, leaving open what removing a single reply would do.

### 8.6  What changes under stricter criteria?

**Table 15. Scenario counts by authorship, target and exposure to blame**

| Setting | Rule | Alternating groups | All attacks outward | Outward and three authors | Three targeted authors |
|---|---|---|---|---|---|
| Fixed | Original | 1,318 → 1,391 | 1,107 → 1,171 | 741 → 785 | 100 → 107 |
| Fixed | All three | 282 → 346 | 282 → 346 | 211 → 255 | 57 → 69 |
| Pool | Original | 3,630 → 3,672 | 2,588 → 2,626 | 2,007 → 2,030 | 201 → 203 |
| Pool | All three | 895 → 1,018 | 895 → 1,018 | 784 → 887 | 213 → 243 |

*Arrows run from individual to group blame. Each column counts a scenario at most once. In the last column three distinct authors each read an attack targeting them or their group. The targeting rule then implies that all three attacks are directed outward and the second targets the first author’s entire group. Every scenario in the last column therefore also appears in the preceding column.*

First compare openings. In the original fixed-network validation batch exactly the same 20 scenarios met the strict criterion under both openings. In the new sample with the original rules, switching to group blame yielded eight gains and one loss in the fixed network, four gains and two losses in the public pool. With all three changes the pool gained 34 and lost four. The original zero difference does not hold across samples.

Now hold the opening fixed and compare rules. In the pool the three changes together reduced the number of scenarios with alternating authorship by more than 2,000 under each opening. Yet strict counts rose from 201 to 213 under individual blame and from 203 to 243 under group blame.

Matching scenarios by seed and scenario number revealed substantial turnover. Under individual blame, 29 of the original 201 scenarios still qualified, 172 ceased to qualify and 184 newly qualified. Under group blame, 31 of 203 still qualified, 172 ceased to qualify and 212 newly qualified. Even when a scenario qualified under both sets of rules, the sequences themselves could differ. Strict outcomes fell outside the 36 primary comparisons and are descriptive.

### 8.7  Earlier attacks and sample selection in the new data

Counting all attackers as in the original study, the public pool under the original rules yielded 995 person–scenario records with earlier attacks under group blame, 605 with attacks only under group blame and 13 with attacks only under individual blame. With all three changes these counts were 219, 1,989 and 151. Subtracting losses from gains gives the net increases of 592 and 1,838 records in Table D.

In the fixed network under the original rules, 38 of the 80 scenarios that gained a late sequence had no bystander posts under individual blame. Requiring a bystander post under both openings would exclude all 38 pairs. Table 16 compares the two filters in the new sample and the original validation batch from Section 5.

**Table 16. Late sequence incidence in the fixed network after selection on bystander posting**

| Sample | Inclusion rule | Individual blame | Group blame | Difference (percentage points) |
|---|---|---|---|---|
| Original | All openings | 166/1,024 | 181/1,024 | +1.465 |
| Original | Filter separately | 166/811 | 181/839 | +1.105 |
| Original | Posts under both | 166/811 | 174/811 | +0.986 |
| New | All openings | 1,318/8,192 | 1,391/8,192 | +0.891 |
| New | Filter separately | 1,318/6,700 | 1,391/6,897 | +0.497 |
| New | Posts under both | 1,318/6,700 | 1,353/6,700 | +0.522 |

*Both samples use the original rules. Numerators count scenarios with late sequences and denominators count retained scenarios. Separate filtering retains disputes with at least one bystander post within each opening. Differences subtract individual from group blame.*

## 9  Discussion

### 9.1  How participation and late sequences respond to rule changes

In both settings the additional number of bystanders attacking the other group under group blame was larger after the three changes than under the original rules. The corresponding pattern for late sequences was less uniform. In the fixed network the estimated shift in the gap remained compatible with either a widening or a narrowing.

In the public pool the three changes sharply reduced late sequence incidence under both, with a larger fall under individual blame. The increment associated with widening blame therefore grew. Looking only at disputes that opened with group blame would miss that contrast. Looking only at authors’ groups would obscure another change. Under both openings, more scenarios included a sequence in which three different authors had each been targeted.

What replaces a blocked attack matters for later readers. In the public pool the two openings differed by 83 scenarios with a late sequence when a blocked attack gave way to silence, but by 29 when it became an ordinary reply. Even when visitors could not respond to ordinary replies, showing them and hiding them produced different results. The comparisons change both the immediate choice and later reading opportunities. They cannot apportion the effect between the two.

Does an immediate attack by a newly targeted reader add an attacker over the whole dispute? In the original public pool, 98 of the 128 person–scenario records with a switch from silence to attack on reading the opening reply showed an earlier first attack. In the fixed network only 28 of 95 did. The remaining 67 never attacked under individual blame. Even for these immediate reactions, what readers encounter later under the alternative opening matters for interpreting their response.

Late sequences pose a similar problem. Tracing what each author read identifies who continued the exchange and whether ordinary replies intervened. Deciding whether the dispute gained a sequence also requires knowing what would have happened under the alternative opening. In the original fixed network, 54 of 63 scenarios with chains reaching back to early attacks had a sequence under the other opening too. Conversely, six of the 15 gains could not be traced back to early attacks through consecutive attacks. Even a complete reading history under one opening leaves the other outcome unobserved.

Both original outcomes come from the same opening contrast. Of 73 fixed-network scenarios that gained attackers, 58 showed no change in whether a sequence occurred. This design cannot attribute the difference in sequences to additional attackers or establish that a particular ordinary reply was indispensable. Removing a reply would also change the chances of reading other posts. Estimating its independent effect would require varying its visibility while holding the opening fixed and specifying how the freed reading opportunity would be allocated.

### 9.2  Why retain disputes that draw no replies?

Restricting a study of language change to branches with replies can suit the question. For the effect of an opening on late sequence incidence, however, the opening itself may affect whether anyone replies. Conditioning on that response can change which scenarios enter the two groups (Montgomery et al., 2018).

In Table 16 the filters differ over disputes with bystander posts only under group blame. Separate filtering adds these disputes to the group-blame side alone. In the original batch their late sequence rate (7/28) exceeded the rate in disputes with posts under both openings (174/811), so separate filtering gave the larger gap. In the new sample the first rate (38/197) fell slightly below the second (1,353/6,700), reversing the ranking. Both filters gave smaller gaps than retaining all openings in both samples. Which filter gives the larger gap depends on how often late sequences occur in the additional disputes.

We can stratify jointly by posting under the two openings because the model generates two records for every dispute. In an observed dispute that attracted replies, researchers generally cannot tell whether the alternative opening would have elicited any.

Posts alone also miss some targets. In the original baseline public pool we checked each bystander’s reading history from the opening through the visit of their first post, or through the end for those who never posted. Under individual and group blame, respectively, 461 and 1,224 person–scenario records included at least one reading of an attack on the reader or their group during that period. Of those, four and 18 remained silent throughout.

If the target population covers all such openings, eligibility should be determinable when the opening response occurs. Researchers can also sample retrospectively from complete archives, provided they can recover the openings that later drew no replies. Even the correct denominator still requires a credible comparison design to estimate the effect of widening blame.

### 9.3  Can aggregate counts identify who acted earlier and who joined?

Consider three bystanders and three periods, early, middle and late. Table 17 is a constructed example. We hold first-attack times under group blame fixed and match people to times under individual blame in two ways.

**Table 17. Identical cumulative counts can correspond to different individual histories**

| Bystander | Group blame | Individual blame, pairing one | Individual blame, pairing two |
|---|---|---|---|
| Alex | Early | Middle | No attack in window |
| Blair | Middle | Late | Middle |
| Casey | Late | No attack in window | Late |
| Cumulative attackers at each period end | 1, 2, 3 | 0, 1, 2 | 0, 1, 2 |

In the first pairing Alex and Blair act earlier and Casey joins. In the second Alex joins and neither Blair nor Casey acts earlier. The cumulative curves in each condition are identical under the two pairings, yet the answer to whether earlier attackers outnumber new attackers reverses.

The issue lies in matching people across conditions. Marginal distributions generally do not uniquely determine the joint distribution (Lu et al., 2018). In a randomized study a person ordinarily experiences one opening. Our simulation permits individual comparisons because we chose a particular way of sharing random draws. Assigning the same action draw even when someone reads different content under the two openings is itself a modeling assumption.

The same limitation applies to sequences by scenario. Totals of 166 and 181 identify a net increase of 15. Those totals alone are compatible with some scenarios gaining a sequence while others lose one. Paired records establish that there were no losses in the original validation batch. They also reveal the four losses in the last additional batch.

### 9.4  Cross-group exchanges, being targeted and motives for retaliation

In scenario 902, A1 first attacked A3, a fellow group member. B2 read the attack, which did not target B2, then blamed all of group A. The authors alternated A–B–A even though the first attack occurred within a group. In scenario 324 the three authors were distinct and none was targeted by the post they read. We must check the author’s group, the target of the attack and whether the reader was targeted separately.

The strict criterion also constrains the targets. Consider three distinct authors from groups A, B and A. The second author, from B, must be targeted by the first attack. That attack must therefore cross group lines. If the second author singled out the first, another member of A would not be targeted. The second attack must thus target all of A. The third can target only the second author or group B. The criterion jointly constrains the number of authors, the direction and scope of attacks, and who was targeted.

In the original fixed-network validation batch, the same scenarios qualified under both openings by the strict criterion. This finding establishes neither equivalence of the openings nor the absence of effects of being targeted on other behavior. Even when all three readers are targeted, reading and posting records alone cannot establish their motives for responding.

### 9.5  Scope of inference

All three changes preserved the assumption that a reader targeted individually or as a group member becomes more likely to attack at that visit. Visibility ties remain fixed throughout a dispute in the two main settings, the fixed network and the public pool. Bystanders cannot block others or leave, and the platform never hides a post because its accusation is broad. If widening blame also drives readers away or reduces visibility, the assumed response to being targeted would operate alongside reduced exposure. These results cannot determine the direction of their combined effect.

“Late” refers to the final attack falling within a particular window of visits. Observation ends at visit 80, when readable posts may still invite further replies. Confidence intervals describe simulation sampling variability under the specified model. They cannot estimate how long disputes last on real platforms or turn differences in model probabilities into effects of real interventions.

## 10  Conclusion

In this eight-person model, bystanders are more likely to attack immediately after reading an attack directed at them or their group. Under that assumption, widening blame increased both the mean number of bystanders attacking the other group and the incidence of late sequences with alternating authorship in both settings. These differences persisted when we blocked within-group attacks, fixed entry given available posts and made ordinary replies read-only, separately and together.

Together the three changes widened the gap in the number of bystanders attacking the other group in both environments. Late sequences responded differently. In the public pool their incidence fell under both openings, but more under individual blame, widening the gap by 0.989 percentage points. In the fixed network the estimated gap narrowed by 0.110 percentage points. The approximate simultaneous 95% interval for the change ranged from −0.546 to 0.326 percentage points, leaving room for change in either direction.

A reading path tells us what each author saw before attacking. Identifying a sequence gained under one opening requires a comparison across openings that retains disputes in which no bystander spoke. Establishing whether each author was targeted requires checking the objects of the attacks. Even with both records, we cannot infer retaliatory motives or predict the net effect of changing how a real platform displays posts.

## Materials, contributions and review status

Cody formulated the research question, designed and refined the workflow, contributed to model design, determined the scope, redirected the experiments, reviewed existing code, calculations and literature, and approved the Chinese v1.0 manuscript. AI assisted with literature organization, model and software implementation, simulations, statistical checks, figures, writing and cross-checking, including the original four additional batches. Cody requested the present tests. AI carried out the detailed design, implementation, runs, calculations and bilingual revision for v1.1. Cody approved this version for release and takes responsibility for the paper. It has not undergone human peer review.

All materials are synthetic. The original version reported no external funding or conflicts of interest. Model documentation draws on Grimm et al. (2020). The [public v1.0 archive](https://github.com/SjackQ3plus7/public-blame-and-bystanders/tree/v1.0) retains the original paper, evidence and licenses. The new protocol, trajectories, tables and code accompany this revision.

## References

- Agarwal, N., & Falade, T. C. (2026). Context-dependent toxicity propagation in online discourse: A generational analysis framework for characterizing conversation dynamics in Reddit. *Journal of Social Computing, 7*(3), 269–296. [DOI](https://doi.org/10.23919/JSC.2026.0017)
- Bakshy, E., Rosenn, I., Marlow, C., & Adamic, L. (2012). The role of social networks in information diffusion. *Proceedings of the 21st International Conference on World Wide Web*, 519–528. [DOI](https://doi.org/10.1145/2187836.2187907)
- Cheng, J., Bernstein, M., Danescu-Niculescu-Mizil, C., & Leskovec, J. (2017). Anyone can become a troll: Causes of trolling behavior in online discussions. *Proceedings of the 2017 ACM Conference on Computer Supported Cooperative Work and Social Computing*, 1217–1230. [DOI](https://doi.org/10.1145/2998181.2998213)
- Fehl, K., Sommerfeld, R. D., Semmann, D., Krambeck, H.-J., & Milinski, M. (2012). I dare you to punish me—Vendettas in games of cooperation. *PLOS ONE, 7*(9), e45093. [DOI](https://doi.org/10.1371/journal.pone.0045093)
- Frangakis, C. E., & Rubin, D. B. (2002). Principal stratification in causal inference. *Biometrics, 58*(1), 21–29. [DOI](https://doi.org/10.1111/j.0006-341X.2002.00021.x)
- Grimm, V., Railsback, S. F., Vincenot, C. E., Berger, U., Gallagher, C., DeAngelis, D. L., Edmonds, B., Ge, J., Giske, J., Groeneveld, J., Johnston, A. S. A., Milles, A., Nabe-Nielsen, J., Polhill, J. G., Radchuk, V., Rohwäder, M.-S., Stillman, R. A., Thiele, J. C., & Ayllón, D. (2020). The ODD protocol for describing agent-based and other simulation models: A second update to improve clarity, replication, and structural realism. *Journal of Artificial Societies and Social Simulation, 23*(2), 7. [DOI](https://doi.org/10.18564/jasss.4259)
- Kumar, S., Hamilton, W. L., Leskovec, J., & Jurafsky, D. (2018). Community interaction and conflict on the web. *Proceedings of the 2018 World Wide Web Conference*, 933–943. [DOI](https://doi.org/10.1145/3178876.3186141)
- Libai, B., Muller, E., & Peres, R. (2013). Decomposing the value of word-of-mouth seeding programs: Acceleration versus expansion. *Journal of Marketing Research, 50*(2), 161–176. [DOI](https://doi.org/10.1509/jmr.11.0305)
- Lickel, B., Miller, N., Stenstrom, D. M., Denson, T. F., & Schmader, T. (2006). Vicarious retribution: The role of collective blame in intergroup aggression. *Personality and Social Psychology Review, 10*(4), 372–390. [DOI](https://doi.org/10.1207/s15327957pspr1004_6)
- Lin, W., Chen, J., Chen, S., Sun, Y., & Liu, Z. (2026). Modeling hate speech diffusion in polarized networks: A dual-perspective framework of intra-group and inter-group interactions. *Socio-Economic Planning Sciences, 107*, 102642. [DOI](https://doi.org/10.1016/j.seps.2026.102642)
- Lu, J., Ding, P., & Dasgupta, T. (2018). Treatment effects on ordinal outcomes: Causal estimands and sharp bounds. *Journal of Educational and Behavioral Statistics, 43*(5), 540–567. [DOI](https://doi.org/10.3102/1076998618776435)
- Montgomery, J. M., Nyhan, B., & Torres, M. (2018). How conditioning on posttreatment variables can ruin your experiment and what to do about it. *American Journal of Political Science, 62*(3), 760–775. [DOI](https://doi.org/10.1111/ajps.12357)
- Nawata, K., & Yamaguchi, H. (2011). The escalation of personal altercations into intergroup conflict: Initiating intergroup vicarious retribution in an ad hoc laboratory experiment group. *The Japanese Journal of Experimental Social Psychology, 51*(1), 52–63. [DOI](https://doi.org/10.2130/jjesp.51.52)
- Yu, X., Blanco, E., & Hong, L. (2024). Hate cannot drive out hate: Forecasting conversation incivility following replies to hate speech. *Proceedings of the International AAAI Conference on Web and Social Media, 18*(1), 1740–1752. [DOI](https://doi.org/10.1609/icwsm.v18i1.31422)

## Appendix. Primary comparisons and supplementary analyses

Each row of Tables A and B uses 1,024 pairs from the original validation seed 7294311. All rows except the fixed network use the public pool. The three joint changes in these tables reduce the mean probability of attacking after an ordinary reply to 2%, retain one quarter of within-group attacks and restrict subsequent attacks to named individuals. Arrows run from individual to group blame.

**Table A. Change in the number of bystanders who attacked**

| Setting | Total attackers across scenarios | Scenarios gaining | Scenarios losing | Mean gain per scenario | Approx. simultaneous 95% CI |
|---|---:|---:|---:|---:|---:|
| Baseline public pool | 5,085 → 5,165 | 35 | 1 | 0.078 | 0.026 to 0.130 |
| 1% attack after ordinary reply | 3,143 → 3,287 | 79 | 2 | 0.141 | 0.083 to 0.198 |
| 2% attack after ordinary reply | 3,465 → 3,594 | 74 | 1 | 0.126 | 0.073 to 0.179 |
| 5% attack after ordinary reply | 4,141 → 4,252 | 60 | 1 | 0.108 | 0.055 to 0.162 |
| Retain ¼ of within-group attacks | 4,055 → 4,155 | 59 | 4 | 0.098 | 0.048 to 0.147 |
| Subsequent attacks name individuals | 5,010 → 5,091 | 38 | 1 | 0.079 | 0.028 to 0.130 |
| Three joint changes | 1,995 → 2,150 | 101 | 3 | 0.151 | 0.099 to 0.204 |
| Halve base attack rate after attacks | 4,176 → 4,269 | 52 | 0 | 0.091 | 0.043 to 0.139 |
| Fixed network | 2,544 → 2,741 | 73 | 0 | 0.192 | 0.114 to 0.271 |

*Gains and losses compare distinct attackers within each pair. The standard error is the sample standard deviation of paired differences divided by the square root of 1,024. Approximate simultaneous intervals use the mean difference plus or minus 2.9913 standard errors. The critical value is the 1 − 0.05/36 quantile of the standard normal distribution.*

**Table B. Scenarios with late sequences and differences in incidence**

| Setting | Scenarios with sequences | Group only | Individual only | Gain (pp) | Conservative simultaneous 95% CI | Adjusted p |
|---|---:|---:|---:|---:|---:|---:|
| Baseline public pool | 433 → 440 | 7 | 0 | 0.684 | −0.572 to 1.957 | 0.28125 |
| 1% attack after ordinary reply | 153 → 158 | 5 | 0 | 0.488 | −0.878 to 1.647 | 1.00000 |
| 2% attack after ordinary reply | 189 → 193 | 4 | 0 | 0.391 | −1.002 to 1.484 | 1.00000 |
| 5% attack after ordinary reply | 272 → 276 | 4 | 0 | 0.391 | −1.002 to 1.484 | 1.00000 |
| Retain ¼ of within-group attacks | 287 → 295 | 8 | 0 | 0.781 | −0.409 to 2.107 | 0.14063 |
| Subsequent attacks name individuals | 401 → 407 | 6 | 0 | 0.586 | −0.730 to 1.804 | 0.56250 |
| Three joint changes | 72 → 75 | 3 | 0 | 0.293 | −1.081 to 1.314 | 1.00000 |
| Halve base attack rate after attacks | 136 → 142 | 6 | 0 | 0.586 | −0.730 to 1.804 | 0.56250 |
| Fixed network | 166 → 181 | 15 | 0 | 1.465 | 0.127 to 3.090 | 0.00110 |

*Differences and intervals are in percentage points. Pairs with a sequence under only one opening are discordant. For the two-sided exact test, take the number of discordant pairs as the number of trials, assume equally likely directions and double the cumulative binomial probability up to and including the smaller directional count. Multiply by 18 for multiplicity and cap at 1.*

We construct intervals from two proportions. The first is the proportion of all pairs that are discordant. The second is the share of discordant pairs with a sequence only under group blame. Writing the two proportions as *d* and *q*, respectively, the risk difference is *d* × (2*q* − 1). We construct two-sided Clopper–Pearson exact intervals for each proportion at error rate 0.05/36, then take the minimum and maximum across the four endpoint combinations. With no discordant pairs we use 0 to 1 for the second interval. Because attacker-count intervals use a normal approximation, coverage for the full family remains approximate.

### Supplementary analyses of earlier attacks and sequence origins

**Table C. All original validation settings and local comparisons**

| Setting | Pairs | Earlier under group blame | Attacked only under group blame | Origins under individual blame | Origins under group blame |
|---|---:|---:|---:|---:|---:|
| Baseline public pool | 1,024 | 135 | 81 | 325 / 99 / 9 | 327 / 102 / 11 |
| 1% attack after ordinary reply | 1,024 | 65 | 147 | 43 / 109 / 1 | 43 / 114 / 1 |
| 2% attack after ordinary reply | 1,024 | 78 | 131 | 79 / 109 / 1 | 78 / 114 / 1 |
| 5% attack after ordinary reply | 1,024 | 102 | 112 | 162 / 105 / 5 | 161 / 109 / 6 |
| Retain ¼ of within-group attacks | 1,024 | 113 | 107 | 255 / 29 / 3 | 259 / 31 / 5 |
| Subsequent attacks name individuals | 1,024 | 128 | 82 | 311 / 81 / 9 | 313 / 83 / 11 |
| Three joint changes | 1,024 | 41 | 165 | 44 / 26 / 2 | 43 / 30 / 2 |
| Halve base attack rate after attacks | 1,024 | 102 | 94 | 129 / 7 / 0 | 133 / 9 / 0 |
| Fixed network | 1,024 | 38 | 197 | 113 / 50 / 3 | 118 / 59 / 4 |
| Expandable reply tree | 256 | 7 | 18 | 3 / 10 / 0 | 3 / 9 / 0 |
| No attack after ordinary reply | 80 | 4 | 14 | 0 / 6 / 0 | 0 / 6 / 0 |
| No target adjustment | 80 | 0 | 0 | 24 / 5 / 0 | 24 / 5 / 0 |
| Half target adjustment | 256 | 17 | 2 | 75 / 16 / 4 | 75 / 16 / 4 |
| Fixed individual profiles | 256 | 36 | 29 | 76 / 20 / 3 | 78 / 21 / 3 |
| Shift from ordinary reply to attack | 256 | 41 | 15 | 87 / 19 / 7 | 87 / 19 / 7 |
| 20 people, public pool | 192 | 49 | 11 | 113 / 20 / 27 | 111 / 20 / 28 |
| 20 people, three visible authors | 192 | 6 | 90 | 63 / 7 / 5 | 66 / 9 / 5 |
| 20 people, eight visible authors | 192 | 50 | 14 | 110 / 8 / 42 | 108 / 8 / 44 |
| Joint changes, first 512 pairs (reference) | 512 | 17 | 82 | 24 / 14 / 0 | 24 / 16 / 0 |
| Restore subsequent group blame | 512 | 18 | 84 | 26 / 15 / 0 | 26 / 17 / 0 |
| Lift within-group restriction | 512 | 32 | 67 | 34 / 45 / 0 | 35 / 48 / 0 |
| Restore attack rate after ordinary reply | 512 | 45 | 57 | 128 / 13 / 1 | 130 / 15 / 1 |

*Columns three and four count person–scenario records. Column three includes only people who attacked under both openings and acted earlier under group blame. The last two columns count scenarios with restarts only, continuing chains only and both, in that order. Subtract their sum from the row’s pair count to recover scenarios with no sequence. The local reference uses the first 512 of the original 1,024 pairs and adds no observations to the total.*

At baseline, after an ordinary reply the two profiles give probabilities of silence, ordinary reply and attack of (65%, 30%, 5%) and (25%, 55%, 20%). After an attack that does not target the reader, they are (55%, 30%, 15%) and (15%, 25%, 60%). A single uniform draw selects an action from intervals in that order. When targeted, the reader switches the last 15 percentage points of the silence interval to attack. Reductions in attack probability after ordinary replies scale both profiles proportionally and transfer the difference to ordinary replies. Halving baseline attack probability after an attack likewise transfers the difference to ordinary replies and leaves the adjustment for being targeted unchanged.

In the expandable reply tree, nodes with children expand with probability 80%. A post is eligible only if every level along its path expands. The dispute and unrelated content each have one entry point. Expired ancestors may retain their structural position. The 20-person settings keep ten rounds with 20 visits each. Opening posts last through visit 20, bystander posts last 40 visits and late sequences end during visits 101–200.

Halving the target adjustment transfers 7.5 percentage points from silence to attack. Drawing the adjustment from ordinary replies instead transfers 15 percentage points. With fixed individual profiles, each person retains the profile drawn in round one. The last three rows undo one joint change at a time and must be compared with the first 512 pairs under the joint changes. We undertook this local analysis after the difference between two counts changed from +54 in the baseline pool to −124 under the joint changes. Both count person–scenario records. We subtracted the number with attacks only under group blame from the number with earlier first attacks under group blame.

### New batches across all conditions

**Table D. Net differences for every condition in the new batches**

| Rule | Network, all attackers | Network, attacking the other group | Network, late sequences | Network, strict sequences | Pool, all attackers | Pool, attacking the other group | Pool, late sequences | Pool, strict sequences |
|---|---|---|---|---|---|---|---|---|
| Original | 1298 | 1259 | 73 | 7 | 592 | 719 | 42 | 2 |
| Block within-group attacks | 1306 | 1306 | 65 | 8 | 1286 | 1286 | 83 | 11 |
| Fixed entry | 1287 | 1302 | 73 | 7 | 408 | 544 | 23 | 0 |
| Read-only replies | 1318 | 1250 | 66 | 9 | 1373 | 1330 | 115 | 16 |
| All three | 1465 | 1465 | 64 | 12 | 1838 | 1838 | 123 | 30 |
| Replace within-group attacks with ordinary replies | 1242 | 1242 | 55 | 7 | 824 | 824 | 29 | 1 |
| 50% entry | 1148 | 1116 | 55 | 3 | 893 | 856 | 48 | 2 |
| 75% entry | 1258 | 1312 | 103 | 15 | 485 | 600 | 33 | 1 |
| Hide replies | 1423 | 1355 | 82 | 11 | 1487 | 1492 | 196 | 29 |
| Conversation only | 1269 | 1205 | 50 | 6 | 1288 | 1235 | 49 | 2 |
| One-visit lifetime | 1422 | 1348 | 83 | 11 | 1490 | 1488 | 194 | 23 |
| Block within-group attacks + fixed entry | 1501 | 1501 | 88 | 10 | 1059 | 1059 | 68 | 5 |
| Block within-group attacks + read-only replies | 1248 | 1248 | 49 | 8 | 1711 | 1711 | 86 | 21 |
| Fixed entry + read-only replies | 1397 | 1367 | 70 | 12 | 1337 | 1281 | 108 | 15 |

*Entries are group-blame totals minus individual-blame totals over 8,192 pairs. The first two columns for each setting count person–scenario records with any attack and with at least one attack on the other group. The next two count scenarios meeting the late and strict sequence criteria.*

Fixed entry uses the calibrated probability for each setting unless specified. In combinations, blocking an attack replaces it with silence. Reading a read-only reply ends the visit without a post. The companion tables give totals under each opening, seed-specific results and intervals.

**Supplementary comparison across environments.** The joint rule change widened the late sequence gap by 1.099 percentage points more in the public pool than in the fixed network. A conservative approximate range of 0.116 to 2.082 percentage points follows from the simultaneous intervals in Table 13. We paired the pool’s lower bound with the network’s upper bound and vice versa. This post hoc comparison incorporates the separately calibrated entry probabilities and cannot isolate the contribution of network structure.
