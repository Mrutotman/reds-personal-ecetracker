"""Labs of ECEN 363: FFmpeg, Audacity, DaVinci Resolve, OBS Studio, Subtitle Edit. Files: tools/labs/bprod. check.py measures the files of the students with FFmpeg 6.1."""
from labkit import *
Z = ziplink("bprod"); FF = ("FFmpeg", "https://ffmpeg.org/download.html"); AU = ("Audacity", "https://www.audacityteam.org/"); DR = ("DaVinci Resolve (free)", "https://www.blackmagicdesign.com/products/davinciresolve"); OB = ("OBS Studio", "https://obsproject.com/"); SE = ("Subtitle Edit", "https://github.com/SubtitleEdit/subtitleedit/releases"); VL = ("VLC", "https://www.videolan.org/")
def tc(x): return f"check.py tested with FFmpeg 6.1. {x} is not tested here"
SETUP = r"""
In this course you work with the programs of a real studio, and your files must pass a technical check, as at a TV station.

**Audacity** (lab 2) for sound, **DaVinci Resolve** (labs 3, 5 and the project) for color and editing, **OBS Studio** (lab 4) for the live studio, **FFmpeg** (labs 1, 6, 7) for formats, and **Subtitle Edit** (lab 8) for captions. All are free. If your computer is too weak for DaVinci Resolve, take Kdenlive or Shotcut.

**Make the media first:** `python3 make_media.py` (needs Python with numpy, and FFmpeg). After one or two minutes, the folder `media` has clips, a color chart, a green screen and more, about 130 MB. The pictures are from the film **Big Buck Bunny** (© Blender Foundation, CC BY 3.0), the presenter stands in front of a real-looking green wall with bad light, and the voice is a real person who reads from "Viking Tales" (LibriSpeech, CC BY 4.0). `footage/README.md` has all sources. You may show your work everywhere, if you name them.

**The check:** `python3 check.py audio news.wav` measures your file, and says what is wrong. When all is right, it prints a **CODE**. I tested the check with finished files made by FFmpeg.
"""
lab(1, "Which format is this?", tool="FFmpeg, MediaInfo", time="60 min", tested="Tested with FFmpeg 6.1", links=[Z, FF, ("MediaInfo", "https://mediaarea.net/en/MediaInfo")],
goal="Five files come from five people, and each one is different. Read their data, and turn an old interlaced file into the format of the station.",
hand=r"""
Uncompressed HD video: 1920 × 1080, 30 pictures each second, 8 bits, 4:2:0 (that is 1.5 samples for each pixel).
$ R=1920\cdot1080\cdot1.5\cdot8\cdot30
Compute the bit rate. How large is one minute?""",
steps="""
1. Do the calculation by hand.
2. `ffprobe -hide_banner media/file1.mp4`, and the same for the others. Make a table: size, frame rate, codec, sampling (4:2:0, 4:2:2), bits, sound.
3. Which one is for a telephone? Which one is for editing? Which one is for UHD?
4. `file2.mpg` is from an old archive. It is interlaced (`-show_streams`, field_order), and its pixels are not square: 720 × 576 with SAR 16:15. Which form has the picture, 4:3 or 16:9?
5. The station wants: 1920 × 1080, 30 frames each second, progressive, H.264, yuv420p, marked as bt709, AAC with 48 kHz, 2 channels.
6. Plan the filters in the right order: deinterlace (`bwdif=mode=send_frame`), scale to 1440 × 1080, square pixels (`setsar=1`), black bars (`pad`), frame rate.
7. Run FFmpeg, then `python3 check.py delivery new.mp4`.
8. Now leave out the deinterlacing, and look at the trees and the edges. What do you see?""",
checks=r"""
num :: The CODE :: 2075 :: 0 ::  :: All points of the delivery. :: check.py delivery.
num :: Bit rate of uncompressed HD :: 746 :: 0.5 :: Mbit/s :: 1920 · 1080 · 1.5 · 8 · 30. :: One minute is 5.6 GB.
num :: Exact frame rate of file1 :: 29.97 :: 0.05 :: 1/s :: 30000/1001. :: avg_frame_rate.
num :: Bits for each sample in file3 :: 10 :: 0 ::  :: yuv420p10le. :: The end of the pixel format.
num :: Width of the old picture at a height of 1080 :: 1440 :: 0 ::  :: 4:3 · 1080. :: 720 · 16/15 : 576 = 4 : 3.
mc :: Why does the station not accept a file with 25 frames each second here? :: The country works with 30 (60 Hz): each change of the rate makes steps in the movement :: 25 is too fast :: The colors are different :: The sound is missing :: Look at the standard of the country first.
""", fixes="""
"the old picture is 4:3" :: Scale to 1440 × 1080, then `pad=1920:1080:240:0`.
"combing" :: The deinterlacer must come before the scaler.
"the color matrix is not marked" :: Add `-colorspace bt709 -color_primaries bt709 -color_trc bt709`, and let the scaler change it: `scale=...:in_color_matrix=bt470bg:out_color_matrix=bt709`.
""", sol='ffmpeg -i media/file2.mpg -vf "bwdif=mode=send_frame,scale=1440:1080:in_color_matrix=bt470bg:out_color_matrix=bt709,setsar=1,pad=1920:1080:240:0,fps=30" -c:v libx264 -crf 18 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -ar 48000 -ac 2 new.mp4', more="Turn `file4.mp4` (vertical) into 16:9 with a blurred copy of itself at the sides.")

