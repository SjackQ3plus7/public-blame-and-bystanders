# How Does a Public Dispute Change When a Reply Blames an Entire Group?

**A paired simulation study of bystander participation and cross-group attack sequences**

Cody · Working paper v1.0 · 29 December 2026 · AI-assisted translation of the author-approved Chinese original · No human peer review

## Abstract

When someone responds to a public accusation by blaming the accuser’s entire group, do more bystanders join the attacks? Once the two original speakers stop posting, are attacks by bystanders from alternating groups also more likely to reach the second half of the exchange?

We simulated each dispute twice, changing only the scope of blame in the first response. We held visibility ties, the order of visits by the eight participants and the underlying random draws constant. The model assumes that readers are more likely to attack on a visit if they actually read an attack on themselves or their group. We counted how many of the six bystanders attacked. We also checked for three attacks posted after the opening posts expired, linked by what the authors read, alternating between groups and ending in the second half of the exchange.

We simulated 1,024 pairs of scenarios in each of nine settings. Group blame increased the mean number of bystanders who attacked by 0.078 to 0.192 per dispute. The approximate simultaneous 95% confidence intervals for all nine mean differences lay above zero. In the baseline setting where anyone could read anyone else’s posts, we found 128 person–scenario pairs in which a bystander read the opening response on the same visit under both conditions, remained silent under individual blame and attacked under group blame. In 98 of these pairs the bystander would have attacked later under individual blame. In the other 30 the bystander attacked only under group blame.

Only in the fixed network did the increase in the incidence of late cross-group sequences survive adjustment for multiple comparisons. Incidence rose from 166/1,024 to 181/1,024, a difference of 1.465 percentage points (simultaneous 95% confidence interval, 0.127 to 3.090 percentage points). When we required three distinct authors who had each read an attack on themselves or their group, the same 20 scenarios qualified under both openings.

Of the 15 fixed-network scenarios that gained a late sequence, six led back to an ordinary reply on every branch traced through consecutive attacks. In five of those six, no bystander posted under individual blame. Conversely, of 63 scenarios in which an unbroken chain of attacks reached an early bystander attack under group blame, 54 already had a late sequence under individual blame. After this exploratory finding we specified criteria and simulated 4,096 further pairs with different seeds. In 11 pairs no bystander posted under individual blame, all late sequences under group blame began anew after an ordinary reply, and at least one path led back to a bystander who switched from silence to attack on reading the opening response.

Participation changed in the same direction in all nine settings. Evidence for late sequences depended on the setting and the definition. Tracing consecutive attacks alone cannot tell us whether changing the opening changed the outcome of the dispute. Estimating the difference across all openings also requires retaining disputes in which no bystander replied.

**Keywords**  Public blame, intergroup conflict, bystander participation, observed reading, paired simulation

## 1  Introduction

In a public discussion, A accuses B of shirking responsibility. B could reply, “You’re the one shirking responsibility.” Or B could say, “Everyone in your group shirks responsibility.”

A fellow member of A’s group starts out as a bystander. On reading the second response, that person becomes a target too. Suppose a bystander is more likely to attack when targeted. Widening the accusation could then provoke an immediate attack. Would the difference last through the entire dispute?

Even if B had singled out A, the same bystander might have attacked a few rounds later. An immediate attack would change when the bystander first attacked, yet leave the final number of attackers unchanged. The earlier post would also enter other readers’ feeds. One person might see an attack that would never have been written. Another might miss a post they would otherwise have read.

How much of the initial difference persists once A and B stop posting and their posts expire? Even if later authors attack in succession along a single reply path, a different opening might have produced another sequence of attacks. Conversely, an exchange that appears to have settled into ordinary conversation might never have started under the other opening.

We examine two consequences of a public response for bystanders. First, does widening blame from one person to the entire group increase the number of bystanders who attack over the course of the dispute? Second, once the original speakers stop posting and the opening posts expire, do consecutive attacks by alternating groups of bystanders more often reach the second half?

Even disputes in which bystanders never speak matter for both questions. In scenario 446, selected after inspecting the simulations, bystanders wrote 24 posts under group blame. Under individual blame they wrote none. A sample restricted to discussions with bystander replies could preserve every one of the 24 posts while losing the entire comparison case.

