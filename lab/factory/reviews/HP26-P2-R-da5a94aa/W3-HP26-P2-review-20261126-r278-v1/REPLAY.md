# Exact target-generator replay (separate from independent implementation)
Target da5a94aa23e60cadbe9f8bbac4d560152b079ca1, run.py Git blob 1362b3fe69de200f04ff8d2417c5b8a3d13838d4, local SHA256 69d91e538c27c9a85fe8854bad484e8d982d5b132d09bf5238f1d3b2a6a67a99. Executed unchanged at all frozen cases/precisions; one multi-case invocation timed out and remaining cases were executed separately. No extra model settings. All twelve regenerated raw JSON lengths and SHA256 matched original OBSERVED.csv. Completed case elapsed seconds below; partial interrupted time excluded.

```csv
case,dps,raw_bytes,raw_sha256,elapsed_seconds
full12,160,373501,cfb65142f54719cbde6777f2bf5d5bd69356818237f88b592e4f4395e21ec0c5,13.919334326000012
full12,80,193746,5595e382abe37cae7b2914022117fe9c9e48ed409177dd53b252883e0941c0a9,5.8458581730000105
full13,160,373126,15730123c4ee05794242456521761daba5b96b307d5b0ab274d0f1a9d6173228,12.589472360000002
full13,80,193488,a525c38eb92e80cc2b05324a46a239523bf0f2dce4f02f79042051bf170c2955,4.7813222930000165
full14,160,373829,8913c264419bb6b3ea2a3be5dd31b1120013524c0e84eb5e04c284068b2feb3f,13.471561220000012
full14,80,194155,bc0f3bb72c06f0b1e2f833e77b6e82ae01678f5afd2b05c9f5c939eba90a2d03,5.260149903000013
omit13,160,373454,5544cfd488ccc49bd1aae9afe2af9a638ef53ca4745b124e67e95b9cb5859b69,13.292868434000013
omit13,80,193718,f72311da8037d09df20238e64dd1354140aa87b7dd6a5d205763469a6bf7b133,4.92957936800002
omitall,160,373775,2824f4cdf99bd98c43205be1c33d724cb2ef64d442d751d706be177be8b17c73,12.124690427000019
omitall,80,194381,455cc79fa02222ce10c086bba6fe6f7ffad3ff6ee141e0da7e149760488208c1,4.543461949999994
reverse14,160,373829,8913c264419bb6b3ea2a3be5dd31b1120013524c0e84eb5e04c284068b2feb3f,13.099908812000024
reverse14,80,194155,bc0f3bb72c06f0b1e2f833e77b6e82ae01678f5afd2b05c9f5c939eba90a2d03,4.737452053000027
```

Full12/full13/full14/reverse14 at both precisions: P1 absolute gap gate. Omit13/omitall at both: entry/symmetry/eigenpair/parity/scalar gate (parity failure) and unresolved endpoint normalization.

Independent arithmetic on replayed stored decimal matrices (180 dps arithmetic, not a new model setting), matching all printed comparison values:

```csv
case,delta_W_vs_full14,delta_T_vs_full14,bottom_signless_angle_radians,delta_W_80_vs_160,bottom_signless_chord_80_vs_160
full12,9.419655195,9.419655195,0.02746484462,2.067241009e-79,1.119014602e-50
full13,6.071397208,6.071397208,0.01387209635,2.554214339e-79,2.571938525e-50
full14,0.0,0.0,0.0,2.638016695e-79,4.03302625e-49
omit13,0.7288278182,1.330229219,1.570796327,2.430844855e-79,1.692250235e-79
omitall,7.474259842,14.04292186,1.570796327,1.383141821e-79,1.269386175e-80
reverse14,0.0,0.0,0.0,2.638016695e-79,4.03302625e-49
```

Arithmetic script:
```python
import mpmath as m,json
m.mp.dps=180
names=['full12','full13','full14','omit13','omitall','reverse14']
def load(name,dps):
 d=json.load(open(f'{name}-{dps}-raw.json'));return tuple(m.matrix(d[k]) for k in ('W','T','unit'))
for name in names:
 W,T,v=load(name,160);W8,T8,v8=load(name,80);A,B,u=load('full14',160)
 u=u/m.norm(u);v=v/m.norm(v);a=min(m.norm(u-v),m.norm(u+v));angle=2*m.asin(a/2)
 print(name,*[m.nstr(x,10) for x in (m.norm(W-A),m.norm(T-B),angle,m.norm(W-W8),min(m.norm(v-v8),m.norm(v+v8)))])
```
This replay checks regenerability and comparison bookkeeping; it is not independent mathematics. The separate defining-integral code and CSV are the independent computation. Source PDF byte hashes remain unavailable; no raw array file is claimed to be in Git.
