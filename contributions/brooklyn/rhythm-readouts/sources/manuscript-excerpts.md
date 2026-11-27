# Source excerpts

Verbatim line ranges from the externally authored manuscript. Newlines are normalized to LF. Figures and other musical cases are not imported.

## Original lines 1-6

---
title: "Continuous Time, Discrete Categories"
subtitle: "A Multiscale Geometry of Musical Rhythm"
author: "Brooklyn Rose and her agents — LynCo, Music Theory Division"
date: "October 2026"
lang: en-US

## Original lines 46-58

Musical notation presents rhythm as a small vocabulary of discrete objects. Beats are grouped into meters, beats are divided into subdivisions, and less common relations receive names such as tuplets, swing, cross-rhythm, and polyrhythm. Performed timing is not discrete in the same way. Musicians continuously vary onset locations, interval ratios, articulation, and tempo while listeners often preserve a stable sense of rhythmic identity.

The continuity itself is not new. Desain and Honing (2003) studied categorical partitions of continuous interval space; Povel and Essens (1985) treated temporal organization as an inferred internal clock; and Ravignani (2017) used adjacent-interval phase-space plots to represent rhythmic patterns without first assuming isochrony or metrical hierarchy. Jacoby et al. (2024) place simple rhythms in a normalized rhythm simplex and show discrete category modes whose locations vary substantially across cultures. Non-isochronous meter and microtiming further show that unequal timing can be constitutive rather than residual (Polak and London 2014).

A separate line of work begins with recurrence rather than notation. Periodicity transforms and musical periodicity analysis recover several temporal scales without first selecting one metrical grid (Sethares and Staley 1999, 2001). Continuous wavelets provide another multiscale description (Smith and Honing 2008). Holzapfel and Stylianou (2011) apply a scale transform to autocorrelation-based rhythm descriptors to obtain robustness to tempo changes. Lindeberg (2023) develops time-causal representations with explicit scale covariance. Together, these methods motivate recurrence and scale as useful ingredients, but leave open how discrete musical categories relate to continuous timing geometry.

The contribution lies in how these ingredients are combined:

> **Musical categories are not the coordinates of rhythmic space. They are stable readouts, recognizable regions, boundaries, or special points within a continuous multiscale geometry of recurrence and temporal relation.**

Several aspects of rhythmic identity can then vary independently. An outer cycle can persist while its internal pulse organization changes. An ordinal short-long pattern can remain fixed while a metric interpretation changes. A fixed-span timing constraint can select an exact relation that lies between two familiar local categories. The three worked examples below isolate these possibilities with minimal mathematics.

# 2. A layered temporal geometry

## Original lines 150-152

# 4. Ghanaian metric bistability: one ordinal region, competing metric readouts

The first case is an idealized teaching pattern associated with competing $4/4$- and $12/8$-type hearings. The analysis concerns the notated pattern shown below rather than Ghanaian meter in general; the broader literature contains several competing accounts of cyclical organization, cross-rhythm, and offbeat structure (Locke 1982; Anku 2000).

## Original lines 160-276

## 4.1 Two idealized timing endpoints

Normalize the cycle to duration $T$. The $4/4$-associated onset phases are

$$
\boldsymbol\phi_4
=
\left(
0,\frac18,\frac14,\frac38,\frac{11}{16}
\right)T,
$$

with cyclic intervals

$$
\boxed{
\mathbf d_4
=
\frac{T}{16}(2,2,2,5,5)
}
$$

and long/short ratio $r_4=5/2$.

The $12/8$-associated endpoint is

$$
\boldsymbol\phi_{12}
=
\left(
0,\frac19,\frac29,\frac13,\frac23
\right)T,
$$

with

$$
\boxed{
\mathbf d_{12}
=
\frac{T}{9}(1,1,1,3,3)
}
$$

and $r_{12}=3$.

Both reduce to the same ordinal word

$$
\boxed{SSSLL}.
$$

Indeed, every point on

$$
\boxed{
\mathbf d(r)
=
\frac{T}{3+2r}(1,1,1,r,r),
\qquad \frac52\le r\le3,
}
$$

remains inside that same ordinal chamber.

## 4.2 Physical closeness

The two onset patterns are also close in absolute timing. After optimizing one global phase offset, the best shift is

$$
\alpha^*=\frac{T}{48},
$$

and the aligned phase difference is

$$
T\left(
\frac1{48},\frac1{144},-\frac1{144},-\frac1{48},0
\right).
$$

Hence

$$
\operatorname{RMS}=\frac{T}{72}.
$$

For a two-second cycle, that is $27.78$ ms. This is a statement about physical proximity, not a discrimination threshold.

## 4.3 An illustrative metric boundary inside the chamber

To show that a categorical boundary can lie inside the preserved $SSSLL$ region, take the two endpoints above as equal-prior prototypes and compare phase-optimized squared onset error. Every onset coordinate along this one-dimensional family is affine in the short duration $s$, so phase optimization leaves both prototype errors proportional to squared distance in that coordinate. Hence

$$
\mathcal E_4(s)=\mathcal E_{12}(s)
\quad\Longleftrightarrow\quad
\left(s-\frac{T}{8}\right)^2
=
\left(s-\frac{T}{9}\right)^2,
$$

and the equal-error point is their midpoint,

$$
s_c=\frac12\left(\frac{T}{8}+\frac{T}{9}\right)
=\frac{17T}{144}.
$$

Substituting $s=T/(3+2r)$ gives

$$
\boxed{
r_c=\frac{93}{34}\approx2.7353.
}
$$

Below this value the $4/4$ prototype is closer; above it the $12/8$ prototype is closer. The number belongs to this stated readout, not to human perception in general. **Metric classification can change inside a region whose ordinal timing identity has not changed.**

## Original lines 282-282

The construction models categorical switching across onset-time patterns. Perceptual bistability additionally requires one stimulus to support two percepts. Whether a performed waveform supports two simultaneous recurrence organizations, and how accent or timbre shifts the switch, remains an empirical question.
