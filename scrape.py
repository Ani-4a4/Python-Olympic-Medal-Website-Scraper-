from bs4 import BeautifulSoup
import requests
import csv

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
}

url = 'https://en.wikipedia.org/wiki/All-time_Olympic_Games_medal_table'
response = requests.get(url, headers = headers)
soup = BeautifulSoup(response.text, 'lxml')

table = soup.find('table', class_='wikitable')

# First 2 header rows
column_headers = [
    'Country', 
    'Summer_Gold', 'Summer_Silver', 'Summer_Bronze', 'Summer_Total',
    'Winter_Gold', 'Winter_Silver', 'Winter_Bronze', 'Winter_Total',
    'Combined_Gold', 'Combined_Silver', 'Combined_Bronze', 'Combined_Total'
]

# All the other row data excluding the first 2 header rows
rows = []
for tr in table.find_all('tr')[2:]:
    row_data = []
    for td in tr.find_all('td'):
        row_data.append(td.text.strip())

    if row_data:
        rows.append(row_data)

# Final row for total
final_row = []
tr = table.find('tr', class_= 'sortbottom')
for th in tr.find_all('th'):
      final_row.append(th.text.strip())

with open('olympics.csv', 'w', newline = '', encoding = 'utf-8') as f:
     writer = csv.writer(f)
     writer.writerow(column_headers)
     writer.writerows(rows)
     writer.writerow(final_row)

# Features to add:
# Calculate total medals (Gold + Silver + Bronze)
# Filter countries with 100+ medals
# Sort by total medals
# Create a "top 10" CSV


def calculate_total_medals(rows):
    errors = 0
    for row in rows:
        summer_total = int(row[5].replace(',',''))
        winter_total = int(row[10].replace(',',''))
        stated_total = int(row[15].replace(',',''))

        combined_total = summer_total + winter_total
         
        if combined_total == stated_total:
            continue
        else:
            errors +=1
            print('Totals do not match for this country -> ', row[0],' Calculated total: ',combined_total,'and stated total:',stated_total,'match')
    print('Total number of errors: ',errors)

def filter_countries(rows,min_medals = 100):
    filtered = []
    for row in rows:
       combined_total = int(row[15].replace(',',''))

       if combined_total >= min_medals:
           filtered.append(row)
    print('There were ',len(filtered),' countries with >= 100 medals')
    return filtered
     
def sort_by_medals(rows):
    def get_medal_count(row):
        try:
            return int(row[12].replace(',', ''))
        except:
            return 0
    
    sorted_rows = sorted(rows, key=get_medal_count, reverse=True)
    return sorted_rows

def create_top_10(rows):
    sorted_rows = sort_by_medals(rows)
    top_10 = sorted_rows[:10]
    
    with open('top_10_olympics.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(column_headers)
        writer.writerows(top_10)

if __name__ == "__main__":
    calculate_total_medals(rows)
    filter_countries(rows, min_medals=100)
    create_top_10(rows)


