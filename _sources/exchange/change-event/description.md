A proposal of the SWG, not part of ISO 19152: how a steward tells others that its data changed. The
event follows CloudEvents 1.0. Its subject is the source that records the change; `data` lists the
objects that were created and ended and links to the change set. Receivers do not copy the data: they
read the new versions from the steward.
