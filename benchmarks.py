from fetch import *
groups={'Asia':'China|Turkey (Türkiye)|South Korea|Taiwan|Israel|Japan|India|Pakistan|Hong Kong|Thailand|Singapore|Malaysia|Indonesia|Saudi Arabia|Iran|Vietnam|Philippines|Georgia|Bangladesh|Lebanon|Jordan|United Arab Emirates|Iraq|Nepal|Cyprus|Syria|Kazakhstan|Qatar|Kuwait|Oman|Cambodia|Armenia|Sri Lanka|Palestinian Territories|Uzbekistan|Bahrain|Kyrgyzstan|Yemen|Burma|Laos|Mongolia|Afghanistan|Azerbaijan|Macau|Bhutan|Brunei|Tajikistan|Timor-Leste|Maldives|North Korea|Turkmenistan',
'Europe':'France|United Kingdom|Germany|Italy|Spain|Belgium|Netherlands|Denmark|Poland|Switzerland|Sweden|Austria|Czechia|Russia|Hungary|Norway|Greece|Finland|Portugal|Romania|Bulgaria|Ukraine|Ireland|Slovakia|Serbia|Croatia|Lithuania|Slovenia|Estonia|Latvia|Moldova|Belarus|Bosnia and Herzegovina|Iceland|North Macedonia|Luxembourg|Monaco|Albania|Malta|Serbia and Montenegro|Kosovo|Montenegro|Andorra|Liechtenstein|Faroe Islands|Jersey|Federal Republic of Yugoslavia|Holy See|San Marino|Aland Islands|Gibraltar',
'Americas':'United States|Canada|Brazil|Mexico|Argentina|Puerto Rico|Chile|Colombia|Peru|Guatemala|Panama|Dominican Republic|Costa Rica|Ecuador|Venezuela|Honduras|Martinique|Guadeloupe|Uruguay|Paraguay|Jamaica|El Salvador|Bolivia|Haiti|Cuba|French Guiana|Trinidad and Tobago|Nicaragua|Belize|The Bahamas|Barbados|Antigua and Barbuda|Greenland|Grenada|Suriname|Virgin Islands|Saint Kitts and Nevis|Guyana|Netherlands Antilles|Saint Lucia|Bermuda|Cayman Islands|Dominica|Saint Vincent and the Grenadines|Anguilla|Aruba|Bonaire, Saint Eustatius and Saba|Curacao|Montserrat|Saint Martin',
'Oceania':'Australia|New Zealand|Papua New Guinea|Guam|Fiji|New Caledonia|American Samoa|French Polynesia|Niue|Solomon Islands|Northern Mariana Islands|Samoa|United States Minor Outlying Islands|Vanuatu|Christmas Island|Kiribati|Micronesia'}
def read(url):
 return json.load(u.urlopen(url,timeout=60))
actual=read('https://clinicaltrials.gov/api/v2/stats/field/values?fields=LocationCountry')[0]
wb=read('https://api.worldbank.org/v2/country?format=json&per_page=400')[1]
alias={'Congo, Dem. Rep.':'Democratic Republic of the Congo','Gambia, The':'The Gambia','Somalia, Fed. Rep.':'Somalia'}
low=[alias.get(x['name'],x['name']) for x in wb if x['incomeLevel']['id']=='LIC' and alias.get(x['name'],x['name']) in countries]
def count(names):
 return get(**({'query.term':query(names)} if names else {}),fields='NCTId',pageSize=1)['totalCount']
meta=dict(date=str(datetime.date.today()),globalN=count([]),unknown=actual['missingStudiesCount'],low=low,countries=countries,counts={i['value']:i['studiesCount'] for i in actual['topValues'] if i['value'] in countries},regions={k:count(v.split('|')) for k,v in groups.items()})
Path('meta.json').write_text(json.dumps(meta))
print(meta['regions'],meta['low'])
