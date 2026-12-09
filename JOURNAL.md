<img width="4284" height="5712" alt="IMG_2336" src="https://github.com/user-attachments/assets/fbb1785d-1d2b-469c-a93b-b31a018be029" /><img width="4284" height="5712" alt="IMG_2336" src="https://github.com/user-attachments/assets/9c0b6eae-da68-4ab3-a460-28386baf6b5a" />---
title: "Spotify Cassette Player"
github: "https://github.com/arloawhitman-source/Spotify-Cassette-Player"
description: "A 3d printed cassette player which shows currently playing songs, lyrics, and albums convers on a small e ink display. It contains 4 buttons to interact with spotify and change the function of the screen"
created_at: "2026-10-26"
total_time: "16h 30m"
---

Title: Spotify Cassette Player

Github: https://github.com/arloawhitman-source/Spotify-Cassette-Player

Description: A small display to show current song on spotify as well as control spotify via the device.

Created_at: 2026-10-26

total_time: 10.5h

# October 26, 2026: Creating A PCB And Model For The Board
<!-- fabricate:entry 1438 -->

I used Kicad to create a schematic for the pcb that will hold four angled buttons as well as the Adafruit RP2040 Feather ThinkInk. I routed the PCB as well finally I assigned the 3d models of my components to have a model board to work on when designing the case. I also submitted a request for an acurate model of the e-ink display to have ready for modeling, if I cant get my hands on it i will use the provided schematics to make the case.

<img width="695" height="437" alt="Screenshot 2026-10-26 163029" src="https://fabricate.hackclub-assets.com/c9d32fad4cfba1962d974a553958a4d8dda6237b7590fd4abd11d183372ee260/image-png/77d95117-224d-4921-8ce8-21b1568fbd84.png" />
<img width="1078" height="699" alt="Screenshot 2026-10-26 163017" src="https://fabricate.hackclub-assets.com/ff16769297a93a18c8174350a4b0edbcbaebcb3b8d7d8803e1228ed705d7c76f/image-png/cee466b2-3442-43d0-a26b-abc828308a11.png" />

**Total time spent: 2h**

# October 27, 2026: Making A Case For The Board And Screen
<!-- fabricate:entry 1439 -->

I used Fusion to create the bottom of the Cassette case, I also hand modeled a model for the E-ink display. That was fairly easy due to it basically being a flat rectangle, however I also ended up doing more research and designing into how I wanted my keys. This allowed me to come up with a T shape to keep them from popping off the model. Im also slowly working on making the case look good. Finally I also had to decide things like wall depth and size of the overall model.

<img width="1047" height="492" alt="Screenshot 2026-10-27 171759" src="https://fabricate.hackclub-assets.com/aba14e6cd1ddfdae86d5a5d1c239479b4b70dde1729ebb208daf9e170760a9a0/image-png/cdd1f2df-742b-43fb-bb66-35fbdb720e77.png" />

**Total time spent: 2h**

# October 28, 2026: Finishing The Case
<!-- fabricate:entry 1498 -->

I used fusion to finish the bottom half of the case as well as create the top half, I then tested all my components inside of the case to ensure they will fit. I still have to design my 3d printed buttons but once I do that I should be into programming of the board. Ive also decided to use glue to close the case as it will be the most secure. I might add latches later on in the process.

<img width="677" height="298" alt="Screenshot 2026-10-28 180029" src="https://fabricate.hackclub-assets.com/bf95d25b5aa90991655db52c8b183407dd5dad489b4b1b92ea33311936efa603/image-png/b9c854e6-7257-4a4e-a1d4-219c38962c25.png" />
<img width="913" height="538" alt="Screenshot 2026-10-28 180012" src="https://fabricate.hackclub-assets.com/4bbe05d81a973d7f3ee743653fd783c49bc4719bce7d9bdf34aa70650a5b2b4c/image-png/c31a0956-0b57-43dc-b2ee-df1bc3a31a4f.png" />

**Total time spent: 3h**

# October 30, 2026: Finishing The Case And Ensuring Fit
<!-- fabricate:entry 1688 -->

I finished the case and designed the buttons, I modified the case slightly to allow the buttons to fit, I then put all of the parts in one model to ensure they would fit and check tolerances in my design. I then fixed small issues with the buttons sizing as well as the sizing around the screen. I can now move on to coding for my project

<img width="979" height="538" alt="Screenshot 2026-10-30 165323" src="https://fabricate.hackclub-assets.com/5a6d73dcc04e8ed9932894d461e85216c66e2f49898402b61208bfc3a646bf40/image-png/02a84b89-2beb-47a3-9412-053d913b13e5.png" />

**Total time spent: 1h**

# October 31, 2026: Programming with the spotify API
<!-- fabricate:entry 1746 -->

Happy Halloween ;)
I started programming the features needed to get the data from spotify, this was going well and was fairly simple, I watched a few tutorials before programming only the spotify features, my original plan was to have this plugged into my pc and transfer the data from it, however around two hours into coding this I realized that i would have to download every album cover on my pc and then send it over to the microcontroller, I didn't want to do this so I decided that I would add a wifi chip to my pcb design so it can all run from the board its self. I still attatched the inprogress files before using on board wifi.


<img width="1838" height="922" alt="coding" src="https://fabricate.hackclub-assets.com/df8aeaf33002b2d8b6f96731b115720fc747cb9d977d04a2e265e13cb85cea66/image-png/f85e18e3-01de-44cf-a71d-040f4a20ac70.png" />

**Total time spent: 2h**

# November 1, 2026: Programming for the Airlift wifi card
<!-- fabricate:entry 2056 -->

