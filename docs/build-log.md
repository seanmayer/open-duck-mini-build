# Build Log

This log captures the project as it happens: purchases, prints, mistakes, fixes, calibration notes, and software experiments.

## 2026-08-03 - Repository Scaffold

Status: Phase 1 workshop documentation started.

Notes:

- Created the initial documentation structure for the Open Duck Mini build journal.
- Recorded the Phase 1 workshop tools and consumables discussed so far.
- Added placeholders for photos, CAD modifications, scripts, and BOM tracking.
- Kept attribution to the upstream Open Duck Mini project without copying upstream files.

Next:

- Add photos of the Phase 1 tools.
- Review the official Open Duck Mini BOM.
- Build a Phase 2 shopping list for servos, electronics, power, bearings, and remaining hardware.

## 2026-08-05 - Phase 1 Inventory Photos

Status: Phase 1 physical inventory photographed and added to the repository.

What changed:

- Added photos for the soldering station, wire stripper, calipers, heat-set inserts, screw assortment, solder, desoldering tools, tweezers, heat shrink, silicone wire, and cable ties.
- Updated the Phase 1 workshop notes with the exact purchased items visible in the inventory photos.
- Expanded the Phase 1 checklist so it can be used as a more accurate local inventory.

What I learned:

- The workshop is now ready for printing, fitting, soldering, and basic electrical prep.

Next:

- Begin printing low-risk PLA parts and record progress in `docs/printing-progress.md`.

## 2026-08-06 - First Leg Spacers Printed

Status: First Open Duck Mini printed parts completed.

What changed:

- Printed all four `leg_spacer.stl` parts.
- Added the leg spacer photo to `photos/printing/legs/`.
- Marked `leg_spacer.stl` complete in the printing progress tracker.

What I learned:

- The project has moved from workshop setup into real robot part production.

Problems:

- Print settings beyond PLA and 15% infill were not recorded for this batch.

Next:

- Check the leg spacer holes and cleanup quality before printing the next batch.

## 2026-08-11 - PLA Foot Parts Printed

Status: First full foot batch printed in PLA.

What changed:

- Printed `foot_side.stl` x2.
- Printed `foot_top.stl` x2.
- Printed `foot_bottom_pla.stl` x2.
- Added foot print photos to `photos/printing/feet/`.
- Marked the PLA foot parts complete in the printing progress tracker.

What I learned:

- The feet can now be dry-fitted before deciding whether TPU foot bottoms are needed later.

Problems:

- Print settings beyond PLA and 15% infill were not recorded for this batch.

Next:

- Dry fit the printed foot parts, clean up holes if needed, and continue with the next leg components.

## 2026-08-12 - Feet Dry Fit

Status: PLA feet dry-fitted without TPU bottoms.

What changed:

- Dry-fitted the printed `foot_side.stl`, `foot_top.stl`, and `foot_bottom_pla.stl` parts.
- Added the dry-fit photo to `photos/printing/feet/`.
- Updated the printing tracker to record that TPU bottoms are still deferred for later.

What I learned:

- The printed PLA foot parts line up well enough to assemble as a dry fit.

Problems:

- TPU bottoms, foot switches, and motors are still missing, so this is not the final foot assembly.

Next:

- Keep the feet as a reference assembly and continue printing the next leg components.

## 2026-08-12 - Knee-To-Ankle Sheets Printed

Status: Main knee-to-ankle sheet batch completed.

What changed:

- Printed `knee_to_ankle_left_sheet.stl` x4.
- Printed `knee_to_ankle_right_sheet.stl` x4.
- Added the leg sheet photo to `photos/printing/legs/`.
- Marked both knee-to-ankle sheet entries complete in the printing progress tracker.

What I learned:

- The leg print batch is now moving beyond small test pieces into the repeated structural parts.

Problems:

- Fit check with the leg spacers, motor mounts, and hardware is still pending.

Next:

- Print `roll_motor_bottom.stl` x2 and `roll_motor_top.stl` x2, then start checking the leg subassembly fit.

## 2026-08-13 - Roll Motor Mounts Printed

Status: Roll motor top and bottom parts printed.

What changed:

- Printed `roll_motor_top.stl` x2.
- Printed `roll_motor_bottom.stl` x2 after orientation/support issues on earlier attempts.
- Added roll motor print and cleanup photos to `photos/printing/legs/`.
- Marked both roll motor entries complete in the printing progress tracker.
- Updated README progress to include the new printed parts.

What I learned:

- `roll_motor_bottom.stl` needs careful orientation and gentle support removal because the geometry is easy to damage.

Problems:

- Support removal was rough on `roll_motor_bottom.stl`; the parts still need fit-checking before final use.

Next:

- Print `left_roll_to_pitch.stl` x1 and `right_roll_to_pitch.stl` x1.

## 2026-08-14 - Trunk Top And Bottom Printed

Status: Main trunk pieces printed.

What changed:

- Printed `trunk_bottom.stl` x1.
- Printed `trunk_top.stl` x1.
- Added trunk print photos to `photos/printing/trunk/`.
- Marked both trunk entries complete in the printing progress tracker.
- Updated README progress to include the trunk pieces.

What I learned:

- The build is now moving from repeated leg parts into the central torso structure.

Problems:

- Fit check with the leg assemblies, servos, controller board, Raspberry Pi, and wiring is still pending.

Next:

- Roll-to-pitch parts completed later on 2026-08-14; print the neck sheets next.

## 2026-08-14 - Roll-To-Pitch Parts Printed

Status: Left and right roll-to-pitch parts printed.

What changed:

- Printed `left_roll_to_pitch.stl` x1.
- Printed `right_roll_to_pitch.stl` x1.
- Added roll-to-pitch photos to `photos/printing/legs/`.
- Corrected the previously misplaced roll-to-pitch side-view photo so it is linked from the right print entry.
- Marked both roll-to-pitch entries complete in the printing progress tracker.
- Updated README progress to include the completed leg print group.

What I learned:

- The required leg print group is now complete enough for dry fitting and later servo checks.

Problems:

- Fit check with the servos and hardware is still pending.

Next:

- Print `neck_left_sheet.stl` x1 and `neck_right_sheet.stl` x1.

## 2026-08-14 - Neck Sheets Printed

Status: Neck sheets printed and screw holes checked.

What changed:

- Printed `neck_left_sheet.stl` x1.
- Printed `neck_right_sheet.stl` x1.
- Added the neck sheet photo to `photos/printing/neck/`.
- Marked both neck sheet entries complete in the printing progress tracker.
- Updated README progress to include the neck sheets.

What I learned:

- These parts are not perfect cosmetically, but the screw holes were checked and should work for now.

Problems:

- Rough areas around some holes and cut-outs should be watched during final neck/head fit checking.

Next:

- Print `head_pitch_to_yaw.stl` x1 and `head_yaw_to_roll.stl` x1.

## 2026-08-14 - Head Pitch/Yaw Linkage Printed

Status: First head linkage parts printed.

What changed:

- Printed `head_pitch_to_yaw.stl` x1.
- Printed `head_yaw_to_roll.stl` x1.
- Added the head linkage photos to `photos/printing/head/`.
- Marked both head linkage entries complete in the printing progress tracker.
- Updated README progress to include the first head parts.

What I learned:

- The build has moved from neck support pieces into the head mechanism.

Problems:

- Fit check with the neck sheets, head roll mount, head servos, and hardware is still pending.

Next:

- Print `head_roll_mount.stl` x1 and `head_bot_sheet.stl` x1.

## 2026-08-14 - Head Roll Mount And Bottom Sheet Printed

Status: Head support parts printed.

What changed:

- Printed `head_roll_mount.stl` x1.
- Printed `head_bot_sheet.stl` x1.
- Added the head support photos to `photos/printing/head/`.
- Marked both head support entries complete in the printing progress tracker.
- Updated README progress to include these head parts.

What I learned:

- Most of the head mechanism support pieces are now printed; the larger head shell is the next main print.

Problems:

- Fit check with the head shell, head servos, neck linkage, and hardware is still pending.

Next:

- Print `head.stl` x1.

## 2026-08-15 - Head Shell Printed

Status: Main head shell printed.

What changed:

- Printed `head.stl` x1.
- Added the head shell photo to `photos/printing/head/`.
- Marked the head shell complete in the printing progress tracker.
- Updated README progress to include the new head print.

What I learned:

- The upper-body print set is now far enough along that the head details are the next logical small batch.

Problems:

- Fit check with the head bottom sheet, head roll mount, head servos, antenna holders, eyes, and hardware is still pending.

Next:

