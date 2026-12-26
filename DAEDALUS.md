# Daedalus negative-control battery

`negative.py` minimizes the candidate input fields needed to distinguish every finite pair of worlds whose required effects differ. For each candidate subset it delegates the collision decision to the shipped `handshake.collision` function. A projected collision means the same retained input fields lead to unequal required effects.

The dispatch exercise expands every paired counterexample in `distinctions.json` into two worlds and appends the three lawful ROOT variants from `controls.json` (375 worlds total). The selected subset separates all 186 observed pixel pairs and retains the lawful compact/wide scale distinction. In this finite data, `stock`, `next_shipment`, and `mode` suffice; `sent` is a redundant complement of stock in the supplied worlds, and `prior_pixels` does not separate any additional required effect.

The telemetry controls distinguish missing data from an observed zero. The recipient controls distinguish a producer returning a value from the intended recipient consuming it; equal returned and consumed effects remain a lawful variant. These are finite negative controls, not live telemetry claims.

## Run

From the `recursive-test-battery` directory:

```powershell
python -m unittest -v test_negative.py
python negative.py
```

The first command is the focused unit-test battery. The second prints the selected fields and coverage summary for the shipped dispatch pixel counterexamples. A zero exit from the report command means the finite cases were analyzed; it does not mean a product or runtime has passed.
