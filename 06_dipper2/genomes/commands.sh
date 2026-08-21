### Download NCBI's datasets utility:
curl -o datasets 'https://ftp.ncbi.nlm.nih.gov/pub/datasets/command-line/LATEST/linux-amd64/datasets'
chmod u+x datasets

### Use NCBI's datasets utility to download the genome sequences
rm *.fna
rm -fr genome_assemblies.zip
./datasets download genome accession --inputfile assm_accs.txt --include genome --filename genome_assemblies.zip

### Unzip them and make symlinks in curren directory
rm -fr ncbi_dataset/
unzip genome_assemblies.zip
mv  ncbi_dataset/data/GCA_*/GCA_*.fna ncbi_dataset/data/GCF_*/GCF_*.fna .
rm README.md md5sum.txt