- Print `left_antenna_holder.stl` x1, `right_antenna_holder.stl` x1, `left_eye.stl` x1, and `right_eye.stl` x1.

## 2026-08-15 - Head Details Printed

Status: Required head print group completed.

What changed:

- Printed `left_antenna_holder.stl` x1.
- Printed `right_antenna_holder.stl` x1.
- Printed `left_eye.stl` x1.
- Printed `right_eye.stl` x1.
- Added the antenna holder and eye photos to `photos/printing/head/`.
- Marked the four head detail parts complete in the printing progress tracker.
- Updated README progress to include the completed head group.

What I learned:

- The required head print group is now complete, so the next useful batch is the body/cache pieces.

Problems:

- Fit check with the head shell, head bottom sheet, head servos, antenna hardware, and eye mounting hardware is still pending.

Next:

- Print `left_cache.stl` x1 and `right_cache.stl` x1, then continue into the body panels.

## 2026-08-16 - Left And Right Cache Pieces Printed

Status: First body/cache pieces printed.

What changed:

- Printed `left_cache.stl` x1.
- Printed `right_cache.stl` x1.
- Added the cache piece photos to `photos/printing/body/`.
- Marked both cache parts complete in the printing progress tracker.
- Updated README progress to include the new body pieces.

What I learned:

- Support contact areas on these cosmetic body pieces may need sanding and cleaning before they look acceptable.
- The finish is not ideal, but these areas should be fine to paint over later.

Problems:

- Support cleanup left some visible finish issues.
- Final fit with the body panels, trunk pieces, hardware, and electronics is still pending.

Next:

- Print `body_front.stl` x1, then continue with `body_middle_bottom.stl` and `body_middle_top.stl`.

## 2026-08-16 - Body Front Panel Printed

Status: Body front panel printed.

What changed:

- Printed `body_front.stl` x1.
- Added the body front photo to `photos/printing/body/`.
- Marked the body front panel complete in the printing progress tracker.
- Updated README progress to include the new body panel.

What I learned:

- The body print group is now underway beyond the cache pieces.

Problems:

- Final fit with the cache pieces, middle body panels, body back, trunk pieces, hardware, and electronics is still pending.

Next:

- Print `body_middle_bottom.stl` x1 and `body_middle_top.stl` x1.

## 2026-08-17 - Body Middle Bottom Panel Printed

Status: Body middle bottom panel printed.

What changed:

- Printed `body_middle_bottom.stl` x1.
- Added the body middle bottom photo to `photos/printing/body/`.
- Marked the body middle bottom panel complete in the printing progress tracker.
- Updated README progress to 41 / 49 required printed parts.

What I learned:

- The middle body shell is now underway, with the top panel still remaining.

Problems:

- Final fit with the body middle top, body back, battery lid, trunk pieces, hardware, servos, and electronics is still pending.

Next:

- Print `body_middle_top.stl` x1, then continue with `body_back.stl`.

## 2026-08-18 - Body Middle Top Panel Printed

Status: Body middle top panel printed.

What changed:

- Printed `body_middle_top.stl` x1.
- Added the body middle top photo to `photos/printing/body/`.
- Marked the body middle top panel complete in the printing progress tracker.
- Updated README progress to 42 / 49 required printed parts.

What I learned:

- Both middle body panels are now printed, so the main body shell is close to the final printed pieces.

Problems:

- Final fit with the body back, battery lid, trunk pieces, hardware, servos, and electronics is still pending.

Next:

- Print `body_back.stl` x1, then continue with `battery_pack_lid.stl`.

## 2026-08-18 - Body Back Panel Printed

Status: Body back panel printed.

What changed:

- Printed `body_back.stl` x1.
- Added the body back photo to `photos/printing/body/`.
- Marked the body back panel complete in the printing progress tracker.
- Updated README progress to 43 / 49 required printed parts.

What I learned:

- The main body shell print group is almost complete.

Problems:

- Final fit with the battery lid, trunk pieces, hardware, servos, and electronics is still pending.

Next:

- Battery pack lid completed later on 2026-08-18; continue with the remaining accessory prints.

## 2026-08-18 - Battery Pack Lid Printed

Status: Battery pack lid printed.

What changed:

- Printed `battery_pack_lid.stl` x1.
- Added the battery pack lid photo to `photos/printing/body/`.
- Marked the battery pack lid complete in the printing progress tracker.
- Updated README progress to 44 / 49 required printed parts.

What I learned:

- The required body print group is now complete.

Problems:

- Final fit with the body shell, trunk pieces, hardware, servos, battery holder, and power wiring is still pending.

Next:

- Accessory prints completed later on 2026-08-18; print the optional TPU foot bottoms next.

## 2026-08-18 - Accessory Prints Completed

Status: Remaining required accessory prints completed.

What changed:

- Printed `bulb.stl` x1.
- Printed `flash_light_module.stl` x1.
- Printed `flash_reflector_interface.stl` x1.
- Printed `speaker_interface.stl` x1.
- Printed `speaker_stand.stl` x1.
- Added accessory photos to `photos/printing/accessories/`.
- Marked all required accessory prints complete in the printing progress tracker.
- Updated README progress to 49 / 49 required printed parts.

What I learned:

- The required STL print checklist is complete.
- Only the optional TPU foot bottoms remain from the print guide.

Problems:

- Final fit with hardware, electronics, speaker parts, flash parts, and TPU foot bottoms is still pending.

Next:

- Print `foot_bottom_tpu.stl` x2 in TPU at 40% infill.
- Begin final fit checks while the robot-specific hardware arrives.

## 2026-08-18 - TPU Foot Bottoms Printed

Status: Optional TPU foot bottoms printed.

What changed:

- Printed `foot_bottom_tpu.stl` x2.
- Added the TPU foot bottom photo to `photos/printing/feet/`.
- Marked the optional TPU foot bottoms complete in the printing progress tracker.
- Updated README progress to show the full printing phase complete, including the TPU feet.

What I learned:

- TPU is much harder to remove from the print plate than PLA.
- A release layer, such as glue stick or Bambu liquid glue, should help on future TPU prints.

Problems:

- TPU had very strong bed adhesion, so the parts should be inspected before final foot assembly.

Next:

- Fit the TPU bottoms to the PLA feet.
- Begin final fit checks and hardware preparation while electronics and servos arrive.

## 2026-08-19 - Foot Micro Switches Arrived

Status: Foot contact switches received.

What changed:

- Received 4 x SS-10 style micro switches with pin plungers.
- Added the switch photo to `photos/hardware/`.
- Added a hardware sourcing tracker for robot-specific parts.
- Updated README hardware sourcing progress.

What I learned:

- These switches are SPDT, so the terminals should be checked before wiring to identify common, normally open, and normally closed.
- The printed feet can now be checked against the actual switch bodies and plunger travel.

Problems:

- Final fit in the foot assemblies is still pending.
- Switch wiring is not started yet.

Next:

- Test-fit the switches in the foot assemblies.
- Use a multimeter continuity check to identify the switch terminals before soldering.
- Continue tracking incoming servos and electronics as they arrive.

## 2026-08-19 - Battery Order Arrived

Status: First power hardware received.

What changed:

- Received the Nitecore Intellicharger NEW i2 battery charger.
- Received 2 x P30B 18650 Li-ion cells.
- Added battery order photos to `photos/hardware/`.
- Updated the hardware sourcing tracker with the received charger and cells.
- Updated README hardware sourcing progress.

What I learned:

- Battery sourcing has started, but the charger and cells are only part of the power system.
- The robot still needs a confirmed in-robot power path before the batteries are connected.

Problems:

- BMS/protection, regulator, battery holder, switch, and power wiring still need to be confirmed.

Next:

- Check each cell voltage with a multimeter.
- Store the cells safely until assembly.
- Do not wire the cells into the robot until the BMS/protection, regulator, switch, and wiring plan are confirmed.

## 2026-08-21 - Second Hardware Batch Arrived

Status: Motion, mechanical, wiring, and additional power parts received.

What changed:

- Received a multi-pack of SG90 9g micro servos with horns and mounting hardware.
- Received 20 x 8 x 22 x 7 mm bearings.
- Received 2 x 2S 18650 battery holders with leads.
- Received a 2-7S-input UBEC rated for a regulated 5V 5A output.
- Received 12 pairs of XT30 connectors with heat-shrink tubing.
- Received a kit of DC barrel plug/socket screw-terminal adapters.
- Received red and black power wire.
- Received 5 ml of Loctite 243 medium-strength threadlocker.
- Added all eight arrival photos to `photos/hardware/` and updated the sourcing tracker, workshop checklist, roadmap, and README.

