# Manual steps (the parts that need your hands)

Do the steps in order. After each **REPORT BACK** line, send me what it asks for.

> **Never send me (or paste anywhere):** the Supabase `service_role` / secret key, the database password,
> the Firebase service-account JSON key, your keystore or its passwords. Those stay only on your laptop or
> in the Supabase dashboard. If one is ever pasted somewhere public, tell me and we rotate it.

---

## Part A — do now

### A1. Create the Supabase project (5 minutes, free, no card)

1. Open <https://supabase.com> → **Start your project** → sign in with **GitHub** (muAbdullah78) or Google
   (muabdullah9987@gmail.com). Either is fine. Use the same one forever.
2. If it asks you to create an **organization**: name `Ghauri Town Services`, type *Personal*, plan **Free**.
3. Click **New project**:
   - Name: `ghauri-town-services`
   - Database password: click **Generate a password**, then **copy it into a password manager or a safe
     note on your laptop**. Do not send it to me.
   - Region: **South Asia (Mumbai)**. This is the closest to Islamabad, so the app is fastest from there.
   - Click **Create new project** and wait 1–2 minutes.
4. Open **Project Settings → API Keys** (or **Settings → API**). Find:
   - **Project URL**, which looks like `https://abcdefghijkl.supabase.co`
   - **Publishable key** (older name: **anon public** key), a long string starting `sb_publishable_` or `eyJ`

**REPORT BACK:** the Project URL and the publishable/anon key. These two are public by design (they ship
inside the app), so sending them is safe. Do **not** send the `secret`/`service_role` key.

### A2. Start recruiting 12 closed-test testers (critical path)

Your Play account is a personal account created in 2026, so Google requires **at least 12 testers opted
in for 14 days in a row** before you can publish to everyone. Ask 12–15 real Ghauri Town residents
(family, neighbours, regular customers) for the **Gmail address they use on their Android phone**. Keep
the list in a note. You'll add them in Play Console later (Part C).

**REPORT BACK:** "I have N testers" (you don't need to send their emails yet).

### A3. Answer three operating questions

These become your defaults. You can change them any time in Settings.

1. How many tanker vehicles deliver **at the same time** on a normal day? (1, 2, 3…)
2. On average, how many minutes does one delivery take, door to door, including travel back to the plant?
3. What time should booking for a day close (cutoff)? For example 5:00 PM that same day, or 10:00 PM the night before.

> Why I'm asking: the old defaults (start 7:00 AM, 15 min per delivery, 100 per day, 1 vehicle) don't
> fit in a day. 100 × 15 min = 25 hours, so the last resident would be told "approx. 8:00 AM tomorrow".
> With the number of vehicles, the delivery windows become realistic.

### A4. Confirm the Android app ID

The app's permanent ID on Google Play will be **`com.ghauritown.services`**. It can never be changed
after the first upload. **REPORT BACK:** "OK", or the ID you want instead.

---

## Part B — after I finish the admin console (I'll tell you)

You'll paste the database into Supabase, connect Google sign-in, and make your account the super admin.
I'll write those numbered steps when we get there, so they match the exact screens.

## Part C — Play Store (later)

Signing key, Play Console listing, Data safety, closed test, production. Numbered steps will come at that point.
