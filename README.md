# Vlaamse Ring

An open-world driving game set in my home region in Flanders, Belgium. It runs in the browser, with no server behind it.

**[Play it in your browser](https://snoeckmichiel-ctrl.github.io/vlaamse-ring/)** (version 6 preview, 100 MB; you need a desktop computer with a dedicated graphics card)

Slower computer? [Version 5](https://snoeckmichiel-ctrl.github.io/vlaamse-ring/v5/) is a 20 MB download with simpler graphics.

![Wide road with trees in the sun](docs/v6-weg.jpg)

![Square by the river Scheldt](docs/v6-plein.jpg)

The game and its voices are in Dutch.

## What's in it

- **A real map.** About 10 by 10 km around Huise, Kruishoutem and Oudenaarde at full scale, with around 35,000 buildings placed from Flemish open data.
- **Driving and walking.** Get in and out of vehicles, switch between first and third person, damage your car, race, or share the screen with a second player.
- **A story.** 42 missions and over 1,700 spoken lines, all generated with open voice models.
- **Traffic, pedestrians and police** that react to what you do.

It is a crime story in the style of an open-world action game, with an illegal lab, theft and police chases. All characters, crimes and events are fictional. Names of real shops and cafés come from OpenStreetMap and only show where a business is; places where a crime happens in the story have made-up names.

## Cars

| | |
|---|---|
| ![Sports car interior](docs/v6-sport-in.jpg) | ![Family car interior](docs/v6-gezin-in.jpg) |
| ![Sports car](docs/v6-sport.jpg) | ![Family car](docs/v6-gezin.jpg) |

## Version 5

![Version 5](docs/game.jpg)

## How it was made

I'm Michiel Snoeck, a student in electromechanics and automation. I made this in December 2026 to find out how far one person can get with Claude Code. I decided what the game should be, played it and sent back what was wrong; Claude wrote the code and the automated play tests.

`index.html` and `data/` are the built game, version 6 preview. The game is built as one HTML file; `tools/split.py` moves its large data blocks to `data/`, because GitHub does not accept files over 100 MB. `v5/index.html` is the previous version, still in one file.

## Known limits

- Version 6 is a preview: it is still being worked on and has rough edges.
- After the download, version 6 takes about a minute to start on my laptop, and version 5 about 25 seconds.
- There are no touch controls, so it does not work on a phone.
- Tested on one Windows laptop, version 5 in Chrome and Edge, version 6 in Chrome. Firefox and Safari are untested.
- Where no street photo was available, facades and gardens are invented.

## Credits

- Roads, water and land use: © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), ODbL
- Buildings, roof heights, roof colours, paving, trees and land cover: Digitaal Vlaanderen (GRB, DHMV II, orthophotos, green map)
- Facade styles and road surfaces: based on street photos by Panoramax contributors, CC BY-SA 4.0
- Elevation: Mapzen, AWS Terrain Tiles
- People and part of their movements: [Microsoft Rocketbox](https://github.com/microsoft/Microsoft-Rocketbox), MIT, © 2020 Microsoft, modified
- Other movements: Open Motion Project, ACCAD, The Ohio State University, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/), modified
- Animals: Grab3D, CC0
- Photo textures, plant scans and shop window models in version 6: Poly Haven and ambientCG, CC0
- Voices: synthetic, made with Chatterbox (Resemble AI, MIT) from the CC0 Piper voices rdh, flemishguy and nathalie
- 3D engine: [three.js](https://threejs.org) r170, MIT, © three.js authors

The game code is © 2026 Michiel Snoeck, all rights reserved. The data above keeps its own licence.