What I learned:

- The smaller motion hardware and several mechanical and wiring items are now available for fit checks and bench testing.
- The new UBEC can provide a 5V rail, but it does not replace the battery BMS/protection or main power switch.
- The battery holders are passive components and must not be treated as battery protection.

Problems:

- The BMS/protection and main power switch are still outstanding, so the 18650 cells must remain disconnected from the robot.
- The wire gauge, DC barrel dimensions, connector polarities, bearing fit, and servo operation still need to be verified.

Next:

- Test-fit and bench-test the SG90 servos and bearings.
- Verify the UBEC output, battery-holder wiring, wire gauge, and connector polarity with a multimeter before making power leads.
- Keep the cells out of the holders until the protected, switched power path is fully confirmed.

## 2026-08-23 - Power Protection And Raspberry Pi Support Parts Arrived

Status: Additional power-protection and bench-setup parts received.

What changed:

- Received four 2S BMS/protection boards marked for 4.2V / 8.4V packs and labelled 20A.
- Received a UK mains DC barrel power adapter.
- Received a 4K/UHD HDMI cable for Raspberry Pi display/setup work.
- Received a GeekPi 13-piece 40-pin GPIO header kit.
- Added arrival photos and updated the hardware tracker, roadmap, and README.

What I learned:

- The BMS boards are physically available, but their printed rating is not enough to establish safe use in this robot; their wiring, protection functions, and continuous-current capability must still be checked.
- The GPIO kit gives options for the future Raspberry Pi, but does not replace the still-outstanding Pi itself.

Problems:

- The DC adapter label is not visible in the arrival photo, so its output voltage, polarity, connector size, and current rating are unconfirmed.
- The main battery power switch is still outstanding.

Next:

- Confirm the BMS terminal mapping and suitability for the planned 2S battery pack before connecting cells.
- Measure the DC adapter output and polarity with a multimeter before connecting it to electronics.
- Keep the cells disconnected until the protected, switched power path is fully confirmed.

## 2026-08-24 - Rear-Panel Battery Holder Fit Check

Status: Replacement holder ordered; no battery cells installed and no power wiring started.

What changed:

- Test-fitted the original 2S holder against the printed rear battery panel.
- Found that its outer casing does not fit the intended mounting area.
- Ordered a compact replacement 2S holder rather than spending additional time and filament on a custom printed holder.
- Kept the separate 2S BMS/protection board as the planned pack-protection component.

What I learned:

- The rear panel needs a compact holder; mechanical fit needs to be checked before any cells or wiring are added.
- A holder supplies the physical cell contacts, while the separate BMS still needs the pack negative, cell midpoint, and pack positive connections.

Problems:

- The replacement holder has not arrived, so its exact fit, contacts, and access to the BMS midpoint remain unverified.
- The main power switch and final protected wiring plan are still outstanding.

Next:

- Measure and test-fit the replacement holder on arrival with no cells installed.
- Confirm its 2S series arrangement and BMS connection points before soldering.
- Keep the cells disconnected until the complete protected and switched power path is verified.

## 2026-08-24 - Main Servo Delivery Checked

Status: Received and visually counted; installation and power-on testing have not started.

What changed:

- Received 14 Feetech STS3215 serial bus servos marked 7.4V and 1:345.
- Confirmed that each servo arrived with its cable, horn/disc, mounting screws, and centre screw.

Next:

- Keep every servo's accessories together and label the units before assembly.
- Begin mechanical dry fitting into the printed body, limbs, and head parts.
- Do not permanently install horns/discs or power the servos until they can be centred with the final controller and verified power setup.

## 2026-08-25 - IMU Delivery Checked

Status: Received; not mounted or wired.

What changed:

- Received the BNO055 IMU breakout with loose header pins.

Next:

- Confirm the required orientation, pinout, and I2C wiring before mounting it.
- Leave the header pins unsoldered until the mounting and wiring approach is confirmed.

## 2026-08-25 - Main Power Switch Delivery Checked

Status: Received; not installed or wired.

What changed:

- Received the panel-mount ON/OFF main power switch with its supplied leads and crimp connectors.

Next:

- Confirm the switch terminals, current rating, mounting fit, and wire polarity with a multimeter before installation.
- Keep the cells disconnected until the BMS and complete protected, switched power path are verified.

## 2026-08-26 - Compact Battery Holder Fitted to Replacement Rear Panel

Status: Holder received and mechanically fit-checked; no cells installed and no power wiring started.

What changed:

- Received the compact replacement 2S 18650 battery holder and confirmed that it fits the rear-panel mounting area.
- Reprinted the rear/body back panel after the earlier panel broke during an attempted fit of the oversized original holder.
- Recorded that the earlier panel had a weak section where the print changed from one PLA filament to another; the oversized holder applied the force, but the filament-change weakness was the reason the panel failed.

What I learned:

- Test-fit bought components before committing to wiring or final assembly.
- Avoid changing PLA filament partway through a structurally important print where possible, especially around stressed mounting features.

Next:

- Secure the holder in the replacement rear panel and inspect the contacts and lead routing with no cells installed.
- Verify the holder's 2S series arrangement and the BMS sense-wire connection points before soldering or installing cells.
- Keep the cells disconnected until the complete protected, switched power path is verified.

## 2026-08-29 - 2S Power Pack Wiring Completed

Status: Power-pack subassembly completed and end-to-end switched output verified.

What changed:

- Assembled the 2S 18650 battery pack in the compact holder.
- Connected the battery holder to the 2S 20A BMS.
- Added the cell midpoint connection to the BMS.
- Mounted the BMS inside the printed battery enclosure.
- Installed and wired the rocker power switch.
- Wired the USB-C charging board using its BAT and GND pads.
- Connected the 5V / 5A UBEC.
- Created 7.4V power branches for the UBEC and the future motor-controller supply.
- Completed the main power-pack wiring.
- Added completion photo: [power-pack-complete-2026-08-29.jpg](../photos/hardware/power-pack-complete-2026-08-29.jpg).

Wiring recorded:

- Battery negative -> BMS 0V.
- Cell midpoint -> BMS 4.2V.
- Battery positive -> BMS 8.4V.
- BMS P+ -> positive 7.4V rail.
- BMS P- -> rocker switch -> negative 7.4V rail.
- 7.4V rails branch to the UBEC and motor-controller supply.
- UBEC converts the battery supply to regulated 5V.
- USB-C charging board is wired using BAT and GND.

Testing:

- Confirmed each 18650 cell measured approximately 3.5V.
- Confirmed total series voltage measured approximately 7V.
- Confirmed the BMS midpoint measured approximately one-cell voltage.
- Tested rocker switch using multimeter continuity mode.
- Switch ON -> continuity.
- Switch OFF -> open circuit.
- UBEC output with switch ON -> approximately 5V.
- UBEC output with switch OFF -> 0V.
- End-to-end switched power operation successfully verified.

Challenges:

- Identifying the correct BMS battery and output connections.
- Understanding why a 2S BMS requires a midpoint connection.
- Finding the physical midpoint of the two series-connected cells.
- Learning how the positive and negative power rails branch to multiple loads.
- Learning how to make 1-to-2/Y wire splices.
- Improving wire stripping, tinning, and soldering technique.
- Determining the correct USB-C charger solder pads.
- Getting reliable multimeter probe contact on small solder joints.
- Encountered misleading BMS output voltage readings while probing.
- Battery-holder contact briefly caused the pack to appear as approximately one-cell voltage until the cell was reseated.

What I learned:

- A 2S battery is two cells connected in series.
- The BMS monitors the individual cells using the midpoint connection.
- BMS voltage labels represent the corresponding node voltages at full charge.
- The BMS provides battery protection rather than voltage regulation.
- The UBEC converts the variable 2S battery voltage into a stable 5V supply.
- The UBEC and motor controller are powered in parallel from the 7.4V rails.
- The rocker switch interrupts the negative power path.
- Pre-tinning stranded wires can make PCB soldering easier.
- Soldered Y-splices can create simple power-distribution branches.
- Functional end-to-end voltage testing is useful alongside individual connection testing.

Safety:

- Removed both 18650 cells before soldering.
- Avoided soldering directly to the 18650 cells.
- Checked polarity before connecting components.
- Used the multimeter to verify voltages before progressing.
- Avoided bridging adjacent BMS pads with multimeter probes.
- Continue removing the batteries when the unfinished robot is not being worked on.

Current status:

- Power-pack assembly complete.
- Battery series configuration verified.
- BMS wiring complete.
- Power switch working.
- USB-C charger board wired.
- UBEC connected and producing the expected 5V.
- Switched 5V output successfully tested.
- Raw 7.4V branch prepared for the motor electronics.

