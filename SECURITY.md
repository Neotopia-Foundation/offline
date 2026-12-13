# Security

`neotopia-offline.md` tells an AI agent to download files and run commands on your computer. Use a version that you can check.

## Use a released version
1. Use a link with a version number, not the `main` branch. Example:
   `https://raw.githubusercontent.com/neotopia-foundation/offline/v0.2.0/neotopia-offline.md`
2. Each release lists the SHA-256 of the file. Check it before you give the file to your agent:
   - macOS and Linux: `shasum -a 256 neotopia-offline.md`
   - Windows PowerShell: `Get-FileHash neotopia-offline.md`
3. Stop if the checksum differs. Read what the agent plans to do. The guide tells the agent to show the file list and the total size and to wait for your "yes".

## What the guide does not do
- It sends no data to the foundation. It has no telemetry.
- It contains no binaries. The agent downloads programs from their publishers and checks the publishers' checksums.
- It does not ask for passwords or personal documents.

## Keep your private copy separate

The agent offers instructions only. A hosted agent can send your conversation to its provider. Never share credentials, account names, export links, health details or personal files with it. Start in an empty library folder. Keep existing private volumes closed. Only approve the library plan after checking its destination and size.

End the agent session before you sign in, export or open private data. Keep the encrypted container and its mount point outside the library and any shared or synced folder. The downloader checksums files under the library root. Never point it at the whole drive.

Test your copy offline yourself. Keep it out of library manifests, reports, local AI, Wi-Fi services and handover copies. Never post personal data or backup details in issues.

## Report a problem
Report these privately:
- a dangerous instruction in the guide,
- a link to a changed or unsafe file,
- a sign that someone changed this repository without review.

Open a private security advisory in this repository: Security > Report a vulnerability. Do not post it in a public issue.