This example illustrates what selection can discard. To estimate the typical difference between openings, we simulate each dispute twice and compare outcomes across all scenarios. We then use individual and post records to check how many additional immediate attackers would have attacked later under the other opening, and whether tracing the surviving chains of attacks identifies the scenarios that gained a late sequence.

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

These distinctions come together within a single dispute. A new post records an action and changes what later visitors may read. Given that dual role, what comparisons do we need to infer participation from posts, identify additional sequences from their origins or estimate the overall difference from discussions that received replies?

## 3  Design and methods

Even if openings can be randomized, researchers usually observe each dispute under just one opening. Group totals can estimate an average difference without identifying how the same person would have behaved under both conditions (Lu et al., 2018). Paired simulation generates both histories under an explicit pairing rule and records every reading event and every decision to remain silent. An eight-person setting lets us inspect where the histories diverge. We use simulation to study collective outcomes under specified rules. The model does not predict effect sizes on real platforms.

### 3.1  Two openings for the same dispute

Groups A and B each have four members. A0 opens by attacking B0 by name. B0 responds publicly. Under individual blame B0 singles out A0. Under group blame B0 accuses all of group A, including A0, A1, A2 and A3. Both replies are attacks subject to the same display rules. **The only intervention is to change whom B0’s reply blames.**

A0 and B0 continue to visit and read but can no longer post. The other six participants are bystanders. Each of ten rounds puts the eight participants in random order and gives each one visit. Visit 7 means the seventh visit across all participants. It occurs in round one and is that participant’s first visit.

The simulations share participants, visibility ties, visit order and underlying random draws. The same person uses the same action draw at the same visit. Posts written at the same time share their corresponding random ranking draws even when their content differs. Once an earlier visitor posts differently, later visitors may read different content. **Shared draws let us compare individuals while allowing discussions to diverge after the first change of action.** This coupling determines how we classify an earlier attack or an attack under only one opening.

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

**Count participants once.** We include all six bystanders, even those who never read or wrote a dispute post. Anyone who attacks at least once counts, including those who attack their own group. Ten attacks by one person still count as one attacker. Across disputes, one bystander in one scenario contributes one person–scenario record. Each main setting yields 1,024 × 6 = 6,144 such records paired across openings.

**Count late sequences by scenario.** All three attacks must occur after visit 8. The second author must have read the first attack and the third author the second. Authors’ groups must alternate A–B–A or B–A–B. The first and third authors may be the same person. We count a scenario as having a late cross-group sequence if at least one such triple ends at visits 41–80.

Why start at visit 41? Direct replies to the opening posts can appear as late as visit 8 and remain readable through visit 24. Replies to those posts can appear as late as visit 24 and remain readable through visit 40. By visit 41 the opening posts and the first two generations of replies have all expired.

A stricter criterion requires three distinct authors. Each must have just read an attack targeting themselves or their group. Checking the first author’s status requires looking back one additional post.

**Trace origins through actual reading.** Starting from the first attack in a triple, we follow the posts that successive authors read, working backward. An unbroken series of attacks reaching a bystander attack in visits 1–8 is a continuing chain. If we encounter an ordinary reply first, we classify the sequence as a restart. A restart marks a break in attacks on that branch alone. Attacks may continue elsewhere. A dispute may contain only continuing chains, only restarts, both origins or no late sequence.

### 3.5  Planned comparisons and follow-up checks

Two early simulation batches informed the questions. We then fixed the primary outcomes, sample sizes, comparison methods and stopping rules and ran the original validation batch with seed 7294311. The seed determines the batch’s random draws. A seed and scenario number identify a reproducible scenario within a setting.

The formal comparisons cover the fixed network and eight public-pool settings, each with 1,024 pairs. We applied a Bonferroni correction across the 18 comparisons for two primary outcomes to control the nominal familywise error rate at 5%. The pairing unit is the scenario. Differences always subtract individual blame from group blame. For counts we use the sample standard error of the paired differences to construct approximate simultaneous confidence intervals. For the binary sequence outcome we use two-sided exact McNemar tests and report adjusted p values and conservative simultaneous confidence intervals for risk differences. Denominators include scenarios with no bystander posts.

