Read a graph before you build one
=================================

.. _reading_a_graph:

The quickest way to learn to draw an Extended Matrix is to read a good one
first. Before you build your own, take a piece of a real graph apart: what each
node is, which way each arrow goes, where each statement comes from. This page
does it with an excerpt of the Great Temple (*Templu Mare*) of Ulpia Traiana
Sarmizegetusa, Romania.

The excerpt
-----------

The units below all have a 3D proxy in the dataset of the temple, so you can
see each one in space as well as in the graph. One more unit, SU019, has no
proxy but is the link that holds the excerpt together, and four virtual units
complete what is missing.

.. list-table::
   :header-rows: 1
   :widths: 14 14 72

   * - Unit
     - Type
     - What it is
   * - SU050
     - SU
     - the natural soil, before any building
   * - SU001
     - SU
     - the foundation of the temple's podium
   * - SU002
     - SU
     - the foundation of the colonnade
   * - SU003
     - SU
     - the foundation of the walls
   * - SU004
     - SU
     - the foundation of the entrance
   * - SU019
     - US- (negative)
     - the destruction that took away the upper part of the four foundations
       (it keeps the SU number it was given on site)
   * - SU020
     - SU
     - the restoration of the walls in the late 1970s and 1980s
   * - USV100–USV102, USV108
     - USV/s
     - the parts of the four foundations that the destruction took away,
       reconstructed

.. figure:: img/reading/templu_mare_excerpt.*
   :width: 100%
   :align: center

   The excerpt as a matrix. Each band is an epoch, the most recent at the top.
   Every arrow reads "is after".

Step 1 — Read the bands
-----------------------

The epochs are the horizontal bands: the 2nd century AD at the bottom, the
centuries after antiquity in the middle, the late 20th century at the top. A
unit sits in the band where it was made. The foundations and their
reconstructions are in the 2nd century; the natural soil sits there too,
because it is the lowest band the graph records; the destruction is later; the
restoration is the most recent.

Step 2 — Read the arrows aloud
------------------------------

Every arrow goes down and reads "is after" (see :ref:`isafter`). Say them:

* *SU020 is after SU019* — the restoration was built on top of the destruction;
* *SU019 is after SU001, SU002, SU003 and SU004* — the destruction came after
  the foundations it cut;
* *SU001 is after SU050* (and the same for the other three foundations) — the
  foundations were laid on the natural soil;
* *USV100 is after SU001* — the reconstructed part sits on the part that
  survives.

If a sentence sounds wrong, the arrow is the wrong way round.

Step 3 — Find what is missing
-----------------------------

The foundations survive only in part. Two things in the graph say so: the
negative unit SU019, which records that something was taken away, and the four
USV/s, which put back the missing parts. A USV/s always leans on a fragment
that is still there: its existence is proven by the fragment, only its shape is
a hypothesis (see :ref:`usvnodes`).

Step 4 — Follow a statement to its source
-----------------------------------------

Pick one property and walk down its chain. USV100 has the property
*building_type* = "templum cum porticibus". Ask "how do we know?":

* the property comes from the combiner **C.01**;
* C.01 combines two extractors, **D.35.01** and **D.35.02**;
* both are readings of the document **D.35**, a handbook of Roman
  architecture (Gros, *L'architettura romana*).

Now read it upwards, and it is the argument: *the handbook, read twice, gives
two observations; put together, they say that this is a templum cum porticibus;
so the foundation USV100 belongs to a temple of that kind.*

.. figure:: img/connectors/paradata_chain.*
   :width: 560px
   :align: center

   The chain of *building_type*, and the mistake to avoid.

A simpler chain: the *length* of USV100, 14.5 m, comes straight from one
extractor, **D.01.08**, a measure read on the photogrammetric survey of the
temple (**D.01**). One reading, no combiner.

Check yourself
--------------

Answer each question before you read the answer below it.

**1. Which is the oldest unit of the excerpt, and how can you tell without
reading the dates?**

.. admonition:: Answer
   :class: note

   SU050, the natural soil. Every chain of arrows ends there, and no arrow
   leaves it.

**2. Why is SU019 in a band above the foundations?**

.. admonition:: Answer
   :class: note

   Because a destruction comes after what it destroys: SU019 is after SU001,
   SU002, SU003 and SU004.

**3. USV100 is in the same band as SU001. Why not in the band of the
destruction?**

.. admonition:: Answer
   :class: note

   USV100 is the foundation as it was in the 2nd century: it reconstructs what
   existed before the destruction. It lives in the epoch where it is drawn (see
   :ref:`continuity_node`).

**4. What would the graph say if the arrow between SU020 and SU019 climbed?**

.. admonition:: Answer
   :class: note

   That the destruction is after the restoration built on top of it, which is
   impossible. The arrow always goes from the more recent unit down to the
   older one.

**5. A student draws the combiner C.01 straight to the document D.35. What is
missing?**

.. admonition:: Answer
   :class: note

   The two extractors. A combiner puts readings together; without the
   extractors nothing says *what* was read in the book. s3Dgraphy does not
   accept a combiner linked to a document.

Now build
---------

You have read a matrix: the epochs, the arrows, the missing parts, the chain of
a statement. Now draw your own: :doc:`draw_the_matrix`.

.. TRY-IN-EMSTUDIO: reading_a_graph

.. admonition:: Try it in EMStudio
   :class: note

   This excerpt will open here in the training mode of EMStudio, to explore it
   node by node.
