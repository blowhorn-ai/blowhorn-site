---
title: Welcome
heading: Welcome to Blowhorn
description: Follow these steps to install Blowhorn, sign in, and set up your browser for your operating system.
lead: The Blowhorn browser extension works together with the Blowhorn app on your computer. Follow the steps for your operating system to install the app and set up your browser.
url: /welcome/
layout: onboarding
outputs: [html]
sitemap:
  disable: true
---

{{< onboarding-switch >}}

## 1. Download the Blowhorn app {#download-the-app}

{{< onboarding-os "mac" >}}
[Download](/download/) the disk image, open it, and drag Blowhorn to Applications.
{{< /onboarding-os >}}

{{< onboarding-os "windows" >}}
Download the Windows Preview installer from the [download page](/download/#windows) and follow the [Windows preview install guide](/docs/how-to/set-up/install-on-windows-preview/) to install and verify it.
{{< /onboarding-os >}}

## 2. Sign in to your account {#sign-in}

Open Blowhorn and choose **Sign in**. Your browser opens [your account]({{< cloud-url >}}), where you can create one or log in, and then returns you to the app.

{{< onboarding-os "mac" >}}
From a terminal, `blowhorn auth login` does the same.
{{< /onboarding-os >}}

## 3. Connect your browser profiles {#connect-chrome}

{{< onboarding-os "mac" >}}
On first muster the app lists the browser profiles it found and asks before it connects any of them. It writes one small file your browser reads for each profile you choose. It does not open your browser or change its settings. You can run `blowhorn setup` at any time to check or repeat this step.

When the extension's icon shows connected, you are ready.
{{< /onboarding-os >}}

{{< onboarding-os "windows" >}}
During Windows Preview setup, the app registers the browser connection automatically when it reaches **Getting ready** (`blowhorn setup` is not supported on Windows). A live connection and page action through the browser extension have not yet been verified on Windows - see [Windows extension troubleshooting](/docs/how-to/troubleshoot/extension-connection/#windows-preview) for current status and checks.
{{< /onboarding-os >}}

If your account does not have Blowhorn yet, the app sends you straight to [your account]({{< cloud-url >}}) to start the beta.
