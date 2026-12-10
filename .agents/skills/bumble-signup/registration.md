# Bumble preparation

The screens of one preparation, in the order this run passed them. A later preparation follows these rules. It does not copy this account's name, birthday, height, chips, or sentences.

The hand does the taps. Bumble is attended: a finger goes on the input channel, at half the Pixel screen point. A control is a random point inside it. The forward arrow and **Continue** are pressed when that screen is filled. **Skip** stays untouched.

The device is a virtual Pixel 6 Pro, GPU on, service keybox, device language English EU. Words typed for the profile are in the language of the place. On a Paris account that language is French, and the on-screen keyboard is French AZERTY. The first letter may stay lowercase when shift does not stick. That lowercase sentence is still the answer.

## Welcome

Yellow screen, Bumble logo.

Tap **Create an account**. Leave **I have an account** untouched.

Chrome may then show **Make Chrome your own**. Tap **Stay signed out**. Leave **Continue as** the Google account untouched.

## Phone

Buy one line from SMSPool when Bumble asks for a number. `scripts/buy_number.py` next to this file does that. The SMS costs less than 20 cents, from a cheap country of the kind Latvia was. If none can be bought under 20 cents, buy one under 30 cents. If the SMSPool API key is not already kept for this project, ask the person for it and do not buy until they give it. Do not print the key. Once that line is bought, do not buy a second country.

Type the national digits on the on-screen keyboard. Tap the page **Continue**, then the verify-number dialog **Continue**, and only then wait for the code.

The native page **Can we get your number, please?** shows the country on the chip. Search the calling code in that list and tap the country. The phone field then uses the telephone pad, and only while that pad is open. The X key on the pad clears the field. On this page the verify dialog is confirmed with **OK**.

The web page **What's your phone number?** has **Change country code**. When the chip is not the bought calling code, open that list, search the calling code, and tap the country. Then type the national digits. The verify dialog on this page is confirmed with **Continue**.

## Puzzle

While the screen says **Verifying browser**, wait. Do not drop the line and do not treat that screen as a failure. The next sheet, **Protecting your account** / **Start Puzzle**, is the app-puzzle skill. Leave **Start Puzzle** untouched. FunCaptcha needs the live page URL, the public key, the Arkose host, the device proxy, the blob as a JSON object, and the page user agent. Apply the token once through `getConfig().onCompleted`. A token without the blob is not accepted.

## Code

Type the code that arrived. Do not type a second code over one that is already in the field.

## Passkey

After the code, **Set up quick sign in** offers a passkey. Tap **Set up later**. Leave **Continue** on that sheet untouched.

## Name and birthday

The first name is a woman's name in the language of the place. The year is from 1990 through 2007. The day and the month are not the same on every account. Confirm the age dialog when it appears.

## Permissions

Location: **While using the app**.

Notifications: **Allow** about four times in five, **Don't allow** the other time.

## Gender and who is shown

Gender: always **Woman**.

Show men. Leave the gender on the profile as Woman.

## Hoping to find

Mark 2 of the 6 options, a different pair on every account.

## Height

A whole number from 157 cm through 186 cm, a different value on every account. The wheel opens with 157 cm in the frame. Press on that row and drag upward slowly, about one row, then hold and lift. Read the framed number before the next drag. Each drag like that raises the value by one centimetre. When the finger has travelled up the wheel, lift and press the framed row again. Do not flick. A drag downward, the same way, lowers the value by one centimetre. The framed value stays inside 157–186. Values the wheel can show outside that band stay unused. **Skip** stays untouched. The forward arrow is pressed when the framed value is the one in the plan.

## Interests

Five chips, a different five on every account. About two or three seconds between taps. A short scroll may show more chips first.

## Lifestyle

Two chips, a different pair on every account.

## Kids

Always **Don't have kids**, plus one of **Don't want kids**, **Open to kids**, **Want kids**, or **Not sure**. That second chip is not the same on every account.

## Values