Before running the validation batch we also defined strict sequences, origins, first-attack timing and direct changes in action for descriptive and sensitivity analyses. The nine main settings yielded 9,216 pairs and supplementary settings another 1,760, totaling 10,976. Three local comparisons triggered by prespecified conditions added 512 pairs each, or 1,536 pairs. Settings share scenario numbers. The combined 12,512 pairs therefore cannot be treated as that many independent disputes.

After seeing the original results, we examined sequence authors, changes in origin and the consequences of selecting scenarios by posting status. To check whether one reading path would recur with different random draws, we specified further criteria and used four new seeds in the same fixed-network setting, with 1,024 pairs per batch. We report those batches separately from the original 18 comparisons. Appendix Table C lists the original validation settings and local comparisons.

**Table 2. What each comparison can establish**

| Evidence | Question addressed | Question still open |
|---|---|---|
| Assumed action probabilities | Which readers are more likely to attack immediately? | Do real readers react this way? |
| 18 planned comparisons | How much do participation and late sequence incidence change on average under these rules? | Do the increases differ between display environments? |
| Pairing by prespecified criteria | Who attacks earlier and which scenarios meet the strict criterion? | Would individuals keep their classification under another coupling? |
| Post hoc inspection of pairs | Which scenarios does selection by origin or posting miss? | What independent effect does a particular reply have? |
| Four further batches under written criteria | Does a specified reading path recur under different draws? | Does it recur under different behavioral rules? |
| Supplementary parameter and size comparisons | Which rankings reverse under the tested changes? | Which parameters best fit real platforms? |

*The additional batches remain separate from the 18 primary comparisons. Counts of scenarios meeting the path criteria and the net change in scenarios with a sequence are calculated separately.*

## 4  Paired results for participation and late sequences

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

*Six bystanders per scenario, paired by scenario number, person, visit order and random draws. We compare timing only among those who attack under both openings. “Only” refers to the 80 visits observed. The two cumulative counts alone cannot recover these categories (Section 8.3).*

Some bystanders read the opening response on the same visit in both simulations and switched from silence under individual blame to attack under group blame. Of 128 such records in the public pool, 98 would also have attacked later under individual blame. Only 30 never attacked under individual blame. Counting each immediate switch as an additional attacker over the whole dispute would include 98 cases of earlier action.

The ordering reversed in the fixed network. Of 95 such switches from silence to attack, 28 would have attacked later under individual blame and 67 attacked only under group blame. Even with the same immediate action rule, the result over the full window depends on the opportunities available under the other opening.

The aggregate ranking in the public pool also differed across subsets. Removing the 128 direct switches left 37 earlier first attacks under group blame and 51 attacks confined to group blame. This decomposition conditions on behavior after the opening. New posts change both available content and the chances that other posts are read. We cannot attribute all remaining differences to indirect transmission.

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

Applying the strict criterion to all 1,024 fixed-network pairs identified the same 20 scenarios under both openings, with none unique to either. Scenarios with a late sequence but no strict sequence rose from 146 to 161. **The observed increase occurred only under the broader definition.**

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

The bottom row shows 63 scenarios with continuing chains under group blame, 59 with only continuing chains and four with both origins. **Of those 63, 54 already had a sequence under individual blame.** Using the presence of a continuing chain to identify a gain would correctly identify just nine of the 63 and miss six gains elsewhere. We compare whether any sequence occurred in a dispute. Different people may have produced different sequences under the two openings.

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

In the last batch, for example, seven scenarios had a sequence only under group blame and four of the seven met the path criteria. Four other scenarios had a sequence only under individual blame. The batch thus gained just three scenarios with sequences on balance. Path counts and net gains measure different quantities.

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

At visit 48, A1 read A3’s ordinary reply and attacked A3. B2 then attacked all of group A and A1 attacked all of group B. Those three attacks formed a late sequence. The three ordinary replies occupy the same positions in both scenarios, though the authors and targets differ (Section 8.4).

A path meeting all three criteria occurred in each new batch. We observed the exact three-reply arrangement just once in 4,096 pairs (0.024%). The check establishes recurrence within this model. It cannot estimate the contribution of ordinary replies to the overall gain in sequences.

## 7  Which findings depend on the behavioral assumptions?

### 7.1  How readily can an attack follow an ordinary reply?

