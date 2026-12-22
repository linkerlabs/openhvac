# How we test

We test with hardware in the loop: real boards, with the air conditioner simulated.

## Each assembled LinkerLabs board

On our test fixture:

1. **Power and rails.** The board is powered with overcurrent protection, and its supply and 3.3 V rails and current draw are
   checked.
2. **Flashing.** The firmware is written to the board.
3. **Identity.** The board's identity is signed for that chip, so Home Assistant can show the **Genuine** badge. The badge is
   a label, not a lock: self-built boards work the same.
4. **Serial link.** The board exchanges messages with a simulated air conditioner.

## The firmware

Update and rollback scenarios are run on a real board: updates between different builds, power cuts, a lost network and
images made to crash. The expected behaviour of every case is public:
[OTA bench cases](https://github.com/LinkerLabs/openhvac-firmware/blob/main/docs/indepth/ota_bench_cases.md).

## What this does not prove

- A simulated air conditioner is not a real unit. Timing, wiring and model differences can still show up.
- No model is recorded as tested yet. See [adding and testing models](adding-models.md).
- The RS485 board and Rev 1.1 are not built, so none of this covers them.