Next:

- Verify USB-C charging operation in a controlled test.
- Continue assembly of the RoboDuck Mini electronics.
- Connect the 7.4V supply to the motor-control system when ready.
- Connect the regulated 5V supply to the appropriate electronics.
- Continue checking polarity and voltage before connecting each new subsystem.

## 2026-09-06 - Servo Controller Bench Setup Planned

Status: Next electronics step planned; not wired or tested yet.

What changed:

- Confirmed that the Waveshare serial bus servo driver boards are the intended interface for the STS3215 serial bus servos.
- Recorded that two controller boards are enough for the 14 servos because the STS3215 servos share a serial bus and each servo is addressed by its own ID.
- Chose a laptop-first approach for initial servo ID programming, rather than starting on the Raspberry Pi, to keep the Pi setup clean and make driver/software testing easier.
- Confirmed that the UBEC's servo-style output connector is the regulated 5V output and is not the correct power feed for the STS3215 servo motor rail.

Planned wiring:

- Splice a new red/black branch from the switched 7.4V output rail between the BMS/power switch and the UBEC input.
- Feed this switched 7.4V branch into the Waveshare controller power input, preferably using the green screw terminal for the first bench test.
- Keep the UBEC branch separate: the UBEC remains for regulated 5V electronics power, not STS3215 servo power.
- Connect the Waveshare controller to the laptop over USB for data/control.
- Connect one STS3215 servo to the controller for the first ID check/programming test.

Safety checks before connecting a servo:

- Remove the 18650 cells while making the splice or changing power wiring.
- With no servo connected, switch the pack on and measure at the Waveshare controller input.
- Confirm the red wire is positive and the black wire is negative.
- Confirm the controller input reads approximately the current 2S pack voltage, expected around 7.0-8.4V depending on cell charge.
- Switch the pack off and confirm the controller input drops to 0V.
- Only connect one servo after the input voltage and polarity are confirmed.

Next:

- Make the switched 7.4V branch for the Waveshare controller.
- Bench-test the controller with one STS3215 servo from the laptop.
- Read or assign the first servo ID.
- Label each servo physically before moving to the next one.
- Build a servo ID map before final mechanical installation.

## 2026-09-14 - Servo Controller Power Wires Prepared

Status: Wiring preparation started; no soldering or power-on test performed yet.

What changed:

- Started the next electronics step after the completed power pack.
- Prepared the red/black wires for the Waveshare serial bus servo driver board power connection.
- The planned connection remains a switched 7.4V branch from the power-pack output rail before the UBEC input.
- Soldering the branch into the power-pack wiring is planned for the next work session.

Notes:

- Progress was limited today because last week was spent hacking the media wall lights.
- This is preparation only: the Waveshare controller has not yet been connected to the 7.4V rail.
- The UBEC 5V output remains separate and should not be used for STS3215 servo motor power.

Next:

- Remove the 18650 cells before soldering the new branch.
- Solder the red/black branch into the switched 7.4V output rail between the BMS/power switch and the UBEC input.
- Connect the new branch to the Waveshare controller power input.
- With no servo connected, use the multimeter to confirm polarity and approximately 7.0-8.4V at the controller input.
- After the voltage check passes, connect one STS3215 servo and use the laptop over USB for the first ID check/programming test.

## 2026-09-16 - Servo Controller 7.4V Branch Spliced And Voltage Checked

Status: Switched 7.4V branch for the Waveshare servo controller has been spliced and voltage checked; controller and servo have not been powered from it yet.

What changed:

- Soldered/spliced the new red/black branch intended to feed the Waveshare serial bus servo driver board.
- The branch comes from the switched 7.4V output rail between the BMS/power switch path and the UBEC input.
- Checked the branch with a multimeter and confirmed it is carrying voltage correctly.
- Measured 7.03V across the positive and negative branch wires.
- Added voltage-check photo: [servo-controller-7v-branch-test-2026-09-16.jpg](../photos/hardware/servo-controller-7v-branch-test-2026-09-16.jpg).

What I learned:

- The new branch is carrying the same partially charged 2S pack voltage expected from the power-pack output.
- A positive multimeter reading confirms the branch polarity is correct at the free wire ends.
- This is a good stopping point before introducing the Waveshare controller or any servo load.

Safety:

- Stopped after proving the branch voltage rather than immediately connecting the controller or a servo.
- The branch still needs to be checked again at the Waveshare controller input after it is connected to the screw terminal.
- No STS3215 servo should be connected until the controller input voltage and polarity are confirmed with the board powered.

Next:

- Connect the new branch to the Waveshare controller power input.
- With no servo attached, switch the pack on and verify the controller input reads approximately 7.0-8.4V with correct polarity.
- Switch the pack off and confirm the controller input drops to 0V.
- If the controller-side voltage check passes, connect one STS3215 servo and begin the laptop-based ID/programming test.

## 2026-09-18 - Waveshare Servo Controller Connected

Status: The Waveshare serial bus servo controller has been connected to the prepared switched 7.4V branch. Servo connection and USB control testing are still outstanding.

What changed:

- Connected the prepared red/black 7.4V branch to the motor-control/servo-controller board.
- Added a progress photo: [servo-controller-connected-2026-09-18.jpg](../photos/hardware/servo-controller-connected-2026-09-18.jpg).

Safety and verification:

- The branch was previously checked at 7.03V with correct polarity before this connection.
- Keep the battery pack switched off while changing wiring, and recheck polarity and controller-input voltage before attaching a servo.
- Do not use the UBEC 5V output to power the STS3215 servo bus.

Next:

- With no servo attached, switch on and verify the voltage at the Waveshare controller input.
- Connect the laptop by USB and test detection/control with one STS3215 servo at a time.

## 2026-09-20 - Raspberry Pi Zero 2 W Received

Status: The Raspberry Pi Zero 2 W has arrived and is now logged as received. Robot runtime setup has not started yet.

What changed:

- Recorded receipt of the Raspberry Pi Zero 2 W for the stock robot runtime.
- Added arrival photos: [raspberry-pi-zero-2w-arrival-2026-09-20.jpg](../photos/hardware/raspberry-pi-zero-2w-arrival-2026-09-20.jpg) and [raspberry-pi-zero-2w-arrival-2026-09-20-2.jpg](../photos/hardware/raspberry-pi-zero-2w-arrival-2026-09-20-2.jpg).

Notes:

- The laptop remains the preferred host for the first Waveshare servo-controller and STS3215 ID tests.
- The Pi can be set up after the controller bench test, once the microSD card and required runtime items are confirmed.

Next:

- Confirm the Pi and microSD card contents.
- Set up Raspberry Pi OS and the robot runtime when ready.

## 2026-09-20 - First STS3215 Servo Pinged

Status: The first STS3215 servo responded successfully through the Waveshare controller and was confirmed at ID 1. The bench test is paused safely for today.

What changed:

- Added a read-only Python ping tool in `servo-controller-bench/`.
- Confirmed the Mac can open `/dev/cu.usbmodem5B790149151` at 1,000,000 baud.
- Pinged the connected servo and received a response from ID 1.
- No movement or configuration changes were sent.

Notes:

- The servo can be labelled `S01 — ID 1` for now.
- Power off before disconnecting this servo and connecting the next one.
- Only one unconfigured servo should be connected at a time because new servos may share the default ID 1.

Next:

- Repeat the read-only ping for each remaining servo, one at a time.
- Create and test a separate, deliberate ID-writing script before assigning unique IDs to the remaining servos.
- Record each physical label and final ID in the journal.

## 2026-09-22 - All Main Servos Labelled

Status: All 14 Feetech STS3215 main servos have been labelled for the ID inventory.

What changed:

- Labelled the main servo set `S01` through `S14`, corresponding to controller IDs 1 through 14.
- Kept each servo's cable, horn/disc, and mounting hardware with its labelled unit.
- Added a photo of the labelled servo set: [sts3215-servos-labelled-2026-09-22.jpeg](../photos/hardware/sts3215-servos-labelled-2026-09-22.jpeg).

Next:

- Verify each physical label/ID pair with the read-only ping tool.
- Dry-fit the servos with horns/discs still removed.
- Centre each servo electronically before fitting its horn and tightening the final hardware.

## 2026-09-22 - Servo IDs Verified After Power Cycling

Status: All 14 labelled STS3215 servos have been assigned and verified with persistent IDs.

What changed:

