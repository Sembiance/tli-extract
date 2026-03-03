# Extract Torchlight Infinite game data

Torchlight Infinite is a game based on Unreal Engine. This repo will give you the info needed to extract the game files.

## Step 1: Extract the AES key
You'll need to extract the AES key from the `torchlight_infinite.exe` binary in order to extract the `.pak` game files.

Use either [AESDumpster](https://github.com/GHFear/AESDumpster) or [AESDumpster-Linux](https://github.com/GHFear/AESDumpster-Linux) or another AES key extractor of your choice.

Run it with: `AESDumpster "/path/to/Torchlight Infinite/game/UE_game/Binaries/Win64/torchlight_infinite.exe"`

That'll produce a few possible keys, look for the one that starts with `0x4F17`

## Step 2: Extract the Unreal Engine PAK files
Now you need to use that AES key to extract the files from the `.pak` files.

There are various extractors out there that you could use. The most up to date is the C# library [CUE4Parse](https://github.com/FabianFG/CUE4Parse)

I wrote 2 helper programs in C# that use that library to extract the files. Find `ueListFiles` and `uerip` here: [https://github.com/Sembiance/uerip](https://github.com/Sembiance/uerip)

## Step 3: Decipher and decompile compiled LUA files 
The game uses LUA internally for things, which it compiles with a custom compiler and then encodes them. Included is a python script and a java JAR that will decipher and the decompile these files.

Run `python outToLua.py sourceFile.out` on all the `*.out` files in: `UE_game/Content/Script/Luac`
You should end up with some `.lua` files that you can now parse.

## Step 4: Decode protobuf files back to CSV
Up until SS7 a TON of game data was stored as `.csv` files in: `UE_game/Content/Script/Data/**/*.csv`

Unfortunately as of SS8 they no longer distribute `.csv` files and only include a binary serialized `.bin` of the original data.

It appears that they are using Google's protobuf to serialize the data, but they do not distribute the original `.proto` definitions. Without those, it's gonna be near impossible to extract the data going forward.

If you look at [SS7.tar.bz2](SS7.tar.bz2) you'll see both the `.csv` and corresponding `.bin` files. However in [SS8.tar.bz2](SS8.tar.bz2) only the `.bin` files are included. While you could reverse engineer the field types and field names from the SS7 data, any new data files in SS8 or coming in the future would have to be reverse engineered by hand.