lab(2, "Repair a voice for the air", tool="Audacity", time="75 min", tested="check.py tested with FFmpeg 6.1. The file opens in Audacity 3.4. The repair itself is not tested in Audacity", links=[Z, AU, FF],
goal="A real voice was recorded with hum, noise and clicks, and is much too quiet. Clean it, and bring it to the loudness of a TV station.",
hand=r"""
The recording has −41.7 LUFS. The station wants −23 LUFS. The true peak without the clicks is −20 dBTP.
$ G&=-23-(-41.7)
$ \text{peak}&=-20+G
Compute the gain, and the new peak. Is it below −1 dBTP?""",
steps="""
1. Do the calculation by hand.
2. Open `voice.flac`. Listen with headphones. Mark the three clicks, the hum and the noise.
3. Look at the hum: select one second, Analyze, Plot Spectrum. Which two frequencies stick out?
4. Take the clicks out: zoom in, and use Repair or Silence.
5. Effect, High-Pass Filter: 80 Hz, 24 dB per octave. Then Notch Filter for the hum and its third harmonic.
6. Noise Reduction: get the profile from a pause, then the whole track with 12 dB. Listen: does the voice sound like metal? Then take less.
7. Effect, Loudness Normalization: −23 LUFS. Then a Limiter at −1.5 dB, because this reader has loud and quiet words. Export as WAV, 48 kHz.
8. `python3 check.py audio voice_new.wav`.
9. Read `news.txt` yourself, and record it with your phone in a quiet room full of clothes. Bring it to the same level.""",
checks=r"""
num :: The CODE :: 6391 :: 0 ::  :: Level, hum, noise, clicks. :: check.py audio.
num :: Gain :: 18.7 :: 0.5 :: dB :: −23 + 41.7. :: Difference of both levels.
num :: New peak :: -1.3 :: 5 :: dBTP :: −20 + 18.7. :: Just below −1. Without the hum, the voice needs even more gain: then a limiter must hold the peaks.
num :: Lower frequency of the hum :: 60 :: 2 :: Hz :: The mains frequency. :: The third harmonic is 180 Hz.
mc :: Why do stations measure LUFS and not only the peak? :: LUFS follows the ear: commercials and films then sound equally loud :: The peak is always the same :: LUFS is newer :: It saves energy :: Loudness over time.
mc :: The hum comes back in each recording. What is the right repair? :: Look for a ground loop or a bad cable, and use balanced lines :: A stronger filter :: A louder voice :: Another program :: Repair the cause.
""", fixes="""
"the voice was damaged or moved" :: Too much noise reduction, or you cut a part out. Use Silence, not Delete.
"the pauses are too noisy" :: Do the noise reduction **before** the loudness normalization.
""", sol="Clicks at 0.25, 8.47 and 16.70 s. High-pass 80 Hz, notch 60 and 180 Hz, noise reduction 12 dB, loudness −23 LUFS, limiter −1.5 dB.", more="Add music under the voice: 18 dB quieter while the voice speaks (Auto Duck).")

