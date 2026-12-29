---
draft: true
title: "Invite your team"
description: "Invite people to your Blowhorn organization by email address, see who has not answered yet, and take an invitation back."
weight: 66
---

Invite people to your organization from the command line. To invite people to
follow a LinkedIn page instead, see
[Invite connections to a LinkedIn page](/docs/how-to/grow/invite-to-a-linkedin-page/).

Before you start:

- [Sign in](/docs/how-to/set-up/sign-in/), and select the organization you are inviting people to.
- You need the **Manage Invitations** permission in that organization. Without
  it, ask an administrator to send the invitation.
- **Whoever accepts becomes a member of the whole organization.** Do not invite
  a client or a partner who should not be one.

## Send an invitation

1. Collect the email address each person signs in to Blowhorn with, or will sign
   up with. The address has to match exactly, capital letters included.
2. Check the invitation. This sends nothing:

   ```bash
   blowhorn org invite ana@example.com bo@example.com \
     --message "We launch on Tuesday. Here is what I need from you." --dry-run
   ```

3. Run it again without `--dry-run`. Blowhorn emails each address a link.
4. Send your message yourself, with the **Accept link** the command printed. The
   email Blowhorn sends does not show the message.

The invitation stays open for 14 days. To change that, add
`--expires-in-days` with a number from 1 to 90.

Every person needs a full address. A whole domain (`@example.com`) is refused,
and so is an empty list, because an invitation with no address could be accepted
by anybody who has the link.

## See who has not answered

```bash
blowhorn org invitations
```

The list holds the invitations somebody can still accept, the soonest to expire
first. **Accepted** counts the people who already have. One made somewhere else
may say **A WHOLE DOMAIN** or **ANYBODY WITH THE LINK**: take it back if you did
not mean it to be that open.

## Take an invitation back

Copy the id from the list:

```bash
blowhorn org uninvite 7c9e6679-7425-40de-944b-e07fc1f90ae7
```

The link stops working for every address on that invitation. Somebody who has
already accepted stays a member.

## If the outcome is unknown

When the connection drops after an invitation was sent, Blowhorn cannot tell
whether it was made, and says so
([blowhorn-engine-1056](/docs/reference/error-codes/blowhorn-engine-1056/)).
Do not send it again yet: a second invitation emails everybody again. Run
`blowhorn org invitations` first. If the invitation is listed, it was made. If
it is not, invite them again.

Every flag is in [`blowhorn org`](/docs/reference/cli/org/).
