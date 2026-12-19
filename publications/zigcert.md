Imagine a fan made from *n* triangles. We want to repair a particular representation after a local edit. The internal spokes have to keep their old values.

Start with the first triangle. Changing just that triangle would alter a shared spoke. To keep that spoke unchanged, the adjacent triangle must change too. Repeat the argument and the repair reaches the last triangle. The interior changes cancel in pairs, leaving the perimeter.

## The cost of the promise

In this construction, the minimum changes from **3 edges** without the spoke constraint to **n + 2 edges** with it. A different compatible starting choice can require **zero** changes.

The result depends on both the chosen representative and the protected edges. It gives no general lower bound for updating topology.