Readers in the model can attack after reading an ordinary reply. Setting that probability to zero closes the only route by which attacks can resume after an ordinary reply. The absence of restarts then follows by construction.

If such attacks remain possible but become less likely, do earlier attacks still outnumber attacks confined to group blame? What happens to restarts and continuing chains? Table 11 compares four public-pool settings. The probability removed from attack goes to ordinary replies, leaving silence unchanged. These comparisons cover the public pool as a whole. We did not re-estimate how often the two specific fixed-network paths occur under changed parameters.

**Table 11. First-attack timing and sequence origins as the probability of attacking after an ordinary reply varies in the public pool**

| Attack probability after ordinary reply | Earlier under group blame | Attacked only under group blame | Restart only under group blame | Continuing only under group blame |
|---|---:|---:|---:|---:|
| 12.5% | 135 | 81 | 327 | 102 |
| 5% | 102 | 112 | 161 | 109 |
| 2% | 78 | 131 | 78 | 114 |
| 1% | 65 | 147 | 43 | 114 |

*The two timing and participation columns use shared draws to pair 6,144 person–scenario records per row. The last two columns classify all 1,024 group-blame scenarios in each setting, omitting those with both origins or no sequence. These counts describe origins under one opening. Table 6 also identifies changes from no sequence to a sequence across openings.*

When the mean probability of attacking after an ordinary reply fell from 12.5% to 5%, attacks confined to group blame already outnumbered earlier first attacks under group blame. At 2% the counts were 131 and 78. The net gain in attackers under group blame was then 129 person–scenario records, exceeding the baseline gain of 80. Participation still rose, even as the relative frequencies of new and earlier participation reversed.

The origin ranking reversed between different values. At 5%, scenarios with only restarts still outnumbered those with only continuing chains under group blame. At 2% the counts were 78 and 114. Under individual blame the corresponding counts changed from 162 versus 105 to 79 versus 109.

The rankings reversed at different steps among the values tested. These results identify no common threshold. Even at 12.5%, restricting attention to early sequences ending at visits 9–40 in the public pool under group blame yielded only 103 restart-only scenarios versus 152 with only continuing chains. The observation windows differ in length, so these counts alone cannot establish a rise or decline over time.

### 7.2  Post content, visibility and how many bystanders have yet to join

A bystander who would attack under individual blame can attack earlier without increasing the total number of attackers. Under individual blame, 5,085 of 6,144 person–scenario records in the baseline public pool already showed attacks, compared with 2,544 in the fixed network. Both the number yet to participate and opportunities to read differed.

Exploratory 20-person scenarios had 18 bystanders and 200 visits over ten rounds. We compared the same first 192 scenario numbers, giving 192 × 18 = 3,456 person–scenario records per setting. With three authors visible per reader, 1,183 records showed attacks under individual blame. Under group blame, six attacked earlier and 90 attacked only in that condition. With three same-group and five other-group authors visible, 3,066 attacked under individual blame, 50 attacked earlier under group blame and 14 attacked only under group blame. Wider visibility changed both baseline participation and the content available to readers. The reversal cannot be attributed solely to the number who had yet to join.

A further public-pool comparison changed three rules together. The mean attack probability after ordinary replies fell to 2%, only one quarter of intended within-group attacks were retained, and all attacks after the opening named individuals. Across 1,024 pairs, group blame yielded 155 more person–scenario records with attacks and three more scenarios with late sequences.

As planned, we used the first 512 of these pairs as a common reference and removed one restriction at a time. With all three restrictions, group blame produced eight more scenarios with only restarts than with only continuing chains (24 versus 16). Removing the restriction on within-group attacks raised those counts to 35 and 48, respectively, leaving 13 fewer with only restarts. Appendix Table C compares the same scenarios.

A blocked within-group attack becomes an ordinary reply. Restricting within-group attacks therefore also increases opportunities for ordinary replies to enter the set of readable posts. The changes cannot be attributed solely to stronger outgroup hostility.

## 8  Discussion

### 8.1  What can one attack or one chain of attacks tell us?

We began with the consequences of a public response for bystanders. Knowing that targets are more likely to attack immediately still leaves open how many additional people attack over the full dispute. Someone who would have attacked under individual blame may simply act a few rounds earlier under group blame. The individual comparisons in the baseline public pool and fixed network show that even among readers who switched directly from silence to attack on reading the opening reply, the relative frequencies of the two histories can reverse.

