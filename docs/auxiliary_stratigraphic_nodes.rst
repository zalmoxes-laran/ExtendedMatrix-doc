Auxiliary Stratigraphic nodes
=============================

Auxiliary Stratigraphic Nodes help us better understand how layers of earth and remains form and change over time. These units don't exist alone – they're always connected to main stratigraphic units and provide extra information about how the layers developed.

.. _continuity_node:

Continuity Node
---------------

.. image:: img/2D/continuity.*
   :width: 128px
   :align: left

**The continuity node (a black diamond) says when a unit stops being there.** Draw it in the epoch where the unit ends, with an arrow from the diamond to the unit.

**The rule to remember:**

* a **real** unit (SU, USD, SF, RSF…) stays alive, epoch after epoch, until a diamond closes it;
* a **virtual** unit (USV/s, USV/n, VSF and their series) lives only in the epoch where you drew it, unless a diamond carries it further.

*Example.* A wall (SU05) is built in Epoch 2 and razed in Epoch 4. Draw the
diamond in Epoch 4 with an arrow to SU05: the wall is there in Epochs 2, 3 and
4, and gone from Epoch 5. Without the diamond it would still be standing today.

Why a continuity node
~~~~~~~~~~~~~~~~~~~~~

For many years the Matrix had no way to say how long a unit lived, between its creation and its destruction. Various proposals were made, but none fitted the graph structure of the Matrix.

In the Extended Matrix (EM), this temporal continuity is expressed through a continuity node (represented by a black diamond), which marks the end of a stratigraphic unit's life cycle. For example, when a wall collapses and is removed from the site, when wooden beams disappeared due to a fire or even during an excavation when a structure is destroyed (after it is fully documented). The beginning of the unit's life is marked by the stratigraphic unit itself.


This approach provides several advantages:

1. **Graph Consistency**: The continuity node maintains the graph-based nature of the Matrix while adding temporal depth
2. **Clear Temporal Boundaries**: It explicitly marks both the beginning (the stratigraphic unit) and end (the continuity node) of a unit's existence
3. **Relationship Integration**: The node can participate in the stratigraphic sequence, allowing clear representation of how one unit's end relates to other units' beginnings or endings
4. **Documentation Precision**: It enables precise documentation of when a unit ceased to function in its original capacity

The introduction of the continuity node resolves a long-standing limitation in stratigraphic documentation, providing a formal way to represent not just the creation of stratigraphic units but their complete lifecycle within the archaeological record.

Real vs virtual units: asymmetric semantics
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The effect of a continuity node **depends on the type of unit it is attached to**. The EM treats real and virtual units asymmetrically, because they carry a different epistemic status.

**Attached to a real stratigraphic unit** (SU, USD, SF, RSF, TSU and their series):
   The continuity node **declares the end of life** of the unit. Without a continuity node, a real unit is assumed to **persist** from its epoch of creation **until the end of the recorded periods** — physical evidence is taken as surviving unless proven otherwise. Adding a continuity node terminates that persistence at the epoch the continuity node belongs to.

   *Example*: a wall (SU05) is built in Epoch 2. With no continuity node it is considered still standing in Epochs 3, 4 and 5 as well. If a continuity node is attached to SU05 and placed in Epoch 4, the wall is treated as no longer present from Epoch 5 onward.

**Attached to a virtual stratigraphic unit** (USV/s, USV/n, VSF and their series):
   The continuity node **extends the life** of the virtual unit. By default, a virtual unit exists only in the epoch where it is declared — because it represents a reconstruction hypothesis anchored to a single temporal slice. Attaching one or more continuity nodes artificially extends that hypothesis into additional epochs.

   *Example*: a hypothetical column (USV/n 100) is declared in Epoch 2. Without any continuity node it is visible only in Epoch 2. Attaching continuity nodes in Epochs 3 and 4 extends the reconstruction so that the column is also considered present in those epochs.

The continuity node is therefore the single mechanism that inverts the default temporal semantics depending on the realness of the unit:

- **real unit** → default = alive until the end; continuity node **ends** it.
- **virtual unit** → default = alive only in one epoch; continuity node **extends** it.

This asymmetry reflects the epistemic status of the two categories: physical evidence is assumed to survive until proven otherwise, while reconstructions are taken as local hypotheses unless explicitly propagated.

How the unit ends: a type
~~~~~~~~~~~~~~~~~~~~~~~~~

A continuity node marks the end of a unit **as a whole**. A cut that takes away only a part of a unit leaves no continuity node: the unit continues. When a cut takes the whole unit away, the continuity node and the negative unit (-SU) are one act: the continuity node takes the date of the cut, and the cut is its observed trace.

*How* the unit ends is recorded as a **type** of the continuity node, chosen from the EM vocabulary. The continuity node stays one kind of node; the type decides how it is read in CIDOC CRM.