lab(3, "Correct a picture with the scopes", tool="DaVinci Resolve", time="75 min", tested=tc("DaVinci Resolve"), links=[Z, DR],
goal="A camera had the wrong white balance and the wrong exposure. Correct it with waveform and parade, not with your eyes.",
hand=r"""
A line through black and white: the red channel shows 29 for black and 158 for white. It should be 16 and 235.
$ g&=\frac{235-16}{158-29}
$ y&=16+g\,(x-29)
Compute the gain. Which value does 100 get?""",
steps="""
1. Do the calculation by hand.
2. Project settings: 1280 × 720, 30 frames each second. Import `media/chart.mp4`.
3. Color page: open the scopes, and choose Parade (RGB). The five gray fields must be equal in red, green and blue. They are not.
4. **Lift:** bring the black field to the same low level in all three channels.
5. **Gain:** the same with the white field.
6. **Gamma:** the middle gray field to the middle. Go back to lift and gain, because they influence each other.
7. Do not turn the saturation down: this would hide the mistake, and kill the colors.
8. Export H.264 with 1280 × 720, and run `python3 check.py color chart_new.mp4`. The right values are 16, 60, 128, 190 and 235.
9. Save your correction as a LUT, and put it on `media/scene.mp4`: the same camera filmed the presenter. Look at the skin and at the white shirt. Then film a white paper with your phone under a lamp and beside a window, and correct both.""",
checks=r"""
num :: The CODE :: 4817 :: 0 ::  :: Five gray fields and the colors. :: check.py color.
num :: Gain of the red channel :: 1.70 :: 1 ::  :: 219/129. :: By hand.
num :: New value for 100 :: 136.5 :: 1 ::  :: 16 + 1.70 · 71. :: By hand.
mc :: The parade shows more blue than red in the white field. What color has the picture? :: Blue, as daylight with the camera set to lamp light :: Orange :: Green :: No color :: Wrong white balance.
mc :: The waveform is cut off flat at the top. Can you repair it? :: No, the bright parts have no detail left: expose lower next time :: Yes, with gain :: Yes, with a LUT :: Yes, with more saturation :: Clipping is final.
""", fixes="""
The middle gray is wrong, black and white are right :: Use gamma, then check black and white again.
All values are a little different after the export :: Look at the data levels of the project and of the export (Video, not Full).
""", sol="Wrong: black (29, 30, 39), white (158, 182, 215). Red needs the largest gain, blue the smallest one. Gamma about 1.25 upwards.", more="Match two cameras: make `clip_A.mp4` look as if it was filmed with `clip_B.mp4`.")

lab(4, "Build a virtual studio", tool="OBS Studio", time="75 min", tested="Key and studio tested in OBS Studio 30, check.py with FFmpeg 6.1", links=[Z, OB],
goal="Put a person in front of a studio picture with a clean key, let a name title come in, and record it.",
hand=r"""
A green wall needs even light. You measure 800 lux in the middle and 500 lux in the corner.
$ \Delta=\log_2\frac{E_1}{E_2}
Compute the difference in stops. The rule is at most half a stop. Is this good enough?""",
steps="""
1. Do the calculation by hand.
2. OBS: Settings, Video: 1280 × 720 or 1920 × 1080, 30 frames each second. Output: H.264, MP4 (or MKV, and then Remux).
3. Scene STUDIO: image `media/studio.png` at the back, media source `media/green.mp4` (loop) in front. The studio picture is larger than the canvas: right click, Transform, Fit to screen.
4. Filter on the media source: **Chroma Key**. The wall has folds and dark corners, and green light falls on the shoulders, as in a small studio. Change similarity and smoothness, until no green is left, and the dark suit has no holes.
5. Name title: a colored box and two lines of text in the lower third, together in a group. At the start it is hidden.
6. Give the group a move-in transition (Show Transition), and make a hotkey for it.
7. Second scene: the person small, and `clip_A.mp4` large (picture in picture).
8. Record at least 8 seconds of the first scene. Show the title after about 2 seconds, and leave it on.
9. `python3 check.py key recording.mp4`.
10. Do it live: your phone or webcam, a green cloth, two lamps. What is hard about hair and glasses?""",
checks=r"""
num :: The CODE :: 1546 :: 0 ::  :: Key, background, person and title. :: check.py key.
num :: Difference of the light :: 0.678 :: 2 :: stops :: log₂ 1.6. More than half a stop: move the lamps. :: ln 1.6/ln 2.
mc :: The shoulders of the person have a green edge. What helps first? :: More distance between the person and the wall, and despill :: More light on the wall only :: A higher bit rate :: A larger microphone :: Green light comes back from the wall.
mc :: Why does a studio use green and not red? :: Skin has much red, and cameras see green best :: Green is cheaper :: Red hurts the eyes :: The law says so :: Blue is possible too.
mc :: Sound and picture of your recording are 3 frames apart. What do you use in OBS? :: The sync offset of the audio source :: The gain :: The color filter :: Another scene :: 100 ms at 30 frames each second.
""", fixes="""
"the studio picture is not in the corners" :: The order of the sources: the background must be at the bottom of the list, and fill the picture.
"the key took the face away" :: Less similarity.
"the name title must come in after the start" :: Hide it, start the recording, then show it.
""", sol="Chroma key: similarity about 400, smoothness 80, spill reduction 100 (try your own values). The title lies between 75% and 93% of the height.", more="Connect a second computer or phone as a remote control (OBS WebSocket).")

