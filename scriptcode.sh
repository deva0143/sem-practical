echo "Enter the path:"
read path
if [ -d "$path" ]
then
ls "$path"
else
echo "Directory does not exist"
fi