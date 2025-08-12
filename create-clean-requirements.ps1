# This script create a clean requirements.txt file
# by removing local paths and unnecessary comments.

# ! expects a virtual environment to be present
write-host "Activating virtual environment..."
.\.venv\Scripts\activate

write-host "Installing pip-tools and pipreqs..."
pip install pip-tools pipreqs

write-host "Creating clean requirements.txt file..."
## CREATE requirements.in for the docker container
## scan everything in src and create requirements.in. Pin current versions.
## no using the --mode disallows dynamic versioning see pipreqs --help
## NOTE: If ignore does not look like, foldera,folderb but instead spaces are present, pipreqs does not work
pipreqs --ignore ./tests,./.venv --savepath requirements.in ./service

write-host "Compiling requirements.in to requirements.txt..."
## adds all necessary dependencies from requirements.in to requirements.txt
pip-compile requirements.in --output-file requirements.txt

## FAQ:
# I get the resolution error. This is very likely because the same package is installed in different versions. (duplicate package in different versions in requirements.in).
# Solution: Remove the package from requirements.in and requirements.txt and run the pip-compile command again.