lab(5, "Edit after a paper list", tool="DaVinci Resolve", time="75 min", tested=tc("DaVinci Resolve"), links=[Z, DR],
goal="Cut five shots exactly to the frame, after an edit decision list. One sound starts before its picture (J-cut).",
hand=r"""
Time code with 30 frames each second: hours:minutes:seconds:frames.

Compute the length from 00:00:06:20 to 00:00:09:20 in frames. Then write 390 frames as a time code.""",
steps="""
1. Do the calculation by hand.
2. Project: 1280 × 720, 30 frames each second. Import the five clips of the film. Each one shows its own time code.
3. Cut after this list. "Out" is the first frame that is **not** in the edit:
| Shot | Clip | In | Out
| 1 | A | 00:02:00 | 00:05:00
| 2 | C | 00:01:15 | 00:03:15
| 3 | B | 00:05:00 | 00:08:00
| 4 | E | 00:00:10 | 00:02:10
| 5 | D | 00:06:20 | 00:09:20
4. All cuts are hard cuts, without a transition and without a gap.
5. The sound of shot 3 begins 15 frames before its picture. Unlink picture and sound, and pull the sound to the left.
6. The whole edit has exactly 13 seconds. Export H.264 with 30 frames each second. Do not scale or move the picture: the strip of blocks at the bottom tells the check which frame it sees.
7. `python3 check.py edit cut.mp4`.
8. Export the list as EDL (File, Export, Timeline), and open it with a text editor. Find your five shots.
9. Cut the same clips again with three wipes and a zoom. Which version is better for the news, and why?""",
checks=r"""
num :: The CODE :: 9120 :: 0 ::  :: Five shots, right to one frame, and the J-cut. :: check.py edit.
num :: Length of shot 5 :: 90 :: 0 :: frames :: 3 seconds. :: 6:20 to 9:20.
num :: Seconds in 390 frames :: 13 :: 0 :: s :: 00:00:13:00. :: Divide by 30.
num :: Time of the third cut in the picture (B to E) :: 8 :: 0 :: s :: 3 + 2 + 3. :: Add the first three shots.
mc :: What does a J-cut do to the viewer? :: He hears the new place before he sees it, and the cut feels soft :: The picture becomes brighter :: It makes the film shorter :: It repairs bad sound :: Used in almost every interview.
""", fixes="""
"begins 1 frames too late" is allowed, 2 are not :: Look at the time code in the picture, not only at the ruler.
"the edit has 389 frames" :: The last frame is missing, or there is a gap.
Table marks :: Time codes in the list are seconds and frames after the minute: 00:02:00 is 2 seconds.
""", sol="Frames in the source: A 60 to 149, C 45 to 104, B 150 to 239, E 10 to 69, D 200 to 289. Cuts at 3, 5, 8 and 10 s. The sound of B begins at 4.5 s.", more="Make a multicam edit: five clips as five cameras, and switch live with the keys 1 to 5.")