Late sequences pose a similar problem. Tracing what each author read identifies who continued the exchange and whether ordinary replies intervened. Deciding whether the dispute gained a sequence also requires knowing what would have happened under the alternative opening. In the fixed network, 54 of 63 scenarios with chains reaching back to early attacks had a sequence under the other opening too. Conversely, six of the 15 gains could not be traced back to early attacks through consecutive attacks. Even a complete reading history under one opening leaves the other outcome unobserved.

Both outcomes come from the same opening contrast. Of 73 scenarios that gained attackers, 58 showed no change in whether a sequence occurred. This design cannot attribute the difference in sequences to additional attackers or establish that a particular ordinary reply was indispensable. Removing a reply would also change the chances of reading other posts. Estimating its independent effect would require varying its visibility while holding the opening fixed and specifying how the freed reading opportunity would be allocated.

### 8.2  Why retain disputes that draw no replies?

Selecting branches with replies can suit a study of language change in existing discussions. When the question concerns how the opening affects the probability of a late sequence across disputes, the opening itself may influence whether bystanders reply. Selection on that response can leave the two conditions with different sets of scenarios (Montgomery et al., 2018).

We can stratify jointly by posting under the two openings because the model generates two records for every dispute. In an observed dispute that attracted replies, researchers generally cannot tell whether the alternative opening would have elicited any.

Posts alone also miss some targets. In the baseline public pool we checked each bystander’s reading history from the opening through the visit of their first post, or through the end for those who never posted. Under individual and group blame, respectively, 461 and 1,224 person–scenario records included at least one reading of an attack on the reader or their group during that period. Of those, four and 18 remained silent throughout.

If the target population covers all such openings, eligibility should be determinable when the opening response occurs. Researchers can also sample retrospectively from complete archives, provided they can recover the openings that later drew no replies. Even the correct denominator still requires a credible comparison design to estimate the effect of widening blame.

### 8.3  Can aggregate counts identify who acted earlier and who joined?

Consider three bystanders and three periods, early, middle and late. Table 12 is a constructed example. We hold first-attack times under group blame fixed and match people to times under individual blame in two ways.

**Table 12. Identical cumulative counts can correspond to different individual histories**

| Bystander | Group blame | Individual blame, pairing one | Individual blame, pairing two |
|---|---|---|---|
| Alex | Early | Middle | No attack in window |
| Blair | Middle | Late | Middle |
| Casey | Late | No attack in window | Late |
| Cumulative attackers at each period end | 1, 2, 3 | 0, 1, 2 | 0, 1, 2 |

In the first pairing Alex and Blair act earlier and Casey joins. In the second Alex joins and neither Blair nor Casey acts earlier. The cumulative curves in each condition are identical under the two pairings, yet the answer to whether earlier attackers outnumber new attackers reverses.

The issue lies in matching people across conditions. Marginal distributions generally do not uniquely determine the joint distribution (Lu et al., 2018). In a randomized study a person ordinarily experiences one opening. Our simulation permits individual comparisons because we chose a particular way of sharing random draws. Assigning the same action draw even when someone reads different content under the two openings is itself a modeling assumption.

The same limitation applies to sequences by scenario. Totals of 166 and 181 identify a net increase of 15. Those totals alone are compatible with some scenarios gaining a sequence while others lose one. Paired records establish that there were no losses in the original validation batch. They also reveal the four losses in the last additional batch.

### 8.4  Cross-group exchanges, being targeted and motives for retaliation

In scenario 902, A1 first attacked A3, a fellow group member. B2 read the attack, which did not target B2, then blamed all of group A. The authors alternated A–B–A even though the first attack occurred within a group. In scenario 324 the three authors were distinct and none was targeted by the post they read. We must check the author’s group, the target of the attack and whether the reader was targeted separately.

The strict criterion also imposes a structural restriction. The model allows attacks only on the author just read or that author’s group. If the second author names only the first, the only possible third author targeted by that attack is the first author again. For three different authors to have each read an attack targeting them, the second author must attack the entire group. Tightening the criterion thus changes requirements for the number of participants, their exposure as targets and the scope of an attack together.

