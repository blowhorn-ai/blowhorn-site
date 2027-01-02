# See your voice count


> Find how many voices your plan includes, how many you have, and which sit out.


A voice is a profile in your organization. Your plan includes a number of them
(see [Voices and destinations](/docs/reference/voices-and-destinations/)).

## In the app

1. Open **Profiles**.
2. Read the line above **Add profile**: for example "2 of 5 voices".
3. If you have more voices than your plan includes, a sentence under it names
   the ones that sit out. Press **Manage your plan** to open your account page.
4. When every included voice is in use, **Add profile** warns you that the new
   profile would sit out until your plan includes it.

The line appears only when plan checks are on (`BLOWHORN_ENTITLEMENT=required`).
If Blowhorn cannot confirm your plan, the screen says posts wait until it can.

## In a terminal

```bash
blowhorn auth status --json
```

Under `attestation.voices`, `included` is the plan's count (`null` means no
cap), `counted` is how many voices you have, and `sitting_out` lists the
profiles that are left alone, the ones added last.

## Related

- [Plans and limits](/docs/reference/plans/)
- [Plans, offline use and lapses](/docs/explanation/plans/)