lab(6, "Small file, good picture", tool="FFmpeg", time="75 min", tested="Tested with FFmpeg 6.1", links=[Z, FF],
goal="Encode a fast camera move for a channel with only 1.5 Mbit/s. Measure the quality with SSIM, and learn what presets, CRF and key frames do.",
hand=r"""
A station keeps 30 days of recordings with 8 Mbit/s, 24 hours each day.
$ S=\frac{8\cdot10^6\cdot86\,400\cdot30}{8}
Compute the storage in TB. How many TB do you need with a second copy and 20% reserve?""",
steps="""
1. Do the calculation by hand.
2. Encode with constant quality: `ffmpeg -i media/sport.mp4 -c:v libx264 -preset medium -crf 23 -pix_fmt yuv420p crf23.mp4`. Then 18, 28 and 33.
3. Measure each one: `python3 check.py encode crf23.mp4`. It shows bit rate, SSIM and PSNR. Draw SSIM over the bit rate.
4. Why does CRF 18 need fourteen times more than CRF 28? Look for the grain in the picture.
5. Now with a fixed rate: `-b:v 1.5M` with the presets ultrafast, veryfast, medium and slow. Note time and SSIM.
6. The rules: H.264, at most 1.5 Mbit/s, SSIM of 0.930 or more, a key frame at least every 2 seconds (`-g 60`).
7. Try the same with H.265 (`libx265`) and 1 Mbit/s. How much better is it?
8. Play the file while you jump forward and back. What do the key frames change?""",
checks=r"""
num :: The CODE :: 3768 :: 0 ::  :: Rate, quality, key frames. :: check.py encode.
num :: Storage for 30 days :: 2.59 :: 1 :: TB :: 1 MB/s · 2,592,000 s. :: Bits to bytes: divide by 8.
num :: With a copy and 20% reserve :: 6.22 :: 1 :: TB :: 2.592 · 2 · 1.2. :: Multiply.
rng :: SSIM with CRF 23 :: 0.930 :: 0.950 ::  :: About 0.940 at 2.3 Mbit/s. :: Preset medium.
rng :: SSIM with the preset ultrafast at 1.5 Mbit/s :: 0.86 :: 0.905 ::  :: About 0.883: fast, but not good. :: Same rate, other preset.
mc :: The channel changes slowly: the picture comes after 6 seconds. What do you change? :: The distance of the key frames: 1 to 2 seconds :: The size of the picture :: The sound :: The color space :: The decoder waits for a key frame.
mc :: Why is grain so expensive? :: It is random and different in each picture, so nothing can be predicted :: It is dark :: It has much color :: It is large :: Clean pictures need fewer bits.
""", fixes="""
The SSIM is about 0.6 :: Your file has another frame rate, or one frame more or less at the start.
"a key frame is needed" :: `-g 60` for 30 frames each second.
""", sol="ffmpeg -i media/sport.mp4 -c:v libx264 -preset medium -b:v 1.5M -g 60 -pix_fmt yuv420p out.mp4\n\nHere: 1.44 Mbit/s, SSIM 0.937. H.265 with only 0.96 Mbit/s: 0.938.", more="Make a ladder for streaming (240p, 360p, 720p) with HLS: `-f hls`. Open the playlist with VLC.")