- Verified the mapping `S01 → ID 1` through `S14 → ID 14`.
- Power-cycled each servo and confirmed it still responded at its assigned ID.
- Corrected the ID-writing tool to unlock EEPROM before writing the ID and lock it again afterward.

Notes:

- The first ID-writing attempt changed the live ID but did not persist through power-off because the EEPROM lock sequence was missing.
- The corrected script now uses the required unlock/write/lock sequence.

Next:

- Keep the verified ID labels with their servo cables and hardware.
- Dry-fit the servos into the printed body with horns/discs removed.
- Centre each servo electronically before fitting horns/discs and tightening final hardware.

## 2026-09-23 - Early Main Assembly Progress

Status: Main mechanical assembly has started now that the servo IDs are mapped and labelled.

What changed:

- Began fitting the labelled STS3215 servos into the printed body and joint assemblies.
- Added assembly progress photos: [assembly-progress-0918-2026-09-23.jpeg](../photos/assembly/assembly-progress-0918-2026-09-23.jpeg) and [assembly-progress-0920-2026-09-23.jpeg](../photos/assembly/assembly-progress-0920-2026-09-23.jpeg).
- Confirmed that some joints require the horn/disc to be installed before the surrounding printed parts can be assembled.

Assembly notes:

- Centre each servo electronically before fitting its horn/disc.
- Use the correct servo orientation from the assembly guide; for the foot assembly, the driver side faces the `foot_top` part.
- Use a small amount of blue Loctite 243 only on appropriate metal-to-metal threaded fasteners, not screws threading into printed plastic.

Next:

- Continue dry-fitting the main body, leg, foot, and servo assemblies.
- Keep each labelled servo with its intended joint and leave wiring accessible until fit checks are complete.

## 2026-09-26 - Low Battery Caused Limited Servo Movement

Status: Servo movement testing was initially misleading because the 2S battery pack was nearly empty.

What we learned:

- The STS3215 servos responded to commands, but moved only a small amount while the battery was close to depleted.
- Serial communication still worked and the servo status did not present an obvious diagnostic fault, so the low-power condition was not clear from the motor data alone.
- After recognising the battery condition, the servos were treated as healthy and the pack was identified as the first thing to charge/check during future motion tests.

Testing note:

- Confirm the pack voltage under the intended load before diagnosing a servo or command as faulty.
- Do not run repeated servo-motion tests with a nearly empty pack; recharge it normally first and disconnect the charger before powering the servo controller.

## 2026-09-27 - Assembly Progress Photo

Status: Main mechanical assembly is continuing with the labelled servo set.

What changed:

- Added the latest build-progress photo: [assembly-progress-0960-2026-09-27.jpeg](../photos/assembly/assembly-progress-0960-2026-09-27.jpeg).
- Kept the assembly work focused on fitting the servos, horns/discs, and printed body pieces in the documented orientations.

Next:

- Continue dry-fitting and checking clearances before final tightening.
- Keep servo cables clear of moving joints and retain the S01–S14 mapping.

## 2026-10-03 - Main Servo Assembly Complete

Status: The 14 main STS3215 servos have been assembled into the robot structure, including the body, legs, neck, and head.

What changed:

- Completed the main servo mechanical assembly through the neck and head.
- Added a full assembly progress photo: [full-servo-assembly-2026-10-03.jpg](../photos/assembly/full-servo-assembly-2026-10-03.jpg).
- Retained the S01–S14 labels while assembling the mapped servos.

Notes:

- Servo wiring is still loose and needs routing, securing, and checking for movement clearance.
- Mechanical assembly is not yet the same as final calibration; joint centres, directions, limits, and torque behaviour still need to be checked under controlled power.

Next:

- Inspect every joint for free movement and cable pinch points.
- Secure and route the servo cables without restricting the joints.
- Complete final servo-centre and direction checks one joint at a time.
- Continue installing the remaining electronics and prepare for controlled first-motion testing.

## 2026-10-10 - Full Servo Chain Check and S09 Mechanical-Limit Test

Status: All 14 labelled STS3215 servos are connected through the Waveshare serial bus controller and responding to read-only status checks. Calibration and powered motion testing remain deliberately incomplete.

What changed:

- Connected the complete S01–S14 servo chain to the Waveshare controller.
- Ran a read-only status check for every ID; all 14 servos responded at approximately 8.0–8.1 V with torque disabled.
- Repeated the checks after a power cycle. Earlier transient error flags cleared, including the final S09 flag, which later reported error status `0`.
- Tested S09 with a raw position target of `2048` while it was installed in the hip assembly. The joint moved inward until it reached its mechanical limit; torque was then disabled to release it.
- Recorded the loaded S09 reading during that test: position `3747`, voltage `6.5 V`, torque enabled, error status `0`.

What I learned:

- A raw servo midpoint (`2048`) is not automatically the safe mechanical centre of an assembled joint.
- The servo controller sends numeric targets but does not know the printed linkage geometry or mechanical stops.
- The upstream project recommends configuring each motor independently before building the robot: move it to its zero position, fit the horn, and compensate small alignment differences later. This is different from sending a generic centre command to an assembled joint.
- The lower loaded voltage was consistent with the servo being held against a mechanical limit and/or the battery supply sagging under load.

Problems and safety notes:

- S09 is responding and moves normally when released, so this incident does not by itself indicate a failed servo.
- Keep S09 and the other assembled servos torque-disabled until their safe mechanical ranges and zero offsets are defined.
- Do not repeat a `2048` centre command on an assembled joint. Inspect for cable pinch, hard stops, and linkage interference before further powered tests.

Next:

- Recharge the battery pack and verify the supply returns to its normal unloaded voltage.
- Recheck all 14 servos with the read-only status tool and confirm error status `0` with torque disabled.
- Create a guarded, per-joint calibration procedure based on the Open Duck Mini assembly orientations rather than a single universal midpoint.
- Test torque and small movements one servo at a time with the robot supported and the joint clear.

## 2026-10-19 - Raspberry Pi Preparation and Runtime Next Steps

Status: Moving on from the completed servo-chain communication checks to Raspberry Pi preparation. GPIO header soldering and software setup are planned, not yet completed.

Progress confirmed:

- All 14 servos are daisy chained and have responded to status checks.
- The cables have slack and the physical joint-to-ID mapping is already recorded.
- The servos were centred and the horns aligned before fitting them to the robot.
- The Raspberry Pi Zero 2 W still needs its GPIO header pins soldered; this is the first planned task.

Clarification of the previous next steps:

- S09 hit a mechanical stop when commanded toward raw position `2048` in the assembled hip. Torque was disabled to release it.
- This observation alone does not establish incorrect horn alignment, a configuration fault, or a damaged servo. The earlier suggestion that a reference-position mismatch necessarily needed correcting was premature.
- Coordinated movement may affect joint clearance, but that has not yet been verified as the explanation for S09. Smaller commands alone do not make an unreachable final target safe.
- Repeating centre commands or arbitrary individual joint movements is not the next task. The next steps below supersede the motion-test plan in the 2026-10-10 entry.

Next:

1. Solder the Pi GPIO header with all power disconnected and inspect for solder bridges before powering the board.
2. Prepare an upstream-compatible OS on the microSD card and establish remote access.
3. Install the [upstream runtime](https://github.com/apirrone/Open_Duck_Mini_Runtime) with servo power off.
4. Inspect the runtime's joint-ID mapping, reference positions, offsets, limits, and startup behaviour against the recorded build mapping. Determine whether startup enables torque or sends a pose before executing it with servo power on.
5. Connect the controller for read-only checks, then plan the first supported movement after the startup pose and S09 clearance have been reviewed. No horn realignment or ID changes are assumed necessary at this stage.

## 2026-11-07 - Replacement Pi and Runtime Checkpoint

Status: The replacement Raspberry Pi Zero 2 W with a pre-soldered GPIO header has arrived, boots, and is accessible over SSH. The existing runtime installation passes its dependency check. Paused before physically connecting the Pi to the Waveshare controller.

What changed:

- Replaced the build's original Pi with a pre-soldered-header unit after damaging the original GPIO header during soldering/desoldering. The original board still booted and accepted SSH; that did not establish that its damaged header connections were usable.
- Reused the existing microSD installation on the replacement board and confirmed remote access at `sean@roboduck.local`.
- Confirmed Debian GNU/Linux 12 (Bookworm), `aarch64`, and kernel `6.12.109+rpt-rpi-v8` from the Pi terminal.
- Found that `~/Open_Duck_Mini_Runtime` already existed. Checked that installation rather than deleting it or cloning over it: the checkout reports `v2...origin/v2`, with a local `.venv/` directory.
- Verified `mini-bdx-runtime` version `0.0.1` is installed in editable mode from that checkout, using its Python 3.11 virtual environment. `pip check` reports no broken requirements.
- Added the replacement-board photo below. It shows the fitted header, microSD card, and power cable in **PWR IN**, with the **USB** data port still unused.

![Replacement Raspberry Pi Zero 2 W with pre-soldered GPIO header, powered with the microSD card installed](../photos/hardware/raspberry-pi-zero-2w-presoldered-2026-11-07.jpg)

Verification recorded from the reported Pi terminal session (not rerun as part of this journal update):

```text
OS: Debian GNU/Linux 12 (bookworm)
Architecture: aarch64
Runtime branch: v2...origin/v2
Package: mini-bdx-runtime
Version: 0.0.1
Editable project location: /home/sean/Open_Duck_Mini_Runtime
Environment: /home/sean/Open_Duck_Mini_Runtime/.venv (Python 3.11)
pip check: No broken requirements found.
```

What I learned:

- Soldering has been one of the harder parts of the build as a beginner. The damaged header and replacement Pi were an expensive mistake, but a useful lesson in when to stop reworking a board and choose a pre-soldered part.
- A working OS and SSH connection are a useful checkpoint, but do not prove every GPIO connection or peripheral works.
- The existing SD card retained the software setup, so the replacement did not require starting again. An existing clone and an untracked `.venv/` are not evidence that installation failed; the environment should stay local, not be committed.
- Installed package metadata and a successful dependency check do not verify imports, hardware access, runtime startup, calibration, or walking.

Current checkpoint:

- All 14 main servos remain assembled, labelled, and daisy chained. The earlier complete-chain status checks were performed from the laptop, not from this Pi.
- The replacement Pi's GPIO header is already fitted; soldering that header is no longer the next task.
- The Pi-to-Waveshare USB link has not yet been connected or enumerated. No Pi-driven servo motion is recorded at this checkpoint.
- USB-C charging verification, loaded servo-supply testing, remaining sensor wiring, joint limits/calibration, and controlled first motion remain outstanding. S09's earlier mechanical-stop incident is not resolved by replacing the Pi.

Next:

1. Pause software bring-up to consult the [upstream v2 wiring diagram](https://github.com/apirrone/Open_Duck_Mini/blob/v2/docs/open_duck_mini_v2_wiring_diagram.png). Shut down the Pi and disconnect power before changing wiring.
2. Connect the Pi's micro-USB **USB** data port through a suitable OTG host adapter and USB data cable to the Waveshare **USB-C** port. Leave the servo chain connected to the Waveshare; it does not connect directly to Pi GPIO.
3. For the first USB enumeration check, power the Pi separately through **PWR IN** and leave the servo battery switched off. Record the actual Linux serial device before sending any servo commands. The existing switched nominal 7.4V branch supplies the servo controller; the UBEC's regulated 5V output is for later Pi/electronics power integration, not the servo power rail. Never feed raw 2S battery voltage into the Pi.
4. Review runtime joint mapping, reference positions, offsets, limits, and startup behaviour before enabling servo power. Use read-only servo checks first; do not launch a motor demo or repeat assembled `2048` centre commands.
5. Complete the remaining electronics and supply checks, then plan a supported initial pose after S09 clearance and safe joint ranges are understood. No horn realignment or ID changes are assumed necessary.

This checkpoint supersedes the header-soldering and initial installation tasks in the 2026-10-19 plan. It does not mark integrated runtime operation or movement as complete.

## 2026-11-09 - Pi-to-Servo Communication Confirmed

Status: The Raspberry Pi Zero 2 W now communicates with all 14 main servos through the Waveshare USB adapter. USB detection, serial-port access, ping responses, and read-only status checks passed. Stopping at this checkpoint; the BNO055 IMU is not connected yet.

What changed:

- Received the USB OTG adapter and connected the Pi's USB data port to the Waveshare USB-C port using the adapter and a data cable.
- Initially checked the USB connection with the Pi powered separately and no batteries installed in the servo pack. The Waveshare board lit up from USB; this was not evidence of servo motor power.
- Confirmed USB enumeration on the Pi: `1a86:55d3 QinHeng Electronics USB Single Serial`.
- Identified the controller as `/dev/ttyACM0`, with the stable device link `/dev/serial/by-id/usb-1a86_USB_Single_Serial_5B79014915-if00`.
- Opened and closed that port from the existing runtime virtual environment at 1,000,000 baud without transmitting any bytes.
- Copied `servo_ping.py` and `servo_status.py` from the Mac build repository into `/home/sean/servo-controller-bench/` on the Pi. The first copy attempt was run inside the Pi SSH session, where the Mac's `/Users/sean/...` source path did not exist; transferring from the Mac resolved it.
- With the servo battery supply connected, scanned the chain from the Pi. All IDs 1 through 14 responded.
- Read status from every servo using the same Python environment. Every servo reported torque disabled (`0`), error status `0`, and supply voltage of either 7.9V or 8.0V.
- Added the bench setup photo showing the Pi, USB adapter/cable, Waveshare controller, open battery pack, and assembled robot on its stand. This is a temporary accessible setup, not final enclosed electronics installation.

![Pi, USB OTG connection, Waveshare controller, and battery pack beside the assembled robot during servo communication checks](../photos/hardware/pi-servo-communication-checkpoint-2026-11-09.jpg)

Evidence recorded from the reported Pi terminal sessions (not rerun during this journal update):

```text
USB: 1a86:55d3 QinHeng Electronics USB Single Serial
usb-1a86_USB_Single_Serial_5B79014915-if00 -> ../../ttyACM0

Serial port opened successfully at 1,000,000 baud.
Closed safely; no bytes were transmitted.

Responding servo ID(s): 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14
```

Read-only status baseline:

| Servo | ID | Raw position | Voltage (V) | Torque | Error status |
| --- | ---: | ---: | ---: | --- | ---: |
| S01 | 1 | 799 | 7.9 | Disabled (0) | 0 |
| S02 | 2 | 431 | 8.0 | Disabled (0) | 0 |
| S03 | 3 | 481 | 7.9 | Disabled (0) | 0 |
| S04 | 4 | 3631 | 7.9 | Disabled (0) | 0 |
| S05 | 5 | 3600 | 7.9 | Disabled (0) | 0 |
| S06 | 6 | 4021 | 8.0 | Disabled (0) | 0 |
| S07 | 7 | 154 | 7.9 | Disabled (0) | 0 |
| S08 | 8 | 4074 | 8.0 | Disabled (0) | 0 |
| S09 | 9 | 42 | 8.0 | Disabled (0) | 0 |
| S10 | 10 | 17 | 7.9 | Disabled (0) | 0 |
| S11 | 11 | 142 | 8.0 | Disabled (0) | 0 |
| S12 | 12 | 149 | 8.0 | Disabled (0) | 0 |
| S13 | 13 | 3278 | 8.0 | Disabled (0) | 0 |
| S14 | 14 | 29 | 8.0 | Disabled (0) | 0 |

What I learned:

- USB power can light the controller's USB interface without providing the separate supply required by the servo motors. USB detection and powered servo communication are separate checks.
- The Pi has a Linux serial-device name, not the Mac's `/dev/cu.usbmodem...` path. The `by-id` link identifies this particular adapter even if its numbered device changes.
- When copying files, check which machine the terminal is on: `sean@roboduck` is the Pi, while the source scripts are on the Mac. SSH working does not make the Mac's local files available on the Pi.
- Opening the port transmitted no bytes; the later ping/status tools sent diagnostic requests but no position, torque-enable, ID, or other configuration writes.
- Different raw position readings describe the current shaft positions. They do not, by themselves, establish an alignment fault or justify recentering assembled joints.

Scope and stopping point:

- Pi-to-Waveshare-to-servo communication is verified for all 14 IDs. This is not a loaded power test, movement test, calibration result, or successful launch of the full robot runtime.
- No movement commands were sent during this checkpoint. S09's earlier mechanical-stop incident still needs to be understood before powered movement.
- The BNO055 IMU is received but not connected to the Pi. Its wiring, detection, readings, and orientation are the next integration task.
- Remaining foot-switch/electronics checks, final board mounting and cable dressing, controlled USB-C charging verification, loaded supply checks, joint limits/offsets, and coordinated motion remain outstanding.

Next session:

1. For the pause, switch off servo battery power and shut down the Pi before unplugging it. Keep all power disconnected when making GPIO connections next session.
2. Confirm the BNO055 breakout's pin labels and intended mounting orientation against the [v2 assembly guide](https://github.com/apirrone/Open_Duck_Mini/blob/v2/docs/assembly_guide.md#mount-the-imu), then wire it with power disconnected.
3. Enable/check I2C and use sensor-only checks to verify IMU detection, readings, and orientation, keeping servo power off.
4. Review the runtime's physical joint-to-ID mapping, reference positions, offsets, limits, and startup behaviour before any torque or movement tests. Do not repeat generic `2048` centre commands on assembled joints.

This completes the USB connection and read-only servo checks planned in the 2026-11-07 entry. The earlier OS/runtime installation checkpoint remains valid; IMU integration is now the immediate next task.

## 2026-11-10 - BNO055 IMU Reference Photo

Status: Existing IMU photographed and board variant identified. Still unconnected to the Pi and electrically untested.

What changed:

- Added a dedicated hardware photo from `IMG_1187.HEIC`, converted to a repository-friendly JPEG. The IMU was already logged as received on 2026-08-25, but had no dedicated reference photo.
- The Adafruit-marked BNO055 board matches the [STEMMA QT/Qwiic version](https://www.adafruit.com/product/4646), with two pre-fitted four-pin cable sockets and four mounting holes.
- The supplied four-pin and six-pin header strips are loose, not soldered to the board. Visible pad labels include `VIN`, `3V`, `GND`, `SCL`, `SDA`, `RST`, `INT`, `ADR`, `PS0`, and `PS1`.

![BNO055 IMU breakout with two pre-fitted STEMMA QT sockets and loose header strips](../photos/hardware/bno055-imu-breakout-2026-11-10.jpg)

Connection notes:

- Adafruit documents that the original and STEMMA QT boards have different header pin orders. Use the labels on this board rather than copying hole positions from an older-board photo. See the [manufacturer's pinout guide](https://learn.adafruit.com/adafruit-bno055-absolute-orientation-sensor/pinouts).
- The pre-fitted sockets offer a connection without soldering the IMU headers. A suitable cable type is a [STEMMA QT/Qwiic JST-SH four-pin lead with individual female header sockets](https://www.adafruit.com/product/4397), to connect to the Pi's fitted header. A matching cable has not been confirmed as owned or ordered; the connection method is still to be chosen.
- This photo identifies the hardware and connector options. It does not verify electrical operation, I2C detection, mounting orientation, or calibration. The successful Pi-to-servo checks from the previous entry remain the latest electrical checkpoint.

Next:

1. Choose the cable or header connection and confirm the board labels, cable pinout, and Pi physical pin numbers before connecting anything. Shut down the Pi and disconnect all power for wiring changes.
2. Confirm the intended IMU mounting orientation, then connect and check I2C detection and sensor readings with servo battery power off.
3. Record the actual wiring and test results once completed; leave IMU integration marked as pending until then.

## 2026-11-17 - BNO055 IMU Cable Received

Status: The matching cable has arrived. The BNO055 is still not connected to the Pi and has not been electrically tested.

What changed:

- Added the cable arrival photo. It shows a four-pin STEMMA QT/Qwiic plug at one end and four individual female header sockets at the other, matching the documented BNO055-to-Pi connection option.
- This cable allows the IMU to use its pre-fitted QT socket, so soldering the loose header strips onto the IMU is not needed for this connection.

![BNO055 STEMMA QT cable with female header sockets beside the IMU](../photos/hardware/bno055-imu-cable-2026-11-17.jpg)

Next:

1. With the Pi shut down and all power disconnected, identify the cable's four conductors and match them to the BNO055 labels and the Pi's physical header pin numbers. Do not rely on wire colors alone.
2. Check that the 150 mm cable reaches the intended IMU mounting point with slack, especially around the moving neck.
3. Connect and verify the IMU over I2C with servo battery power off; record detection and sensor readings before treating the integration as complete.

## 2026-12-06 - Pi IMU Checks and Foot-Switch Wire Preparation

Status: The BNO055 is connected to the Raspberry Pi and returning live gravity readings. Blue signal and black ground leads are prepared for the foot switches. Switch soldering, continuity checks, GPIO contact tests, and IMU calibration/orientation checks remain to be completed.

This checkpoint collects the recent wiring work and results reported from the Pi terminal. The hardware tests were not rerun during this documentation update. The earlier [Pi-to-servo communication checkpoint](#2026-11-09---pi-to-servo-communication-confirmed) remains the record of the successful checks of all 14 servos.

### Wiring and photos

- Connected the BNO055 using its STEMMA QT socket and the cable with individual female Pi-header connectors. The loose IMU headers did not need soldering.
- Connected GPIO leads to the replacement Pi and continued accessing it over SSH. The UBEC-to-Pi supply wiring was also reported connected during this stage. Final power-source checks and performance under load remain outstanding.
- Prepared foot-switch leads using 26 AWG stranded, silicone-insulated wire, female header connectors, and heat-shrink. Blue identifies the switch signal and black identifies ground.
- These leads still need connecting to the switch terminals. The photo records wire preparation, with continuity and press/release behaviour still to be checked.

![Prepared blue signal and black ground wires with female Pi-header connectors and heat-shrink](../photos/hardware/foot-switch-wires-prepared-2026-12-06.jpg)

![Raspberry Pi Zero 2 W with GPIO leads connected during sensor integration](../photos/hardware/raspberry-pi-imu-connections-2026-12-06.jpg)

The Pi photo also shows a cable in **PWR IN**. It documents the accessible wiring setup, without establishing battery-only operation or final board mounting. Both repository JPEG copies have been oriented for display and stripped of embedded metadata, including EXIF/GPS, camera details, capture timestamps, XMP/IPTC, thumbnails, and comments. The original HEIC files are unchanged.

### Pi and IMU checks, and why they matter

| Check | Reported result | What it establishes |
| --- | --- | --- |
| `ls /dev/i2c-1` | Initially missing; present after enabling I2C | Linux exposes the I2C interface used to communicate with the sensor. A missing device initially pointed to Pi setup before sensor troubleshooting. |
| `sudo i2cget -y 1 0x28 0x00 b` | Initially `i2cget: command not found`; worked after installing `i2c-tools` | The missing command was a software-tool issue. It did not establish a wiring fault. |
| BNO055 chip-ID read at address `0x28`, register `0x00` | `0xa0` | The sensor responds on the expected address with the BNO055 identification value. This checks communication and device identity. |
| Python sensor test in the existing runtime `.venv` | Imports, sensor construction, and repeated `imu.gravity` reads succeeded | The installed Python environment can access the IMU through the driver. This takes the check beyond package installation and bus detection. |
| Stationary gravity readings | Approximately `(-0.16, -0.30, -9.80)` m/s² | Provides a plausible stationary baseline, with gravity predominantly along the sensor's negative Z direction in this pose. |
| Readings after tilting | Y increased to about `3.3–3.4`, while Z changed to about `-9.2` m/s² | The sensor responds to a change in orientation. The exact robot-axis directions still need a deliberate check against the runtime. |

The chip-ID value is documented in the [Bosch BNO055 datasheet](https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bno055-ds000.pdf). The command and successful response were:

```text
sudo i2cget -y 1 0x28 0x00 b
0xa0
```

The Python test used the existing runtime environment and collected 20 readings, spaced half a second apart, on each run:

```bash
~/Open_Duck_Mini_Runtime/.venv/bin/python - <<'PY'
import time
import board
import adafruit_bno055

imu = adafruit_bno055.BNO055_I2C(board.I2C())
time.sleep(1)
for _ in range(20):
    print("Gravity (x, y, z) in m/s²:", imu.gravity)
    time.sleep(0.5)
PY
```

Representative samples from the two reported runs, rounded to two decimal places:

| Pose/sample | X (m/s²) | Y (m/s²) | Z (m/s²) |
| --- | ---: | ---: | ---: |
| Stationary baseline | -0.16 | -0.30 | -9.80 |
| Tilted, early sample | 0.26 | 3.31 | -9.22 |
| Tilted, later sample | 1.50 | 3.43 | -9.18 |

These numbers describe the gravity vector resolved along the sensor's X, Y, and Z axes. They are acceleration units, not angles or distances. Gravity is present even when the robot is still. Tilting changes how much of that vector lies along each axis. The stationary sample has a total magnitude of approximately 9.81 m/s², which is a useful plausibility check. The signs depend on the sensor's orientation.

The robot needs trustworthy body-orientation feedback for balance. Checking detection, a stationary baseline, and a response to tilt helps distinguish connection/software problems from later control or mechanical problems. Before the runtime uses this feedback, the sensor's physical mounting and software axis mapping need to agree about forward, sideways, and upright.

The [Adafruit driver API](https://docs.circuitpython.org/projects/bno055/en/latest/api.html) provides separate gravity, calibration-status, mode, and axis-remapping properties. This session read gravity. It did not record calibration status, saved offsets, an explicit mode readback, or axis-remap settings. Driver construction initializes the sensor, so this is a sensor initialization/readings test. The script contains no servo commands, and no full robot runtime or balance test is recorded here.

### Foot-switch connection plan

Each foot has two microswitches. Wire their normally-open contacts in parallel so pressing either switch registers contact for that foot. Join COM to COM for the black ground lead and NO to NO for the blue signal lead. Leave NC unused. Confirm the terminals using their markings and a continuity test before soldering.

| Foot | Blue signal lead | Black ground lead |
| --- | --- | --- |
| Left | GPIO22, physical header pin 15 | Pi GND, for example physical pin 14 if free |
| Right | GPIO27, physical header pin 13 | Pi GND, for example physical pin 20 if free |

The [upstream v2 foot-contact code](https://github.com/apirrone/Open_Duck_Mini_Runtime/blob/v2/mini_bdx_runtime/mini_bdx_runtime/feet_contacts.py) uses GPIO22 and GPIO27 with internal pull-ups. With those pull-ups enabled, an open switch reads high and a pressed switch connects the input to ground, reading low. No external pull-up resistor is needed for this arrangement. The runtime converts that low input into a contact-detected value. GPIO numbers and physical header-pin numbers are different numbering systems.

### Power-work lesson from this stage

An accidental contact between the USB-C charger board and the battery-pack wiring produced smoke. The cells were removed and measured approximately 4.09 V each. A burned positive wire going to the BMS was identified and subsequently reported repaired. The cell readings showed that the pack had not simply become empty. Recording the repair does not establish that the charger or BMS protection functions have been tested. Controlled charging and loaded supply checks remain open tasks.

### Next session

1. Shut down the Pi with `sudo poweroff`, allow it to halt, and disconnect all power before continuing wiring or soldering.
2. Finish the foot-switch connections, cover any exposed conductor at the splices, and provide strain relief. Keep slack around moving joints.
3. With the leads disconnected from the Pi, check each foot's parallel pair with the multimeter. Both switches released should be open circuit; pressing either should give continuity.
4. Connect the tested leads and verify left/right press-and-release readings with internal pull-ups enabled, without sending motor commands.
5. Record IMU calibration status and verify deliberate forward/sideways tilts and a return to the supported upright pose against the runtime's axis conventions. Keep the sensor mounting consistent during these checks.
6. Continue final power, mounting, and cable checks. Review runtime joint mapping, offsets, limits, startup behaviour, and S09 clearance before any supported motion test. Generic assembled-joint centring remains unsuitable for this stage.

## 2026-12-12 - Foot Contact Switches Working

Status: Both foot contact switches now press and release as expected. The electrical wiring was sound. The printed contact plate was binding against a switch and holding it down. Filing the plate with a small file cleared the interference.

What changed:

- Filed the 3D-printed contact plate so it no longer jams the switch plunger.
- Retested the foot sensors with the Raspberry Pi test script. The inputs now change between released and pressed as the switches move.
- Added the test script at [`scripts/test_foot_switches.py`](../scripts/test_foot_switches.py). It uses the runtime's existing `FeetContacts` reader, prints a state only when it changes, and releases the GPIO pins when stopped with Ctrl+C.
- Added a photo of the foot switch assembly and the Pi during the successful mechanical adjustment.

![Foot contact switches after filing the printed contact plate to clear the switch plungers](../photos/hardware/foot-switch-contact-plate-filed-2026-12-12.jpg)

This resolved the earlier symptom where both inputs appeared pressed continuously. The Pi and switch wiring were reading the contact plate's mechanical interference correctly.

Next:

1. Confirm both switches on each foot activate and release after the adjustment.
2. Keep the switch wiring and contact plates clear of moving joints as the foot assemblies are closed.
3. Continue IMU calibration/orientation checks and inspect runtime startup and joint limits before any servo motion test.

## 2026-12-23 - First TNKR Walking and Shell Progress

Status: The Duck has started walking using TNKR Studio. The gait is unstable and little tuning has been done so far. The front shell is fitted in the latest photo. The head has minor damage and is usable for testing until it is reprinted.

![RoboDuck on the stand with front shell fitted and head exposed for further expression assembly](../photos/assembly/duck-walking-progress-2026-12-23.jpg)

### Progress since the foot-switch checkpoint

- Recorded physical zero positions for S01–S14 and calibrated servo midpoints. S12 was confirmed at 2047 ticks immediately after calibration.
- Checked supported startup poses and developed crouch, stand-walk and floor-walk scripts. Early trials exposed mechanical limits and intermittent serial replies. The bench scripts remain experimental and require a supported robot and clear joint travel.
- Tried stepping and short walking routines. Initial motion was largely on the spot. Later walking trials began using TNKR Studio, with stability still poor.
- Backed up the original Pi runtime, bench scripts and duck_config.json before installing TNKR. The custom servo IDs and saved offsets were checked against the backup.
- TNKR's IMU check initially failed because the gpiod Python dependency was missing. Installing it in the TNKR runtime environment restored the check. The BNO055 chip ID was 0xa0 and TNKR returned present=true.
- The Pi lost power during a walking routine. It booted with its independent USB supply. The Waveshare LED still lit from the battery branch; a loose red UBEC lead at the Pi header was then found. The 5 V connection needs secure strain relief and a loaded supply check.

### Remaining work

- Tune the walking behaviour gradually. Record repeatable results, clearance, contact readings and IMU orientation/calibration. Use the stand for supported checks and keep a power cutoff accessible.
- Verify battery, BMS, charging and loaded supply behaviour. The earlier charger/BMS short produced smoke and a burned positive lead; the wire was repaired. Charging and protection performance still need verification.
- Fit the expression components next. Confirm the parts on hand and plan the ear servo, eye/projector LED, audio and camera wiring. Check the 5 V current budget and connector wire sizes before adding loads.
- Reprint the slightly damaged head and transfer the components when the replacement is ready. The existing head can remain in use for testing.
- Consider a custom battery indicator on the front shell at the end of the build. Its design and parts are undecided.

## Entry Template

```markdown
## YYYY-MM-DD - Short Title

Status:

What changed:

-

What I learned:

-

Problems:

-

Next:

-
```

## 2026-12-28 - Ear Servo Wiring Plan

Status: The two SG90 ear servos are fitted. The wiring layout is planned and documented. Final electrical connection and movement testing remain to be confirmed.

![Illustrated UBEC, WAGO and Raspberry Pi ear servo wiring plan](diagrams/ear-servo-wiring-plan.png)

### Connection plan

The regulated 5 V UBEC output supplies the Pi and both SG90 servos through two separate WAGO 221 connectors. Each connector has five internally joined positions. Reserve one block for 5 V and the other for ground. The positions within each block are interchangeable.

| Connection | Supply | Ground | Signal |
| --- | --- | --- | --- |
| UBEC output | +5 V WAGO | Ground WAGO | — |
| Raspberry Pi | Physical pin 2 (5 V) | Physical pin 6 (GND) | — |
| Left ear SG90 | Red to +5 V WAGO | Brown/black to ground WAGO | Yellow/orange to physical pin 33 (GPIO13) |
| Right ear SG90 | Red to +5 V WAGO | Brown/black to ground WAGO | Yellow/orange to physical pin 32 (GPIO12) |

Left and right refer to the Duck's own sides. The signal pin assignments follow the [upstream v2 antenna controller](https://github.com/apirrone/Open_Duck_Mini_Runtime/blob/v2/mini_bdx_runtime/mini_bdx_runtime/antennas.py). Each signal connects directly to its own Pi GPIO. The illustration shows the electrical destinations; use the [Raspberry Pi header documentation](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html#gpio) to locate the physical pins.

### Wiring checks and next steps

- Shut down the Pi and disconnect batteries and USB power before wiring. Use matching servo extensions or suitable pigtails to preserve the servo plugs.
- Confirm the wire size suits the WAGO 221-415. Its fine-stranded copper range starts at 0.14 mm². Strip 11 mm, lift the lever, insert the wire fully and close the lever. Secure the connectors and provide strain relief at the Pi.
- Check continuity and polarity with power disconnected. Verify the UBEC output is approximately 5 V before connecting the Pi and servos. Check the total current demand and voltage under load, especially given the earlier loose Pi power lead.
- Test each ear over a small range with the mechanism clear. Record the results before enabling the runtime's antenna feature.