One religion, with these chances: Agnostic 30, Atheist 35, Catholic 10, Christian 25. Then one politics chip at random. If that chip is below the fold, a slow upward stroke brings the politics row up, and the chip is tapped once it is on screen. **Why we're asking** stays untouched.

## Prompts

When one screen offers several prompts, add a random count from 1 to 3. The words are in the language of the device exit, not the phone locale: a French exit gets French. The first name is a woman's name in that same language.

An agent that launches the autotest writes `first_name` and `prompt_lines` into the plan. The autotest types those lines and does not invent new ones. A script started on its own, with those lines missing, asks the local Cursor agent for them. Only letters the on-screen keyboard has are used. A line already used by another account is not used again. Leave the photo-on-prompt **Add** untouched.

## Photos

The photo library is https://drive.google.com/drive/folders/18cjVNplN1YMTuLnrURxmgU7bpskYJlPq. Download every picture from the next unused numbered «фотки» folder in that library. One folder is one woman. A folder with fewer than four pictures is skipped. The next numbered folder that has at least four is the one that is used. Upload as many as Bumble accepts, up to six when the folder has that many.

Each picture is cropped before upload. The frame has to differ from the frame that opened. One finger does not change it. Both fingers down in the first message, then a short spread, does not change it. The spread that changes it puts one finger down, then the second, waits, moves the fingers apart over about a second, holds, lifts the second finger, then the first. The fingers spread around the face, so the face stays visible and comes closer. They stop about a fifth short of a spread that fills the frame with the figure. Upload stays untouched while the frame still matches the opening.

Photos open on one of two screens, and a run follows the one that is there. The grid says **Put a face to the name** and its sheet says **Upload photos**. The other screen says **Show them who you are** and **Add a photo**; its sheet says **Upload photo**, then the system picker. Facebook, Fill from Facebook, and Take photo stay untouched on both. An empty picker (**No photos or videos**) is that second route with nothing to choose. If **Show them who you are** has no **Add a photo** after an upload, the picture did not stay. Open Recents, swipe the Bumble card away, and tap the Bumble icon. The next screen is the intro. That intro is expected.

The phone locale can stay en-EU. Prompt text still follows the exit country: a device named `[FR]` or a country `FR` gets French.

On the grid, open the first empty photo. On the sheet tap **Upload photos**. Facebook and Take photo stay untouched. In the picker, tap the picture, then **Add**. On **Crop photo**, a two-finger spread around the face changes the frame, then **Upload**. Close stays untouched. After that upload the grid can leave on its own, while it still says Loading, and open **It's cool to be kind**. Back does not return to the grid. **I accept** opens the People tab. A compliment and a SuperSwipe stay untouched.

The forward arrow on the photo grid stays untouched while the slots are still empty.

## Kindness

**It's cool to be kind.** Tap **I accept**.

## Verification offer

A sheet **Let's get verified** that has a close control is optional. Close it with the X and continue. Preparation does not start ID verification or photo verification from that sheet.

## Pose check

A screen that asks for a live photo, or asks the person to stand in a pose, is mandatory verification. Stop there. The virtual camera stays unused. A sheet that can be closed with X is the offer above, and preparation continues after closing it.

## First visit

When the People tab is on screen, the first visit starts at once. The clock does not hold it. It looks through 15 to 20 profiles, dislikes in the majority, likes about 15 to 40 percent, likes not on a fixed step. `warm.py` in the bumble-warm skill then checks the **Liked You** icon. A red badge means someone liked the account. When the badge is missing, that script closes Bumble, opens it again, and checks the icon and the **Liked You** tab. When nobody is there, it stops. Tell the person that there are no likes, and stop the day. A later visit runs when the warming skill is launched again, with `--no-liked-check`. The clock does not start it.

The Bumble icon on the home screen is the yellow glyph. A tap in the empty part of that cell does not open the app.

Open a later visit by tapping that icon. Leave the app from Recents by swiping the Bumble card away. A finger drag on the input channel can fail to dismiss that card. A system swipe on the card does dismiss it. Do not force-stop Bumble.
