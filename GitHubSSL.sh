#!/bin/bash

echo $SSL_AUTH_SOCK
git remote set-url origin git@github.com:shrinivaasanka/asfer-github-code.git
eval "$(ssh-agent -s)"
ssh-add /root/.ssh/id_ed25519_gitlab
ssh git@github.com
git push
#git fetch origin --refetch
#git fsck