.. list-table::
   :header-rows: 1
   :widths: 16 34 20 30

   * - Type
     - When
     - CIDOC CRM class
     - Property towards the unit
   * - destroyed
     - nothing of the unit survives as an object (a wall razed, a floor burnt away)
     - E6 Destruction
     - P13 destroyed
   * - transformed
     - the unit became another one (a room turned into a cistern)
     - E81 Transformation
     - P124 transformed (+ P123 resulted in, towards the units that *changed from* it)
   * - removed
     - the unit was taken out of the unit that held it (a block taken out of a wall, a mosaic lifted)
     - E80 Part Removal
     - P113 removed (+ P112 diminished, towards the unit it was part of)
   * - relocated
     - the unit was moved and survives elsewhere (a column carried away)
     - E9 Move
     - P25 moved (+ P27 moved from, towards its place)
   * - unknown (default)
     - the unit ends, and how is not known
     - E64 End of Existence
     - P93 took out of existence

Removed and relocated are not ends of existence: the object survives. For the Extended Matrix the continuity node is the end of the unit's **presence in this context**; a removed or relocated unit is what reappears elsewhere as a Special Find or a Repositioned Special Find.

In the graph the edge goes **from the continuity node to its unit** and it is an **is after** (the end is more recent than the unit: see :ref:`isafter`), so the Matrix and the propagation of dates read it as always. Only the export to RDF writes it with the property of the type instead of a temporal relation, and the import reads it back as *is after*.

**The continuity node is a spatiotemporal unit like the others.** It can have its paradata, a start and an end of its own (the properties *absolute time start* / *absolute time end*, with their sources). Its epoch is **inherited** — the last epoch in which the unit lives — until it has a date of its own; then it stands in the epoch of that date.



How it connects
~~~~~~~~~~~~~~~

.. include:: _generated/connections/BR.rst

.. TRY-IN-EMSTUDIO: BR

.. admonition:: Try it in EMStudio
   :class: note

   An exercise on this node will open here in the training mode of EMStudio.

.. _se:

Stratigraphic Event Node
------------------------

.. image:: img/2D/SE.*
  :width: 128px
  :align: left

**A Stratigraphic Event (SE) is the action that makes, changes or destroys a unit, recorded on its own: the construction, the collapse, the earthquake.** The unit is the result; the SE is the moment it happened.

*Example.* An earthquake brings down a painted ceiling. The fragments on the
floor are the unit (the result); the earthquake, with its date and its
simulation, is the SE.

The node captures not just the unit itself, but the process that leads to the creation, modification, or transformation of the unit. By introducing this concept, it is possible to model both the temporal and spatial dimensions of how a stratigraphic unit comes to exist.

**Definition**

A stratigraphic event is the process or event that leads to the formation or alteration of a stratigraphic unit. It is distinct from the unit itself, which represents the result or outcome of the event. The event can be thought of as a precursor and can be paired with its resulting unit to provide a more detailed temporal range. This allows for the documentation of both the initial moment of action (e.g., the start of construction, a collapse, or an incision) and the final state (the resulting unit that persists over time).

**Use Cases**

The inclusion of **Stratigraphic Event Nodes** is useful in cases where the event is significant enough to be recorded, either because it marks a key phase in the creation of the unit or because it involves complex interactions such as displacement, rotation, or fragmentation. 

For example:

1. **Construction of a Wall**:
   The stratigraphic event would document the beginning of the construction process, such as the laying of the foundation stone. The result of this event is the completion of the wall, which becomes a permanent stratigraphic unit. By defining the event separately, the duration of construction can be modeled, from the first stone laid to the final brick placed.

2. **Collapse of a Painted Ceiling**:
   When a ceiling collapses, the event can involve both displacement and rotation. For instance, a fragment of a painted ceiling might fall from a height of 3 meters and rotate 180 degrees before coming to rest on the floor. The event node captures the movement (spatial displacement, rotation) and the forces at play. The resulting stratigraphic unit would then be the fragments on the floor, possibly broken, but distinct from the original ceiling. 

3. **In case of bradisysm**:
   In the case of a bradisysm, a wall is no more in the same position as in the past: the present position is the found USM while the previous wall was simply 30 cm upper on the z axis: between such an original wall and the changed one (it changed the position due to the bradisysm) a Stratigraphic Event node is provided to ensure a full description of the bradisysm (using paradatat nodes).

4. **Fire**:
   A fire blackens the plaster of a room and burns its roof beams. The SE is
   the fire, with its date; the results are a TSU on the plaster (the
   blackening) and the end of the beams, closed by a continuity node.

**Properties**

Each **Stratigraphic Event Node** can have the following properties:

- **Start Time**: The initiation of the event.
- **End Time**: The conclusion of the event (e.g., when the wall is completed or when the collapse ends).
- **Spatial Displacement**: If the event involves movement, this property records the spatial shift (e.g., distance fallen, rotation angle).
- **Cause**: The reason for the event, such as construction, collapse, or erosion.
- **Validation Source**: For events validated through simulations or analysis, this property records the source of validation.
- **Visualization**: A simulation can provide a clear way to represent it.

**Pairing with Stratigraphic Units**

Stratigraphic Event Nodes are always paired with their resulting stratigraphic units. This pairing creates a temporal link that captures the event’s duration and its outcome. In scenarios where multiple events lead to a single stratigraphic unit (e.g., incremental construction), multiple event nodes can be associated with the same unit.


How it connects
~~~~~~~~~~~~~~~

.. include:: _generated/connections/SE.rst

.. TRY-IN-EMSTUDIO: SE

.. admonition:: Try it in EMStudio
   :class: note

   An exercise on this node will open here in the training mode of EMStudio.
