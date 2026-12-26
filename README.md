# Vlaamse Ring

An open-world driving game set in my home region in Flanders, Belgium. It runs in the browser, with no server behind it.

**[Play in English](https://snoeckmichiel-ctrl.github.io/vlaamse-ring/en/)** (Ring of Flanders) or **[in Dutch](https://snoeckmichiel-ctrl.github.io/vlaamse-ring/)** (Vlaamse Ring). Version 7, about 120 MB; you need a desktop computer with a dedicated graphics card.

With friends? [Online test version](https://snoeckmichiel-ctrl.github.io/vlaamse-ring/samen/) (in Dutch): up to 20 players in teams of two. Open the "Samen" tab, start a game and share the code. Everyone sees the same traffic, police, people, animals, birds and car damage, and other players are shown where they are now instead of where they were when the message left. Partners share police stars when they are close together, can swap cars, help each other in missions and replay finished missions from the computer in a bought house. Online games are saved in your browser: the host continues later with the same code and the others join again. Players usually connect directly to the one who starts the game, so they can see each other's IP address; a public PeerJS server and public STUN servers help them find each other. When a direct connection fails, the game data goes through a public MQTT broker (EMQX or HiveMQ), encrypted with a key derived from the game code.

Slower computer? [Version 5](https://snoeckmichiel-ctrl.github.io/vlaamse-ring/v5/) is a 20 MB download with simpler graphics.

![The church of Huise with its graveyard](docs/v7-kerk.jpg)

![The main character by a field at sunset](docs/v7-avond.jpg)

![Huise at night in the intro](docs/v7-nacht.jpg)

The English version has its own voices, signs and screens, and keeps its own saved game. Here is Claude as a character on an old PC in it:

![An old PC in a barn, with a live camera image and a chat with Claude](docs/v7-pc.jpg)

## What's in it

- **A real map.** About 10 by 10 km around Huise, Kruishoutem and Oudenaarde at full scale, with around 35,000 buildings placed from Flemish open data.
- **Driving and walking.** Get in and out of vehicles, switch between first and third person, damage your car, race, or share the screen with a second player.
- **A story.** 42 missions and over 1,700 spoken lines, in Dutch and in English, all generated with open voice models.
- **Traffic, pedestrians and police** that react to what you do.

It is a crime story in the style of an open-world action game, with an illegal lab, theft and police chases. All characters, crimes and events are fictional. Names of real shops and cafés come from OpenStreetMap and only show where a business is; places where a crime happens in the story have made-up names.

## Cars

Images from the development of version 6.

| | |
|---|---|
| ![Sports car interior](docs/v6-sport-in.jpg) | ![Family car interior](docs/v6-gezin-in.jpg) |
| ![Sports car](docs/v6-sport.jpg) | ![Family car](docs/v6-gezin.jpg) |

## Version 5

![Version 5](docs/game.jpg)

## How it was made

I'm Michiel Snoeck, a student in electromechanics and automation. I made this in December 2026 to find out how far one person can get with Claude Code. I decided what the game should be, played it and sent back what was wrong; Claude wrote the code and the automated play tests.

`index.html` (Dutch), `en/index.html` (English) and `data/` are the built game, version 7. Each version is built as one HTML file; `tools/split.py` moves the large data blocks to `data/`, which both share, because GitHub does not accept files over 100 MB. `v5/index.html` is version 5, still in one file.

## Known limits

- It is still being worked on and has rough edges.
- After the download, version 7 takes a minute to a minute and a half to start on my laptop, and version 5 about 25 seconds.
- The English voices were checked by speech recognition, not by a native speaker.
- There are no touch controls, so it does not work on a phone.
- Tested on one Windows laptop, version 5 in Chrome and Edge, version 7 in Chrome. Firefox and Safari are untested.
- Where no street photo was available, facades and gardens are invented.

## Credits

- Roads, water and land use: © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), ODbL
- Buildings, roof heights, roof colours, paving, trees and land cover: Digitaal Vlaanderen (GRB, DHMV II, orthophotos, green map)
- Facade styles and road surfaces: based on street photos by Panoramax contributors, CC BY-SA 4.0
- Trees: Groenkaart Vlaanderen 2024 (Agentschap voor Natuur en Bos), roadside trees (Agentschap Wegen en Verkeer) and Biologische Waarderingskaart (INBO), modified
- Land use: Departement Omgeving, Vlaanderen
- Hair: after an idea from Humanoit, MIT, © 2026 Avetis Zakharyan and Humanoit contributors
- Elevation: Mapzen, AWS Terrain Tiles
- People and part of their movements: [Microsoft Rocketbox](https://github.com/microsoft/Microsoft-Rocketbox), MIT, © 2020 Microsoft, modified
- Other movements: Open Motion Project, ACCAD, The Ohio State University, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/), modified
- Animals: Grab3D, CC0
- Photo textures, plant scans and shop window models: Poly Haven and ambientCG, CC0
- Voices: synthetic, made with Chatterbox (Resemble AI, MIT) from the CC0 Piper voices rdh, flemishguy and nathalie
- 3D engine: [three.js](https://threejs.org) r170, MIT, © three.js authors

The game code is © 2026 Michiel Snoeck, all rights reserved. The data above keeps its own licence.
