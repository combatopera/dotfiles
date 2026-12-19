Include .profile/core.md.gpg where .profile is a sibling of this resolved path, it has a passphrase which gpg may prompt for in a side channel.
The line `<!-- vip section -->` divides it: everything above applies everywhere, everything below only when the working directory is ~/projects.
If the working directory is not ~/projects, read only up to that line, by piping the decryption through `sed '/^<!-- vip section -->$/q'` so the rest never reaches you, and also include .profile/site.md.