lab(7, "One minute of master control", tool="FFmpeg, VLC", time="75 min", tested="Tested with FFmpeg 6.1. VLC is not tested here", links=[Z, FF, VL],
goal="Build a playout of exactly one minute from eight parts: right order, right time, no black, and every part equally loud. Then send it as a stream.",
hand=r"""
The list has parts with 5, 10, 10, 5, 5, 10, 10 and 5 seconds.

Write the start time of each part. Then compute the gain for a clip with −31 LUFS that must play with −23 LUFS.""",
steps="""
1. Do the calculation by hand.
2. The list. C is the station ident, and must start at 0 s and at exactly 30 s:
| Start | Clip | Length
| 0 | C | 5 s
| 5 | A | 10 s
| 15 | B | 10 s
| 25 | D | 5 s
| 30 | C | 5 s
| 35 | E | 10 s
| 45 | A | 10 s
| 55 | D | 5 s
3. The clips have very different levels. Measure each one: `ffmpeg -i media/clip_A.mp4 -af ebur128 -f null -`. Make new files with −23 LUFS (`-af volume=…dB`). Listen: it is one music, but nobody has set the levels.
4. Put them together with the concat filter, or with a list file and `-f concat`. Always take the first seconds of a clip.
5. The output is an MPEG transport stream: `-f mpegts minute.ts`, H.264, 1280 × 720, 30, AAC 48 kHz.
6. `python3 check.py playout minute.ts`.
7. Send it: `ffmpeg -re -i minute.ts -c copy -f mpegts "udp://127.0.0.1:1234"`. Open `udp://@:1234` in VLC. What does `-re` do?
8. Write the log of this minute as for the NTC and for the customer: time, title, length, "played" or "not played".
9. What happens if clip B is missing at the time of playing? Plan the fallback: which file, who gets the alarm?""",
checks=r"""
num :: The CODE :: 5234 :: 0 ::  :: Order, time and level. :: check.py playout.
num :: Start of clip E :: 35 :: 0 :: s :: 5 + 10 + 10 + 5 + 5. :: Add the parts before.
num :: Gain for the clip with −31 LUFS :: 8 :: 0 :: dB :: −23 + 31. :: Difference.
num :: Commercials in one hour with 18 minutes allowed, 30 s each :: 36 :: 0 ::  :: 18 · 2. :: The KBP code has its own limits. Look up the present text.
mc :: What is the advantage of a transport stream over MP4 for playout? :: It can be cut and joined at each point, and it lives with errors on the line :: It is smaller :: It has better colors :: It plays only at home :: MP4 needs its index.
""", fixes="""
The minute has 60.04 s :: Cut the parts by frames, and let the video decide the length, not the sound.
"has −33 LUFS, not −23" :: Change the level of the clips before you join them.
""", sol="Gains, measured here: each clip brought to −23 LUFS with one volume filter. Then:\nffmpeg -t 5 -i n_C.mp4 -t 10 -i n_A.mp4 … -filter_complex \"[0:v][0:a][1:v][1:a]…concat=n=8:v=1:a=1[v][a]\" -map \"[v]\" -map \"[a]\" … -f mpegts minute.ts", more="Write a small program that reads a CSV list, checks if all files are there, and builds the playout for a whole day.")

lab(8, "Captions that everybody can read", tool="Subtitle Edit", time="60 min", tested=tc("Subtitle Edit"), links=[Z, SE],
goal="Write closed captions for the program: complete, in time with the voice, and slow enough to read. RA 10905 asks TV stations for captions.",
hand=r"""
A person reads about 15 characters in one second. A sentence has 66 characters.
$ t=\frac{66}{15}
Compute the time. How many lines with at most 37 characters does it need?""",
steps="""
1. Do the calculation by hand.
2. Subtitle Edit: open `voice.flac` (or your clean version) as a video file, and let it draw the waveform.
3. Copy the sentences from `news.txt`, one caption for each sentence. The first and the fifth sentence are long: divide them at the comma into two captions.
4. Set start and end with the waveform. The caption starts with the voice (at most 0.35 s beside it), and does not end before it.
5. Break the lines at a good place: after a comma, not between "the" and "ship". At most two lines, 37 characters each.
6. Look at the column with characters per second: at most 18.
7. Between two captions, leave two empty frames (0.07 s), so that the eye sees the change.
8. Save as SubRip (`.srt`), and run `python3 check.py captions news.srt`.
9. Read the law: who must have captions, and which programs do not need them? Write the source and the date.
10. Watch a film with captions and without sound for five minutes. What is missing? (music, a door, who speaks)""",
checks=r"""
num :: The CODE :: 8053 :: 0 ::  :: Text, time, speed and lines. :: check.py captions.
num :: Time for 66 characters :: 4.4 :: 1 :: s :: 66/15. :: Divide.
num :: Captions in the finished file, when the sentences 1 and 5 have two :: 8 :: 0 ::  :: Four sentences with one caption, two with two. :: Count.
mc :: What is the difference between closed and open captions? :: Closed ones can be switched on and off, open ones are part of the picture :: Closed ones are shorter :: Open ones are free :: Closed ones have no sound :: CC button.
mc :: The voice is too fast for 18 characters each second. What do you do? :: Shorten the text carefully, without changing the meaning :: Make the letters smaller :: Use four lines :: Leave the captions out :: The news must stay true.
""", fixes="""
"the words are not complete" :: The check compares each word with `news.txt`. Numbers and names must be the same.
"two frames without text" :: Subtitle Edit can do this for all captions: Tools, Bridge or minimum gap.
""", sol="Starts of the sentences: 0.62, 6.17, 9.00, 13.02, 17.22 and 22.02 s. Each caption can stay until 0.1 s before the next one.", more="Translate the captions into Filipino. The text becomes longer: how do you keep the speed?")

