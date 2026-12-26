# bin/bash
# run this in terraform directory
rm -f -- terraform_keys.tar.gz.gpg.backup && \
cp terraform_keys.tar.gz.gpg terraform_keys.tar.gz.gpg.backup && \
gpg --decrypt terraform_keys.tar.gz.gpg > terraform_keys.tar.gz && \
tar -xzvf terraform_keys.tar.gz && \
rm terraform_keys.tar.gz && \
rm terraform_keys.tar.gz.gpg && \
mv terraform_keys/* . && \
rm -rf terraform_keys