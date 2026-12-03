# Resident Evil 2 (PS1) for Archipelago

An [Archipelago](https://archipelago.gg) world for the original PlayStation release of Resident Evil 2, played on the
BizHawk emulator. Every item pickup in Leon's A scenario becomes a check, and the items you find can belong to anyone in
the multiworld.

> **Status: v0.1.0 pre-release.** Leon A on Normal difficulty is fully playable from start to finish. Expect rough edges,
> and please report anything that breaks.

## What's randomized

- **142 locations:** every item pickup Leon can reach in scenario A, from the gun shop to the train, including puzzle
  rewards (statues, the bookcase, the cogwheel panel), locked desks, safes and lockers.
- **The item pool** is the vanilla Leon A item set: keys, plugs, medals, jewels, weapons, weapon parts, ammo, herbs, sprays
  and ink ribbons. Keys keep their usual number of uses, and weapons keep their loaded ammo.
- **The Blue Card Key stays vanilla**, because the R.P.D. can't be explored without it.

### Logic

Generation guarantees the game can be finished. Logic covers:

- Every key door (Spade, Diamond, Heart, Club, Red Card, Umbrella Key Card, Down Key and more).
- The four plugs for the Sewers, both medals for the Factory, and both Red Jewels for the King Plug statue.
- Both Small Key desks (Lounge and Waiting Room 1F), so you can never be stranded by spending your only key.
- Puzzle rewards that need an item first: the Unicorn Medal statue, the cogwheel panel, the Fuse Case and the Weapon
  Storage Key.

### Things to know

- **The City is a point of no return.** You can't go back there once you reach the R.P.D., so pickups in the City never
  hold anything important.
- **Wesker's desk** (searched 50 times for Film D) never holds anything important.
- **Ada's section counts.** The shotgun shells Ada picks up in Construction Storage are a check, and Leon's Club Key
  hand-off from Ada is a check.
- **The turntable goes both ways.** Once you've beaten the turntable boss, you can ride the turntable back up from the
  lab, so items found below can still unlock things above.


## Known limitations

- **Leon A on Normal only.** The client does nothing in other scenarios or on other difficulties.
- **The Sub Machinegun and Flamethrower stay in their vanilla spots** and aren't part of the randomizer yet.
- **Every received item goes to the item box**, never straight to your inventory.
- **Your save file tracks received items.** Loading an older save makes the client deliver any items received after
  that save again, which is expected.

## Setup

### Requirements

- [Archipelago](https://github.com/ArchipelagoMW/Archipelago/releases/latest) 0.6.8 or newer.
- [BizHawk](https://tasvideos.org/BizHawk/ReleaseHistory) 2.11.1 or newer, using the Nymashock PlayStation core, with a
  PlayStation BIOS set up.
- `re2.apworld` from the [Releases](https://github.com/ZedixMaster/RE2_ApWorld/releases) page.

### Install

1. Install Archipelago.
2. Double-click `re2.apworld` to install it, or copy it into the `custom_worlds` folder of your Archipelago installation.

### Create your YAML

Save this as `RE2.yaml` (change the name), or use the template from the Releases page:

```yaml
name: YourName
game: Resident Evil 2
Resident Evil 2: {}
```

There are no game-specific options yet. The standard Archipelago options (such as `exclude_locations` and
`start_inventory`) work as usual.

### Generate and host

Resident Evil 2 is a custom world, so it can't be generated on the archipelago.gg website.

1. Put every player's YAML in the `Players` folder of your Archipelago installation.
2. Run **Generate** from the Archipelago Launcher. The game is written to the `output` folder.
3. Host it by uploading the output file at [archipelago.gg/uploads](https://archipelago.gg/uploads), or by running
   **Host** from the Launcher.

### Play

1. In BizHawk, load the disc image and start a **New Game: Leon, scenario A, Normal**.
2. Open the Archipelago Launcher and start the **BizHawk Client**.
3. In BizHawk, open **Tools > Lua Console** and load `connector_bizhawk_generic.lua` from the `data/lua` folder of your
   Archipelago installation.
4. In the BizHawk Client, connect to the server address and enter your slot name.

The client waits on the title screen and starts working once you're in the game. It also works if you connect partway
through a run: any pickups you already took are sent as checks.

## Reporting problems

Please open an [issue](https://github.com/ZedixMaster/RE2_ApWorld/issues) with your BizHawk Client log (in the
`logs` folder of your Archipelago installation), the seed's spoiler log if you have one, and where you were in the game.

## Credits

- Item IDs and names from [BioRand](https://github.com/IntelOrca/biorand) by Ted John (MIT License).
- Room names and pickup descriptions based on [Evil Resource](https://www.evilresource.com/resident-evil-2)'s maps.
- Built on Archipelago's BizHawk client.
