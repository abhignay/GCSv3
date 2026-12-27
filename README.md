# Ground Control UI v3
## About
This is the Ground Control UI for my [Thrust Vectored Hopper Project](https://www.abhignay.com/tvc-hopper), which flies on my custom flight computer, TFAC. Older versions of my GCS UI can be found here - [v2](https://github.com/abhignay/GroundControlUI-v2), [v1](https://github.com/abhignay/GroundControlUI).

This UI displays and updates 29 channels of telemetry data sent from the hopper in real time, shown as both graphs and raw numbers. Additionally, it tracks which flight events have been completed, shows the live position of each stator vane, and lets me send commands to the hopper to run tests, calibrate sensors, launch, and land.

The front end for the UI is written in Python with the PyQt5 library. v2 was a bare-bones version that cut the graphs and most of the data. v3 brings the live graphs back, displays a lot more data, and has a much bigger command section, since a hopper needs a lot more input from the ground than a model rocket does.

You will need to install the following Python libraries:-

1) PyQt5
2) Python DateTime
3) PySerial
4) TODO: graphing library

<img width="1748" height="982" alt="Ground Control UI v3 during a hopper flight" src="https://github.com/user-attachments/assets/b534ec0f-0c7d-4e89-97f1-c01433913d1b" />

## What's on the screen

- **Mission Control:** date, time, vehicle on time (VOT), mission elapsed time (MET), time since the last packet (WDT), and telemetry rate.
- **Raw Telemetry:** the numbers straight from the telemetry packet, including acceleration, gyro rates, orientation, velocity, barometer, LiDAR altitude, GPS, and battery voltage.
- **Graphs:** orientation (X, Y, and Z), altitude, position, velocity, acceleration, and throttle, all plotted against time.
- **Vehicle State:** the current flight state (`DESCENT` in the screenshot above), along with signal strength, battery voltage, temperature, mass, and GPS uncertainty.
- **TFAC Events:** a checklist of every stage of the flight, which goes from Incomplete to Complete as the hopper gets through them. In order, these are sensor calibration, vane test, waiting for launch, liftoff, hovering, divert, auto land, and data dump.
- **Stator Vanes:** whether the vanes are active, and the current angle of each of the four vanes (X+, X-, Y+, Y-).

## Code Explanation

The GUI class has all the functions that create the main GUI window, create the boxes that display data, and update it with telemetry data. The `def __init__():` function creates and starts QTimer and runs the window setup function. The `window_setup():` function creates the GUI window and runs all the other functions. Your telemetry packet should follow the order mentioned on [line TODO.](TODO: link to the line in the v3 file)

## Sending Commands

The command section in the middle of the GCS can be set up to do whatever you want. Fire parachutes, change your flight computer's state, offset sensors, etc. For my hopper, this is what it is set up to do:-

| Section | Commands |
| --- | --- |
| Motor Controls | Run the motors at 70% or 20%, or shut them down |
| Calibrate Sensors | Calibrate the accelerometers, gyros, orientation, and LiDAR |
| Servos | Lock or unlock the vane servos, and move them by ±1°, ±2°, or ±3° |
| Cameras | Turn the cameras on or off |
| Vehicle Tests | Run a TVC test or a motor test |
| Vehicle Control | Auto-launch or land the vehicle |

Basically how it works is that when a button is clicked, a hex value is printed to serial. The ground control hardware will read the received byte, and after that, you can use an `if-else` statement to operate different vehicle sub-systems based on the byte received, i.e. the button pressed.

Here's an example of how I have done it:-

```c++
if (Serial.available()) {
    uint8_t data = Serial.read();

    // turn cameras ON
    if (data == 0xAB) {
      cameraState = 1; // or any other value
      Transceiver.write(cameraState); // this is dependent on how your telemetry is set up
    }
}
```

## A couple of other things

I've only tested this GUI on Windows 11, so let me know if you have any problems using it with other platforms (Mac and Linux).

If you're using the UI on a laptop and see that all the text is overlapping, try changing your display scale to 100% (Windows specifically).

Feel free to open up an issue if you have any questions, comments, or feedback.

## License

Code in this repository is licensed under the terms of the MIT license.
