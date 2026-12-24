# Vlaamse Ring

An open-world driving game set in my home region in Flanders, Belgium. It runs in the browser, from a single HTML file, with no server behind it.

**[Play it in your browser](https://snoeckmichiel-ctrl.github.io/vlaamse-ring/)** (version 6 preview, 70 MB; you need a desktop computer with a dedicated graphics card)

Slower computer? [Version 5](https://snoeckmichiel-ctrl.github.io/vlaamse-ring/v5/) is a 20 MB download with simpler graphics.

![Wide road with trees in the sun](docs/v6-weg.jpg)

![Square by the river Scheldt](docs/v6-plein.jpg)

*Both from the development version of version 6.*

The game and its voices are in Dutch.

## What's in it

- **A real map.** About 10 by 10 km around Huise, Kruishoutem and Oudenaarde at full scale, with around 35,000 buildings placed from Flemish open data.
- **Driving and walking.** Get in and out of vehicles, switch between first and third person, damage your car, race, or share the screen with a second player.
- **A story.** 24 missions with two endings and 1,349 spoken lines, all generated with open voice models.
- **Traffic, pedestrians and police** that react to what you do.

It is a crime story in the style of an open-world action game, with an illegal lab, theft and police chases. All characters and businesses are fictional.

## In development

These cars and interiors are being finished and may not be in the playable preview yet.

| | |
|---|---|
| ![Classic car interior](docs/v6-stuur-oldtimer.jpg) | ![Family car interior](docs/v6-stuur-hatch.jpg) |
| ![Classic car](docs/v6-oldtimer.jpg) | ![Sports car](docs/v6-super.jpg) |

## Version 5

![Version 5](docs/game.jpg)

## How it was made

I'm Michiel Snoeck, a student in electromechanics and automation. I made this in December 2026 to find out how far one person can get with Claude Code. I decided what the game should be, played it and sent back what was wrong; Claude wrote the code and the automated play tests.

`index.html` is the complete built game, version 6 preview. `v5/index.html` is the previous version.

## Known limits

- Version 6 is a preview: it is still being worked on and has rough edges.
- After the download, version 6 takes about 45 seconds to start on my laptop, and version 5 about 25 seconds.
- There are no touch controls, so it does not work on a phone.
- Tested on one Windows laptop, version 5 in Chrome and Edge, version 6 in Chrome. Firefox and Safari are untested.
- Where no street photo was available, facades and gardens are invented.

## Credits

- Roads, water and land use: © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), ODbL
- Buildings, roof heights, roof colours, paving and trees: Digitaal Vlaanderen (GRB, DHMV II, orthophotos)
- Facade styles and road surfaces: based on street photos by Panoramax contributors, CC BY-SA 4.0
- Elevation: Mapzen, AWS Terrain Tiles
- Photo textures and plant scans in version 6: Poly Haven and ambientCG, CC0
- Voices: synthetic, made with Chatterbox (Resemble AI, MIT) from the CC0 Piper voices rdh, flemishguy and nathalie
- 3D engine: [three.js](https://threejs.org) r170, MIT, © three.js authors

The game code is © 2026 Michiel Snoeck, all rights reserved. The data above keeps its own licence.
