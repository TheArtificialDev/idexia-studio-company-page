#!/bin/bash
DB=$1
BUCKET="s3://my-backups/postgres"
STAMP=$(date +%Y%m%d_%H%M%S)
FILE="/tmp/${DB}_${STAMP}.sql.gz"

pg_dump $DB | gzip > $FILE
aws s3 cp $FILE $BUCKET/
rm $FILE
echo "Backup of '$DB' uploaded to $BUCKET"