lab(9, "Final project: a culture program in 30 seconds", m=8, project=True, tool="All tools of the course", time="8 to 12 hours", tested="check.py tested with FFmpeg 6.1. The other programs are not tested here", links=[Z, DR, OB, AU, SE, FF],
goal="""Produce a complete short program, from the voice to the file for the station. It must pass the technical check in one piece.

| Part | Rule
| File | 1920 × 1080, 30 frames each second, H.264, AAC 48 kHz, 2 channels, 26 to 32 s
| Sound | the cleaned voice, −23 LUFS, true peak at most −1 dBTP
| 0 to 3.5 s | speaker in the virtual studio, name title comes in after the start
| 4.4 to 21 s | at least three different clips under the voice
| 22 s to the end | speaker again
| Speaker | the lips fit the voice
| Never | green edges, black pictures
| Captions | `program.srt` beside `program.mp4`""",
hand=r"""
The voice starts at 0.62 s and has six sentences about a dragon ship. `media/green.mp4` is the presenter who speaks this text: at 0 s, picture and voice start together.

Make a table with three columns: time, picture, sound. Which clip fits which sentence? How many frames has a program with 26.2 s?""",
steps="""
1. Write the table (the script). Draw a small picture for each shot.
2. Voice: your result from Lab 2, or your own voice with the same times.
3. Speaker: the key from Lab 4, better in 1920 × 1080. Put your clean voice under the picture, and look at the lips: is the sound in time?
4. Edit: put the voice first, then speaker, clips, speaker. Leave the strip of blocks in the clips.
5. Name title and one more graphic, in one style: two fonts at most, inside the safe area.
6. Color: speaker and clips must fit together. Use the scopes.
7. Mix: voice, and quiet music that you may use. Write the license of each foreign part into a list: the film (CC BY 3.0) and the voice (CC BY 4.0) must be named at the end of your program or in its description.
8. Captions from Lab 8, with the name of the program file.
9. Export, then `python3 check.py program program.mp4`. Correct until the CODE comes.
10. Make a second version for a telephone: 1080 × 1920, with large captions in the picture.
11. Show it to three people without a word. What did they understand?
12. Write the documents: script, list of shots, list of rights, technical data, time plan with roles for a team of four.
13. For the station: one page about how the studio of your school could look, with cameras, light, sound, desk, cable plan and price.""",
checks=r"""
num :: The CODE :: 7689 :: 0 ::  :: File, sound, picture and captions. :: check.py program.
num :: Frames in 26.2 s :: 786 :: 0.2 ::  :: 26.2 · 30. :: Multiply.
num :: Loudness of the program :: -23 :: 4.4 :: LUFS :: Plus or minus 1. :: First line of the check.
mc :: You find a good song on the internet. When may you use it? :: Only with a license from the owner, or if the license text allows it :: Always for 30 seconds :: If you write the name :: At night :: Copyright: RA 8293.
mc :: The clip shows a person who did not agree. What do you do? :: Ask for the permission, or make the person unrecognizable :: Publish quickly :: Turn the sound off :: Make it black and white :: Privacy and respect.
""", fixes="""
"green pixels at 0.0 s" :: The key is not clean in the first frames, or the clip starts before the filter.
"clips run: at least 3" :: The strip of blocks at the lower edge is hidden, for example by your title or by a zoom.
"a black picture" :: A gap in the edit, or a fade from black. Start with the picture.
""", sol="A finished program made with FFmpeg only is in tools/labs/bprod/solutions/make.sh in the repository. It shows all steps, but it is not beautiful. Yours should be.", more="Do it live: OBS with three scenes, one person at the switcher, one speaker, one at the sound, in one take.")
if __name__ == "__main__": write("bprod", SETUP); pack("bprod")