As mentioned yesterday i've decided to add an arduino airlift to my design so it can access wifi to directly get data from spotify. I firsted programmed a simple program taking parts of yesterdays to display data from spotify such as artist, song and album, and this will be attatched once i'm able to get back to my normal pc. Ive also added a program thats hosted on pythonanywhere to get and compress the album cover art, this is slightly more complicated and required a different display script to be able to run. I did alot of debugging on the host site to get it to work but in a quick test the site is downloading a low res image of the album cover.

<img width="1245" height="495" alt="Screenshot_2026-11-01_15-14-58" src="https://fabricate.hackclub-assets.com/3692b10a22ca558339d7fce7e4c44871a6d837482de8eebe87bd42a8a303b559/image-png/97307913-d40c-404a-96d8-072cb6bf5e79.png" />
<img width="1737" height="917" alt="Screenshot_2026-11-01_15-14-20" src="https://fabricate.hackclub-assets.com/9c18859b11aa4846692ebc2513fef16f5e57cb8068f02fa3282f42bb8aa91b24/image-png/78624c23-42dd-4b4e-a603-b4b6bc73c4f7.png" />

**Total time spent: 2h 30m**

# November 2, 2026: Update CAD PCB and ReadMe
<!-- fabricate:entry 2058 -->

I updated the cad to include the new AirLift to support wifi, to do this I added onto the pcb with simple 1x12 pins. This didn't effect the CAD much as it still fit inside my case, however I did update the model a little bit to ensure it would fit snug and the buttons would actually work. Finally I updated the ReadMe to fit the requirements as well as the BOM to include the AirLift.

<img width="767" height="450" alt="Screenshot 2026-11-02 154055" src="https://fabricate.hackclub-assets.com/ac3af3710949577a00da3d7ffa3639f2ebe545e142d7087e840411cc964e8631/image-png/0dba12a4-84f1-4d93-8446-a7171dfccffe.png" />

**Total time spent: 1h 48m**

# November 4, 2026: Update CAD and BOM
<!-- fabricate:entry 2180 -->

I  updated the cad to include pins for both attaching the top and bottom as well as i spent some time trying to find cheaper prices online for the components I need.

<img width="742" height="389" alt="Screenshot 2026-11-04 170517" src="https://fabricate.hackclub-assets.com/020111be8b33b5db94981b37c56c0fba1107427a0df38cfd4dff9763d2031a34/image-png/78248577-f6e5-4637-9504-bc42c8e3e83d.png" />

**Total time spent: 42m**

# November 17, 2026: Soldered the headers for the feather
<!-- fabricate:entry 3360 -->

I soldered the headers to the feather micro controller. I also realised that the headers for the air lift might be flipped so I may have to solder the headers on upside down. This was also my first time doing something like this but it wasn’t too bad

![](https://fabricate.hackclub-assets.com/50abe3db46e6a143fd667b4d805a652c38300c0427e813311a58c028f3bafca1/image-jpeg/IMG_2209.jpeg)
![](https://fabricate.hackclub-assets.com/2fbb41140301ce21325299803d75e46c1be6b3973d7df93260d2bc2693b48e44/image-jpeg/IMG_2208.jpeg)

**Total time spent: 1h 30m**

#November 22, 2026: Updated Code To Work Without WIFI

I updated my code to work without the airlift so I could test the screen and microcontroller this took quite a bit because the libraries needed for the display were different then i originally planned. I got the text working first while i was waiting for my custom PCBs to arrive. I am also uploading this journal quite a bit after because i haven't had time to upload or had access to my actual PC.
<img width="552" height="660" alt="Screenshot 2026-12-09 164453" src="https://github.com/user-attachments/assets/966c040c-fb18-4853-b3d4-813393ea0a75" />
<img width="467" height="561" alt="Screenshot 2026-12-09 164433" src="https://github.com/user-attachments/assets/3e053125-ebaa-4ddb-a80d-6325213250a7" />
<img width="471" height="718" alt="Screenshot 2026-12-09 164427" src="https://github.com/user-attachments/assets/b5970500-6af2-4208-bb46-61630b2ce2bd" />

**Total time spent: 2h 45m**

#December 1, 2026: Updated my code to get the album cover with WIFI

I wrote some new code this week that uses the airlift to communicate to my own custom website that holds a downscaled image for it to download onto its ram. I wired in the airlift with a breadboard and worked out bugs, mostly these had to do with outdated libraries for the screen or trying to download too much data to the thinkink feather 2040.

<img width="547" height="462" alt="Screenshot 2026-12-09 164420" src="https://github.com/user-attachments/assets/a3ac3de3-bd19-4226-84d9-eba7d0ffb557" />
<img width="551" height="722" alt="Screenshot 2026-12-09 164416" src="https://github.com/user-attachments/assets/b9c78a3b-6a7f-4d12-b392-aa17d969d279" />

**Total time spent: 4h 30m**

# December 7, 2026: Soldered to my pcb

I finally got my PCB so i soldered on all my components which went fairly quickly, however after running my newest code ive found an error where it sometimes takes an entire song to download its data, I thought i resolved this earlier by deleting data from ram before fetching new data so i'm not entirely sure why its happening but will be a problem for the next time I work on this project.
<img width="553" height="431" alt="Screenshot 2026-12-09 164424" src="https://github.com/user-attachments/assets/dcb3b9f3-e78f-4ea3-9a6c-a77534098484" />
<img width="546" height="727" alt="Screenshot 2026-12-09 164411" src="https://github.com/user-attachments/assets/209942e9-e57d-4c88-a913-3de5f9248354" />

**Total time spent: 1h 15m**
