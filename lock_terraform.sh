# bin/bash
# run this in terraform directory
mkdir terraform_keys && \
mv terraform.* terraform_keys/. && \
tar -czf - terraform_keys | gpg --symmetric --cipher-algo AES256 -o terraform_keys.tar.gz.gpg && \
rm -rf terraform_keys