In the original fixed-network validation batch, the same scenarios qualified under both openings by the strict criterion. This finding establishes neither equivalence of the openings nor the absence of effects of being targeted on other behavior. Even when all three readers are targeted, reading and posting records alone cannot establish their motives for responding.

### 8.5  Scope of inference

The eight-person network stays fixed throughout the dispute. Bystanders cannot block others or leave, and the platform never hides a post because its accusation is broad. If widening blame also drives readers away or reduces visibility, the assumed response to being targeted would operate alongside reduced exposure. These results cannot determine the direction of their combined effect.

“Late” refers to the final attack falling within a particular window of visits. Observation ends at visit 80, when readable posts may still invite further replies. Confidence intervals describe simulation sampling variability under the specified model. They cannot estimate how long disputes last on real platforms or turn differences in model probabilities into effects of real interventions.

## 9  Conclusion

In this eight-person model, actually reading an attack on oneself or one’s group raises the probability of attacking on that visit. Under this assumption, widening the scope of the opening response increased the number of bystanders who attacked across the full dispute in all nine settings, by an average of 0.078 to 0.192 per scenario. Who acted earlier and who attacked within the observation window under only one opening depended on the reading environment, behavioral probabilities and coupling.

The evidence for late sequences is narrower. Only the fixed network showed an increase surviving adjustment for multiple comparisons across the nine settings, a gain of 1.465 percentage points. Requiring three different authors who each read an attack on themselves or their group identified the same 20 scenarios under both openings. We did not compare the increases across display environments directly, so the study cannot establish which environment amplifies the consequences of group blame more.

Under group blame, 63 scenarios had unbroken chains reaching early bystander attacks. Of these, 54 already had a sequence under individual blame. In other scenarios no bystander replied under individual blame, yet under group blame a path ran from a bystander who switched to attack on reading the opening response, through ordinary replies, to a late sequence. Eleven scenarios across four additional batches met all criteria in Section 6.1. They establish that this path can recur. The number of recurrences cannot be converted into a net gain in sequences.

Estimating the consequences of a public response across disputes requires including openings that later receive no replies. To identify individuals who acted earlier or scenarios that had a sequence under just one opening, we also need to match histories across openings. We did so by sharing random draws in the model. Even complete posting records on real platforms cannot recover these matches.

The results are conditional on the specified visibility ties, reading opportunities and behavioral rules. They cannot identify bystanders’ psychological motives in real disputes or predict whether a platform’s change in display rules would increase or reduce conflict.

## Materials, contributions and review status

Cody formulated the research question, designed and refined the research workflow, contributed to model design, defined the scope, redirected the experiments, reviewed the existing code, calculations and literature, and reviewed and approved the final Chinese manuscript. Cody takes responsibility for the paper. AI assisted with literature organization, model and software implementation, simulation, statistical checks, figures and tables, writing and cross-checking. AI assisted in running the four additional batches. The study used only synthetic materials, received no external funding and has no conflicts of interest to disclose. It has not undergone human peer review.

No human participants were recruited and no real accounts were subject to intervention. Model documentation draws on the agent-based modeling protocol of Grimm et al. (2020). The [public repository](https://github.com/SjackQ3plus7/public-blame-and-bystanders) contains the paper, synthetic data, code and verification instructions. The paper, figures, tables, documentation and synthetic data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and the code under the [MIT License](https://opensource.org/license/mit), to the extent that the author can grant these rights.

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

Each row of Tables A and B uses 1,024 pairs from the original validation seed 7294311. All rows except the fixed network use the public pool. The three joint changes reduce the mean probability of attacking after an ordinary reply to 2%, retain one quarter of within-group attacks and restrict subsequent attacks to named individuals. Arrows run from individual to group blame.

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

**Table B. Scenarios with late cross-group sequences and risk differences**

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

Halving the target adjustment transfers 7.5 percentage points from silence to attack. Drawing the adjustment from ordinary replies instead transfers 15 percentage points. With fixed individual profiles, each person retains the profile drawn in round one. The last three rows undo one joint change at a time and must be compared with the first 512 pairs under the joint changes. The trigger for this local analysis was a change in earlier attacks minus attacks confined to group blame from +54 in the baseline public pool to −124 under the joint changes.
