# Home Heat Pump: Interactive Lesson

An animated cutaway of an air-source heat pump in a house. It heats, cools and
defrosts. The lesson is in English, German and Turkish.

After GitHub Pages is on, run it here:

- English: <https://alibulentkoc.github.io/heat-pump/#en>
- Deutsch: <https://alibulentkoc.github.io/heat-pump/#de>
- Türkçe: <https://alibulentkoc.github.io/heat-pump/#tr>

You can also download `index.html` and open it in a browser. There is no server
and no build step. Only the web font needs a network connection.

## What is in the lesson

- Guided tour of the cycle, one part at a time, with class questions
- Sliders for outdoor and indoor temperature, with SI or US units
- Live pressure-enthalpy diagram and state table
- Reversing valve close-up
- Balance point and COP charts
- Four experiments, six quiz questions, common mistakes and a 50-minute lesson plan

## Files

| File | What it is |
| --- | --- |
| `index.html` | The complete lesson in one file |
| `tools/r410a-table.py` | Prints the R-410A property table used in the page (needs `pip install CoolProp`) |

## Model limits

The machine is a simplified single-speed example. It uses R-410A property data
from CoolProp, 5 K superheat, 5 K subcooling, 68% overall compressor efficiency,
0.3 kW for fans, dry air and no pipe pressure drop. Defrost values are
illustrative. The page lists all assumptions.
