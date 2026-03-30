import psycopg2

conn = psycopg2.connect("dbname=test user=postgres")

# columns: fdcid, name, data type, kcal, amount (what is amount in nutrientinfo)
# put all foundation foods but only some sr legacy and branded foods
# How to find what I need from the remaining two? 
# Maybe I should have a list of things I do need and are not in the foundation foods and then find them in the remaining two json files 
# I have a list now. Its not perfect but its only 100. I can manually fix it 