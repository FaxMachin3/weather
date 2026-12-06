# Dark Weather

A small dark themed weather app in which you can enter your city or country name to get the weather report.

### Technologies Used:

* Front-end:
    * Tkinter (*inbuilt python module*)
    * Pillow (*python module*)
        * command to install `pip install pillow`
* Back-end and Integration:
    * Python (*download [here](https://www.python.org/downloads/ "Python")*)
    * Requests (*python module*)
        * command to install `pip install requests`
    * Pyinstaller (*python module*)
        * command to install `pip install pyinstaller`
* API used:
    * OpenWeatherMap<span></span>.org ("*http<span></span>s://api<span></span>.openweathermap.org/data/2.5/weather*")

### Instructions:

Install Python and the listed dependencies, configure OPENWEATHER_API_KEY as described below, and run `python App.py`. The old executable has been withdrawn because it embedded a credential.

>   Note: There is comment in functions and modules which I've used in my code so curious people can always have a look :)


## API key and executable security update

Revoke the previously committed OpenWeather API key in your OpenWeather account. The old executable contained application credentials and has been withdrawn from this branch; do not use copies from Git history.

Supply a replacement through the OPENWEATHER_API_KEY environment variable before starting Python. The example file documents the variable but is not loaded automatically. In PowerShell, set `$env:OPENWEATHER_API_KEY` locally, then run `python App.py`. Never commit the value.

Install Pillow and Requests in a virtual environment. For a replacement Windows executable, build from this updated source with `pyinstaller --onefile --windowed --add-data "assests;assests" App.py`, then distribute only after checking it with an environment-supplied key. No replacement binary is published by this source change.

