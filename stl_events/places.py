"""Municipality and ZIP quick-picker data for the St. Louis area."""

from __future__ import annotations

# districts: listed slugs that commonly serve the place.
# other_districts: likely districts that are not in the current event listings.
PLACES: list[dict] = [
    # St. Louis County — listed districts
    {"name": "Affton", "kind": "community", "county": "st-louis-county", "districts": ["bayless", "lindbergh", "mehlville"], "zips": ["63123"]},
    {"name": "Ballwin", "kind": "municipality", "county": "st-louis-county", "districts": ["rockwood", "parkway"], "zips": ["63011", "63021"]},
    {"name": "Bella Villa", "kind": "municipality", "county": "st-louis-county", "districts": ["bayless"], "zips": ["63125"]},
    {"name": "Bel-Nor", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Normandy Schools Collaborative"], "zips": ["63121"]},
    {"name": "Bel-Ridge", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Normandy Schools Collaborative"], "zips": ["63121"]},
    {"name": "Bellefontaine Neighbors", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Riverview Gardens"], "zips": ["63137"]},
    {"name": "Bellerive Acres", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Normandy Schools Collaborative"], "zips": ["63121"]},
    {"name": "Berkeley", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Ferguson-Florissant"], "zips": ["63134"]},
    {"name": "Beverly Hills", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Normandy Schools Collaborative"], "zips": ["63121"]},
    {"name": "Black Jack", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Hazelwood"], "zips": ["63033", "63034"]},
    {"name": "Breckenridge Hills", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Ritenour"], "zips": ["63114"]},
    {"name": "Brentwood", "kind": "municipality", "county": "st-louis-county", "districts": ["brentwood"], "zips": ["63144"]},
    {"name": "Bridgeton", "kind": "municipality", "county": "st-louis-county", "districts": ["parkway"], "other_districts": ["Pattonville", "Ritenour"], "zips": ["63044"]},
    {"name": "Calverton Park", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Ferguson-Florissant"], "zips": ["63135"]},
    {"name": "Charlack", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Ritenour"], "zips": ["63114"]},
    {"name": "Chesterfield", "kind": "municipality", "county": "st-louis-county", "districts": ["parkway", "rockwood"], "zips": ["63005", "63017"]},
    {"name": "Clarkson Valley", "kind": "municipality", "county": "st-louis-county", "districts": ["rockwood"], "zips": ["63005", "63017"]},
    {"name": "Clayton", "kind": "municipality", "county": "st-louis-county", "districts": ["clayton"], "zips": ["63105"]},
    {"name": "Concord", "kind": "community", "county": "st-louis-county", "districts": ["mehlville", "lindbergh"], "zips": ["63128"]},
    {"name": "Cool Valley", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Ferguson-Florissant"], "zips": ["63121"]},
    {"name": "Country Club Hills", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Ferguson-Florissant"], "zips": ["63136"]},
    {"name": "Country Life Acres", "kind": "municipality", "county": "st-louis-county", "districts": ["ladue"], "zips": ["63131"]},
    {"name": "Crestwood", "kind": "municipality", "county": "st-louis-county", "districts": ["lindbergh"], "zips": ["63126"]},
    {"name": "Creve Coeur", "kind": "municipality", "county": "st-louis-county", "districts": ["parkway", "ladue"], "zips": ["63141", "63146"]},
    {"name": "Crystal Lake Park", "kind": "municipality", "county": "st-louis-county", "districts": ["ladue"], "zips": ["63131"]},
    {"name": "Dellwood", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Ferguson-Florissant"], "zips": ["63135", "63136"]},
    {"name": "Des Peres", "kind": "municipality", "county": "st-louis-county", "districts": ["kirkwood"], "zips": ["63131"]},
    {"name": "Edmundson", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Ritenour"], "zips": ["63134"]},
    {"name": "Ellisville", "kind": "municipality", "county": "st-louis-county", "districts": ["rockwood"], "zips": ["63011", "63021"]},
    {"name": "Eureka", "kind": "municipality", "county": "st-louis-county", "districts": ["rockwood"], "zips": ["63025"]},
    {"name": "Fenton", "kind": "municipality", "county": "st-louis-county", "districts": ["rockwood"], "zips": ["63026"]},
    {"name": "Ferguson", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Ferguson-Florissant"], "zips": ["63135"]},
    {"name": "Flordell Hills", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Jennings"], "zips": ["63136"]},
    {"name": "Florissant", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Hazelwood", "Ferguson-Florissant"], "zips": ["63031", "63033", "63034"]},
    {"name": "Frontenac", "kind": "municipality", "county": "st-louis-county", "districts": ["ladue"], "zips": ["63131"]},
    {"name": "Glendale", "kind": "municipality", "county": "st-louis-county", "districts": ["kirkwood"], "zips": ["63122"]},
    {"name": "Glen Echo Park", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Normandy Schools Collaborative"], "zips": ["63121"]},
    {"name": "Grantwood Village", "kind": "municipality", "county": "st-louis-county", "districts": ["lindbergh"], "zips": ["63123"]},
    {"name": "Green Park", "kind": "municipality", "county": "st-louis-county", "districts": ["mehlville"], "zips": ["63123", "63128"]},
    {"name": "Greendale", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Normandy Schools Collaborative"], "zips": ["63121"]},
    {"name": "Hanley Hills", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Normandy Schools Collaborative"], "zips": ["63121"]},
    {"name": "Hazelwood", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Hazelwood"], "zips": ["63042"]},
    {"name": "Hillsdale", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Normandy Schools Collaborative"], "zips": ["63121"]},
    {"name": "Huntleigh", "kind": "municipality", "county": "st-louis-county", "districts": ["ladue"], "zips": ["63131"]},
    {"name": "Jennings", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Jennings"], "zips": ["63136"]},
    {"name": "Kinloch", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Ferguson-Florissant"], "zips": ["63140"]},
    {"name": "Kirkwood", "kind": "municipality", "county": "st-louis-county", "districts": ["kirkwood"], "zips": ["63122"]},
    {"name": "Ladue", "kind": "municipality", "county": "st-louis-county", "districts": ["ladue"], "zips": ["63124"]},
    {"name": "Lakeshire", "kind": "municipality", "county": "st-louis-county", "districts": ["mehlville"], "zips": ["63123"]},
    {"name": "Lemay", "kind": "community", "county": "st-louis-county", "districts": ["hancock-place", "mehlville", "bayless"], "zips": ["63125"]},
    {"name": "Mackenzie", "kind": "municipality", "county": "st-louis-county", "districts": ["bayless"], "zips": ["63123"]},
    {"name": "Manchester", "kind": "municipality", "county": "st-louis-county", "districts": ["parkway", "rockwood"], "zips": ["63011", "63021"]},
    {"name": "Maplewood", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Maplewood Richmond Heights"], "zips": ["63143"]},
    {"name": "Marlborough", "kind": "municipality", "county": "st-louis-county", "districts": ["bayless"], "zips": ["63123"]},
    {"name": "Maryland Heights", "kind": "municipality", "county": "st-louis-county", "districts": ["parkway"], "zips": ["63043", "63146"]},
    {"name": "Mehlville", "kind": "community", "county": "st-louis-county", "districts": ["mehlville"], "zips": ["63125", "63128", "63129"]},
    {"name": "Moline Acres", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Riverview Gardens"], "zips": ["63136"]},
    {"name": "Normandy", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Normandy Schools Collaborative"], "zips": ["63121"]},
    {"name": "Northwoods", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Normandy Schools Collaborative"], "zips": ["63121"]},
    {"name": "Norwood Court", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Normandy Schools Collaborative"], "zips": ["63121"]},
    {"name": "Oakland", "kind": "municipality", "county": "st-louis-county", "districts": ["kirkwood"], "zips": ["63122"]},
    {"name": "Oakville", "kind": "community", "county": "st-louis-county", "districts": ["mehlville"], "zips": ["63129"]},
    {"name": "Olivette", "kind": "municipality", "county": "st-louis-county", "districts": ["ladue"], "zips": ["63132"]},
    {"name": "Overland", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Ritenour"], "zips": ["63114"]},
    {"name": "Pacific", "kind": "municipality", "county": "st-louis-county", "districts": ["rockwood", "meramec-valley-r-iii"], "municipalities": ["pacific"], "zips": ["63069"], "note": "Pacific also extends into Franklin County."},
    {"name": "Pagedale", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Normandy Schools Collaborative"], "zips": ["63133"]},
    {"name": "Pasadena Hills", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Normandy Schools Collaborative"], "zips": ["63121"]},
    {"name": "Pasadena Park", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Normandy Schools Collaborative"], "zips": ["63121"]},
    {"name": "Pine Lawn", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Normandy Schools Collaborative"], "zips": ["63120"]},
    {"name": "Richmond Heights", "kind": "municipality", "county": "st-louis-county", "districts": ["clayton"], "other_districts": ["Maplewood Richmond Heights"], "zips": ["63117"]},
    {"name": "Riverview", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Riverview Gardens"], "zips": ["63137"]},
    {"name": "Rock Hill", "kind": "municipality", "county": "st-louis-county", "districts": ["kirkwood", "webster-groves"], "zips": ["63119"]},
    {"name": "Sappington", "kind": "community", "county": "st-louis-county", "districts": ["lindbergh"], "zips": ["63126", "63128"]},
    {"name": "Shrewsbury", "kind": "municipality", "county": "st-louis-county", "districts": ["webster-groves"], "zips": ["63119"]},
    {"name": "Spanish Lake", "kind": "community", "county": "st-louis-county", "districts": [], "other_districts": ["Hazelwood"], "zips": ["63138"]},
    {"name": "St. Ann", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Ritenour"], "zips": ["63074"]},
    {"name": "St. John", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Ritenour"], "zips": ["63114"]},
    {"name": "Sunset Hills", "kind": "municipality", "county": "st-louis-county", "districts": ["lindbergh"], "zips": ["63127"]},
    {"name": "Sycamore Hills", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Ritenour"], "zips": ["63114"]},
    {"name": "Town and Country", "kind": "municipality", "county": "st-louis-county", "districts": ["parkway", "ladue"], "zips": ["63131"]},
    {"name": "Twin Oaks", "kind": "municipality", "county": "st-louis-county", "districts": ["rockwood"], "zips": ["63021"]},
    {"name": "University City", "kind": "municipality", "county": "st-louis-county", "districts": ["university-city"], "zips": ["63130"]},
    {"name": "Uplands Park", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Normandy Schools Collaborative"], "zips": ["63121"]},
    {"name": "Valley Park", "kind": "municipality", "county": "st-louis-county", "districts": ["valley-park"], "zips": ["63088"]},
    {"name": "Velda City", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Normandy Schools Collaborative"], "zips": ["63121"]},
    {"name": "Velda Village Hills", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Normandy Schools Collaborative"], "zips": ["63121"]},
    {"name": "Vinita Park", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Ritenour"], "zips": ["63114"]},
    {"name": "Warson Woods", "kind": "municipality", "county": "st-louis-county", "districts": ["kirkwood"], "zips": ["63122"]},
    {"name": "Webster Groves", "kind": "municipality", "county": "st-louis-county", "districts": ["webster-groves"], "zips": ["63119"]},
    {"name": "Wellston", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Normandy Schools Collaborative"], "zips": ["63133"]},
    {"name": "Westwood", "kind": "municipality", "county": "st-louis-county", "districts": ["kirkwood"], "zips": ["63131"]},
    {"name": "Wilbur Park", "kind": "municipality", "county": "st-louis-county", "districts": ["bayless"], "zips": ["63123"]},
    {"name": "Wildwood", "kind": "municipality", "county": "st-louis-county", "districts": ["rockwood"], "zips": ["63005", "63038", "63040"]},
    {"name": "Winchester", "kind": "municipality", "county": "st-louis-county", "districts": ["rockwood"], "zips": ["63021"]},
    {"name": "Woodson Terrace", "kind": "municipality", "county": "st-louis-county", "districts": [], "other_districts": ["Ritenour"], "zips": ["63134"]},
    # St. Charles County
    {"name": "Augusta", "kind": "municipality", "county": "st-charles-county", "districts": ["francis-howell"], "zips": ["63332"]},
    {"name": "Cottleville", "kind": "municipality", "county": "st-charles-county", "districts": ["francis-howell"], "other_districts": ["Fort Zumwalt"], "zips": ["63304", "63376"]},
    {"name": "Dardenne Prairie", "kind": "municipality", "county": "st-charles-county", "districts": ["wentzville"], "other_districts": ["Fort Zumwalt"], "zips": ["63368"]},
    {"name": "Defiance", "kind": "community", "county": "st-charles-county", "districts": ["francis-howell"], "zips": ["63341"]},
    {"name": "Flint Hill", "kind": "municipality", "county": "st-charles-county", "districts": ["wentzville", "francis-howell"], "zips": ["63346"]},
    {"name": "Foristell", "kind": "municipality", "county": "st-charles-county", "districts": ["wentzville"], "zips": ["63348"]},
    {"name": "Josephville", "kind": "municipality", "county": "st-charles-county", "districts": ["wentzville"], "zips": ["63385"]},
    {"name": "Lake St. Louis", "kind": "municipality", "county": "st-charles-county", "districts": ["wentzville"], "zips": ["63367"]},
    {"name": "New Melle", "kind": "municipality", "county": "st-charles-county", "districts": ["francis-howell"], "zips": ["63365"]},
    {"name": "O'Fallon", "kind": "municipality", "county": "st-charles-county", "districts": ["francis-howell"], "other_districts": ["Fort Zumwalt"], "zips": ["63366", "63368"]},
    {"name": "Portage des Sioux", "kind": "municipality", "county": "st-charles-county", "districts": [], "other_districts": ["Orchard Farm"], "zips": ["63373"]},
    {"name": "St. Charles", "kind": "municipality", "county": "st-charles-county", "districts": ["city-of-st-charles", "francis-howell"], "zips": ["63301", "63303", "63304"]},
    {"name": "St. Paul", "kind": "municipality", "county": "st-charles-county", "districts": ["wentzville"], "zips": ["63366"]},
    {"name": "St. Peters", "kind": "municipality", "county": "st-charles-county", "districts": ["francis-howell"], "other_districts": ["Fort Zumwalt"], "zips": ["63376"]},
    {"name": "Weldon Spring", "kind": "municipality", "county": "st-charles-county", "districts": ["francis-howell"], "zips": ["63304"]},
    {"name": "Weldon Spring Heights", "kind": "municipality", "county": "st-charles-county", "districts": ["francis-howell"], "zips": ["63304"]},
    {"name": "West Alton", "kind": "municipality", "county": "st-charles-county", "districts": [], "other_districts": ["Orchard Farm"], "zips": ["63386"]},
    {"name": "Wentzville", "kind": "municipality", "county": "st-charles-county", "districts": ["wentzville"], "zips": ["63385"]},
    # St. Louis City
    {"name": "St. Louis City", "kind": "municipality", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "zips": ["63101", "63102", "63103", "63104", "63106", "63107", "63108", "63109", "63110", "63111", "63112", "63113", "63115", "63116", "63118", "63139", "63147"], "note": "St. Louis Public Schools meetings are not in the current listings. Board of Aldermen meetings are included with St. Louis City government."},
    {"name": "Downtown St. Louis", "kind": "neighborhood", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-8", "st-louis-city-ward-14"], "zips": ["63101", "63102", "63103"]},
    {"name": "Soulard", "kind": "neighborhood", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-8"], "zips": ["63104"]},
    {"name": "Lafayette Square", "kind": "neighborhood", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-8"], "zips": ["63104"]},
    {"name": "Central West End", "kind": "neighborhood", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-9"], "zips": ["63108"]},
    {"name": "The Hill", "kind": "neighborhood", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-5"], "zips": ["63110"]},
    {"name": "Tower Grove", "kind": "neighborhood", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-6", "st-louis-city-ward-7"], "zips": ["63110", "63116"]},
    {"name": "Dutchtown", "kind": "neighborhood", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-3", "st-louis-city-ward-6"], "zips": ["63111", "63118"]},
    {"name": "Bevo Mill", "kind": "neighborhood", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-1", "st-louis-city-ward-2"], "zips": ["63116"]},
    {"name": "Holly Hills", "kind": "neighborhood", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-1"], "zips": ["63111"]},
    {"name": "Carondelet", "kind": "neighborhood", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-1", "st-louis-city-ward-3", "st-louis-city-ward-8"], "zips": ["63111"]},
    {"name": "Cherokee Street", "kind": "neighborhood", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "zips": ["63118"]},
    {"name": "Shaw", "kind": "neighborhood", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-6"], "zips": ["63110"]},
    {"name": "Forest Park Southeast", "kind": "neighborhood", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-9"], "zips": ["63110"]},
    {"name": "The Grove", "kind": "neighborhood", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "zips": ["63110"]},
    {"name": "Midtown", "kind": "neighborhood", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-11"], "zips": ["63108"]},
    {"name": "Grand Center", "kind": "neighborhood", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-11"], "zips": ["63103", "63108"]},
    {"name": "Old North", "kind": "neighborhood", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-14"], "zips": ["63107"]},
    {"name": "Hyde Park", "kind": "neighborhood", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-14"], "zips": ["63107"]},
    {"name": "College Hill", "kind": "neighborhood", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-14"], "zips": ["63107"]},
    {"name": "Walnut Park", "kind": "neighborhood", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-13"], "zips": ["63120"]},
    {"name": "North City", "kind": "neighborhood", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "zips": ["63106", "63107", "63113", "63115", "63120", "63147"]},
    {"name": "South City", "kind": "neighborhood", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "zips": ["63104", "63109", "63111", "63116", "63118", "63139"]},
    {"name": "Dogtown", "kind": "neighborhood", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "zips": ["63139"]},
    {"name": "Hi-Pointe", "kind": "neighborhood", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-4"], "zips": ["63139"]},
    {"name": "Southampton", "kind": "neighborhood", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-5"], "zips": ["63109"]},
    {"name": "St. Louis Hills", "kind": "neighborhood", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-2"], "zips": ["63109"]},
    {"name": "Princeton Heights", "kind": "neighborhood", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-2", "st-louis-city-ward-5"], "zips": ["63109"]},
    {"name": "Boulevard Heights", "kind": "neighborhood", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-1", "st-louis-city-ward-2"], "zips": ["63109"]},
    {"name": "Lindenwood Park", "kind": "neighborhood", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-4"], "zips": ["63109"]},
    {"name": "Northampton", "kind": "neighborhood", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-5"], "zips": ["63109"]},
    {"name": "St. Louis City Ward 1", "kind": "ward", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-1"], "zips": [], "note": "Ward 1 residents can follow Board of Aldermen meetings with St. Louis City government. No ward-specific meetings are posted yet."},
    {"name": "St. Louis City Ward 2", "kind": "ward", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-2"], "zips": [], "note": "Ward 2 residents can follow Board of Aldermen meetings with St. Louis City government. No ward-specific meetings are posted yet."},
    {"name": "St. Louis City Ward 3", "kind": "ward", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-3"], "zips": [], "note": "Ward 3 residents can follow Board of Aldermen meetings with St. Louis City government. No ward-specific meetings are posted yet."},
    {"name": "St. Louis City Ward 4", "kind": "ward", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-4"], "zips": [], "note": "Ward 4 residents can follow Board of Aldermen meetings with St. Louis City government. No ward-specific meetings are posted yet."},
    {"name": "St. Louis City Ward 5", "kind": "ward", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-5"], "zips": [], "note": "Ward 5 residents can follow Board of Aldermen meetings with St. Louis City government. No ward-specific meetings are posted yet."},
    {"name": "St. Louis City Ward 6", "kind": "ward", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-6"], "zips": [], "note": "Ward 6 residents can follow Board of Aldermen meetings with St. Louis City government. No ward-specific meetings are posted yet."},
    {"name": "St. Louis City Ward 7", "kind": "ward", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-7"], "zips": [], "note": "Ward 7 residents can follow Board of Aldermen meetings with St. Louis City government. No ward-specific meetings are posted yet."},
    {"name": "St. Louis City Ward 8", "kind": "ward", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-8"], "zips": [], "note": "Ward 8 residents can follow Board of Aldermen meetings with St. Louis City government. No ward-specific meetings are posted yet."},
    {"name": "St. Louis City Ward 9", "kind": "ward", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-9"], "zips": [], "note": "Ward 9 residents can follow Board of Aldermen meetings with St. Louis City government. No ward-specific meetings are posted yet."},
    {"name": "St. Louis City Ward 10", "kind": "ward", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-10"], "zips": [], "note": "Ward 10 residents can follow Board of Aldermen meetings with St. Louis City government. No ward-specific meetings are posted yet."},
    {"name": "St. Louis City Ward 11", "kind": "ward", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-11"], "zips": [], "note": "Ward 11 residents can follow Board of Aldermen meetings with St. Louis City government. No ward-specific meetings are posted yet."},
    {"name": "St. Louis City Ward 12", "kind": "ward", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-12"], "zips": [], "note": "Ward 12 residents can follow Board of Aldermen meetings with St. Louis City government. No ward-specific meetings are posted yet."},
    {"name": "St. Louis City Ward 13", "kind": "ward", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-13"], "zips": [], "note": "Ward 13 residents can follow Board of Aldermen meetings with St. Louis City government. No ward-specific meetings are posted yet."},
    {"name": "St. Louis City Ward 14", "kind": "ward", "county": "st-louis-city", "districts": [], "other_districts": ["St. Louis Public Schools"], "municipalities": ["st-louis-city-ward-14"], "zips": [], "note": "Ward 14 residents can follow Board of Aldermen meetings with St. Louis City government. No ward-specific meetings are posted yet."},
    # Jefferson County, MO
    {"name": "Arnold", "kind": "municipality", "county": "jefferson-county", "districts": ["fox-c-6"], "municipalities": ["arnold"], "zips": ["63010"]},
    {"name": "Festus", "kind": "municipality", "county": "jefferson-county", "districts": ["festus-r-vi"], "municipalities": ["festus"], "zips": ["63028"]},
    {"name": "Crystal City", "kind": "municipality", "county": "jefferson-county", "districts": ["crystal-city-47"], "municipalities": ["crystal-city"], "zips": ["63019"]},
    {"name": "Pevely", "kind": "municipality", "county": "jefferson-county", "districts": ["fox-c-6", "festus-r-vi"], "municipalities": ["pevely"], "zips": ["63070"]},
    {"name": "Byrnes Mill", "kind": "municipality", "county": "jefferson-county", "districts": ["northwest-r-i"], "municipalities": ["byrnes-mill"], "zips": ["63051"]},
    {"name": "Hillsboro", "kind": "municipality", "county": "jefferson-county", "districts": ["hillsboro-r-iii"], "municipalities": ["hillsboro"], "zips": ["63050"]},
    {"name": "De Soto", "kind": "municipality", "county": "jefferson-county", "districts": ["de-soto-73"], "municipalities": ["de-soto"], "zips": ["63020"]},
    {"name": "Herculaneum", "kind": "municipality", "county": "jefferson-county", "districts": ["dunklin-r-v"], "municipalities": ["herculaneum"], "zips": ["63048"]},
    {"name": "High Ridge", "kind": "community", "county": "jefferson-county", "districts": ["northwest-r-i"], "zips": ["63049"]},
    {"name": "House Springs", "kind": "community", "county": "jefferson-county", "districts": ["northwest-r-i"], "zips": ["63051"]},
    {"name": "Imperial", "kind": "community", "county": "jefferson-county", "districts": ["fox-c-6"], "zips": ["63052"]},
    {"name": "Barnhart", "kind": "community", "county": "jefferson-county", "districts": ["fox-c-6"], "zips": ["63012"]},
    {"name": "Cedar Hill", "kind": "community", "county": "jefferson-county", "districts": ["northwest-r-i", "grandview-r-ii"], "zips": ["63016"]},
    {"name": "Dittmer", "kind": "community", "county": "jefferson-county", "districts": ["grandview-r-ii"], "zips": ["63023"]},
    {"name": "Kimmswick", "kind": "municipality", "county": "jefferson-county", "districts": ["fox-c-6"], "zips": ["63053"]},
    # Madison County, IL
    {"name": "Edwardsville", "kind": "municipality", "county": "madison-county", "districts": ["edwardsville-cusd-7"], "municipalities": ["edwardsville"], "zips": ["62025", "62026"]},
    {"name": "Glen Carbon", "kind": "municipality", "county": "madison-county", "districts": ["edwardsville-cusd-7"], "municipalities": ["glen-carbon"], "zips": ["62034"]},
    {"name": "Troy", "kind": "municipality", "county": "madison-county", "districts": ["triad-cusd-2"], "municipalities": ["troy"], "zips": ["62294"]},
    {"name": "Highland", "kind": "municipality", "county": "madison-county", "districts": ["highland-cusd-5"], "municipalities": ["highland"], "zips": ["62249"]},
    {"name": "Granite City", "kind": "municipality", "county": "madison-county", "districts": ["granite-city-cusd-9"], "municipalities": ["granite-city"], "zips": ["62040"]},
    {"name": "Collinsville", "kind": "municipality", "county": "madison-county", "districts": ["collinsville-cusd-10"], "municipalities": ["collinsville"], "zips": ["62234"]},
    {"name": "Alton", "kind": "municipality", "county": "madison-county", "districts": ["alton-cusd-11"], "municipalities": ["alton"], "zips": ["62002"]},
    {"name": "Maryville", "kind": "municipality", "county": "madison-county", "districts": ["collinsville-cusd-10", "edwardsville-cusd-7"], "municipalities": ["maryville"], "zips": ["62062"]},
    {"name": "Wood River", "kind": "municipality", "county": "madison-county", "districts": ["roxana-cusd-1"], "municipalities": ["wood-river"], "zips": ["62095"]},
    {"name": "Bethalto", "kind": "municipality", "county": "madison-county", "districts": ["bethalto-cusd-8"], "municipalities": ["bethalto"], "zips": ["62010"]},
    {"name": "Godfrey", "kind": "municipality", "county": "madison-county", "districts": ["alton-cusd-11"], "zips": ["62035"]},
    {"name": "Roxana", "kind": "municipality", "county": "madison-county", "districts": ["roxana-cusd-1"], "zips": ["62084"]},
    # St. Clair County, IL
    {"name": "Belleville", "kind": "municipality", "county": "st-clair-county", "districts": ["belleville-sd-118", "belleville-thsd-201"], "municipalities": ["belleville"], "zips": ["62220", "62221", "62223", "62226"]},
    {"name": "O'Fallon, IL", "kind": "municipality", "county": "st-clair-county", "districts": ["ofallon-ccsd-90", "ofallon-thsd-203"], "municipalities": ["ofallon-il"], "zips": ["62269"]},
    {"name": "Lebanon", "kind": "municipality", "county": "st-clair-county", "districts": ["lebanon-cusd-9"], "municipalities": ["lebanon"], "zips": ["62254"]},
    {"name": "Mascoutah", "kind": "municipality", "county": "st-clair-county", "districts": ["mascoutah-cusd-19"], "municipalities": ["mascoutah"], "zips": ["62258"]},
    {"name": "Fairview Heights", "kind": "municipality", "county": "st-clair-county", "districts": ["belleville-thsd-201"], "other_districts": ["Pontiac-William Holliday SD 105"], "municipalities": ["fairview-heights"], "zips": ["62208"]},
    {"name": "Swansea", "kind": "municipality", "county": "st-clair-county", "districts": ["belleville-sd-118", "wolf-branch-sd-113", "belleville-thsd-201"], "municipalities": ["swansea"], "zips": ["62226"]},
    {"name": "Shiloh", "kind": "municipality", "county": "st-clair-county", "districts": ["shiloh-village-sd-85", "ofallon-thsd-203"], "municipalities": ["shiloh"], "zips": ["62269"]},
    {"name": "Freeburg", "kind": "municipality", "county": "st-clair-county", "districts": ["freeburg-ccsd-70", "freeburg-chsd-77"], "municipalities": ["freeburg"], "zips": ["62243"]},
    {"name": "Millstadt", "kind": "municipality", "county": "st-clair-county", "districts": ["millstadt-ccsd-160"], "municipalities": ["millstadt"], "zips": ["62260"]},
    {"name": "Dupo", "kind": "municipality", "county": "st-clair-county", "districts": ["dupo-cusd-196"], "zips": ["62239"]},
    # Monroe County, IL
    {"name": "Waterloo", "kind": "municipality", "county": "monroe-county", "districts": ["waterloo-cusd-5"], "municipalities": ["waterloo"], "zips": ["62298"]},
    {"name": "Columbia, IL", "kind": "municipality", "county": "monroe-county", "districts": ["columbia-cusd-4"], "municipalities": ["columbia-il"], "zips": ["62236"]},
    {"name": "Valmeyer", "kind": "municipality", "county": "monroe-county", "districts": ["valmeyer-cusd-3"], "municipalities": ["valmeyer"], "zips": ["62295"]},
    # Jersey County, IL
    {"name": "Jerseyville", "kind": "municipality", "county": "jersey-county", "districts": ["jersey-cusd-100"], "municipalities": ["jerseyville"], "zips": ["62052"]},
    {"name": "Grafton", "kind": "municipality", "county": "jersey-county", "districts": ["jersey-cusd-100"], "municipalities": ["grafton"], "zips": ["62037"]},
    # Macoupin County, IL
    {"name": "Carlinville", "kind": "municipality", "county": "macoupin-county", "districts": ["carlinville-cusd-1"], "municipalities": ["carlinville"], "zips": ["62626"]},
    {"name": "Staunton", "kind": "municipality", "county": "macoupin-county", "districts": ["staunton-cusd-6"], "municipalities": ["staunton"], "zips": ["62088"]},
    {"name": "Gillespie", "kind": "municipality", "county": "macoupin-county", "districts": ["gillespie-cusd-7"], "municipalities": ["gillespie"], "zips": ["62033"]},
    {"name": "Brighton", "kind": "municipality", "county": "macoupin-county", "districts": ["southwestern-cusd-9"], "municipalities": ["brighton"], "zips": ["62012"]},
    {"name": "Bunker Hill", "kind": "municipality", "county": "macoupin-county", "districts": ["bunker-hill-cusd-8"], "municipalities": ["bunker-hill"], "zips": ["62014"]},
    {"name": "Mt. Olive", "kind": "municipality", "county": "macoupin-county", "districts": ["mt-olive-cusd-5"], "municipalities": ["mt-olive"], "zips": ["62069"]},
    {"name": "Girard", "kind": "municipality", "county": "macoupin-county", "districts": ["north-mac-cusd-34"], "zips": ["62640"]},
    {"name": "Virden", "kind": "municipality", "county": "macoupin-county", "districts": ["north-mac-cusd-34"], "zips": ["62690"]},
    # Franklin County, MO
    {"name": "Washington, MO", "kind": "municipality", "county": "franklin-county", "districts": ["washington-mo"], "municipalities": ["washington-mo"], "zips": ["63090"]},
    {"name": "Union, MO", "kind": "municipality", "county": "franklin-county", "districts": ["union-r-xi"], "municipalities": ["union-mo"], "zips": ["63084"]},
    {"name": "Pacific", "kind": "municipality", "county": "franklin-county", "districts": ["meramec-valley-r-iii"], "municipalities": ["pacific"], "zips": ["63069"], "note": "Pacific also extends into St. Louis County."},
    {"name": "Sullivan, MO", "kind": "municipality", "county": "franklin-county", "districts": ["sullivan-c-2"], "municipalities": ["sullivan-mo"], "zips": ["63080"]},
    {"name": "St. Clair, MO", "kind": "municipality", "county": "franklin-county", "districts": ["st-clair-r-xiii"], "municipalities": ["st-clair-mo"], "zips": ["63077"]},
    {"name": "New Haven, MO", "kind": "municipality", "county": "franklin-county", "districts": ["new-haven-mo"], "municipalities": ["new-haven-mo"], "zips": ["63068"]},
    {"name": "Gerald", "kind": "municipality", "county": "franklin-county", "districts": ["franklin-county-r-ii"], "zips": ["63037"]},
    {"name": "Villa Ridge", "kind": "community", "county": "franklin-county", "districts": ["meramec-valley-r-iii", "washington-mo"], "zips": ["63089"]},
    {"name": "Gray Summit", "kind": "community", "county": "franklin-county", "districts": ["meramec-valley-r-iii"], "zips": ["63039"]},
    {"name": "Lonedell", "kind": "community", "county": "franklin-county", "districts": ["lonedell-r-xiv"], "zips": ["63060"]},
    {"name": "Berger", "kind": "municipality", "county": "franklin-county", "districts": ["berger-r-v"], "zips": ["63014"]},
    {"name": "Leslie", "kind": "community", "county": "franklin-county", "districts": ["strain-japan-r-xvi"], "zips": ["63056"]},
    {"name": "Robertsville", "kind": "community", "county": "franklin-county", "districts": ["meramec-valley-r-iii", "spring-bluff-r-xv"], "zips": ["63072"]},
    # Lincoln County, MO
    {"name": "Troy, MO", "kind": "municipality", "county": "lincoln-county", "districts": ["lincoln-county-r-iii"], "municipalities": ["troy-mo"], "zips": ["63379"]},
    {"name": "Moscow Mills", "kind": "municipality", "county": "lincoln-county", "districts": ["lincoln-county-r-iii"], "municipalities": ["moscow-mills"], "zips": ["63362"]},
    {"name": "Hawk Point", "kind": "municipality", "county": "lincoln-county", "districts": ["lincoln-county-r-iii"], "municipalities": ["hawk-point"], "zips": ["63349"]},
    {"name": "Elsberry", "kind": "municipality", "county": "lincoln-county", "districts": ["elsberry-r-ii"], "municipalities": ["elsberry"], "zips": ["63343"]},
    {"name": "Winfield, MO", "kind": "municipality", "county": "lincoln-county", "districts": ["winfield-r-iv"], "municipalities": ["winfield-mo"], "zips": ["63389"]},
    {"name": "Silex", "kind": "municipality", "county": "lincoln-county", "districts": ["silex-r-i"], "municipalities": ["silex"], "zips": ["63377"]},
    {"name": "Foley", "kind": "municipality", "county": "lincoln-county", "districts": ["winfield-r-iv"], "zips": ["63347"]},
    {"name": "Old Monroe", "kind": "municipality", "county": "lincoln-county", "districts": ["winfield-r-iv"], "zips": ["63369"]},
    {"name": "Eolia", "kind": "municipality", "county": "lincoln-county", "districts": ["elsberry-r-ii"], "zips": ["63344"]},
    {"name": "Truxton", "kind": "municipality", "county": "lincoln-county", "districts": ["silex-r-i"], "zips": ["63381"]},
    # Warren County, MO
    {"name": "Warrenton", "kind": "municipality", "county": "warren-county", "districts": ["warren-county-r-iii"], "municipalities": ["warrenton"], "zips": ["63383"]},
    {"name": "Wright City", "kind": "municipality", "county": "warren-county", "districts": ["wright-city-r-ii"], "municipalities": ["wright-city"], "zips": ["63390"]},
    {"name": "Truesdale", "kind": "municipality", "county": "warren-county", "districts": ["warren-county-r-iii", "wright-city-r-ii"], "municipalities": ["truesdale"], "zips": ["63383"]},
    {"name": "Marthasville", "kind": "municipality", "county": "warren-county", "districts": ["warren-county-r-iii"], "municipalities": ["marthasville"], "zips": ["63357"]},
    {"name": "Innsbrook", "kind": "municipality", "county": "warren-county", "districts": ["wright-city-r-ii"], "zips": ["63390"]},
    # Clinton County, IL
    {"name": "Carlyle", "kind": "municipality", "county": "clinton-county", "districts": ["carlyle-cusd-1"], "municipalities": ["carlyle"], "zips": ["62231"]},
    {"name": "Breese", "kind": "municipality", "county": "clinton-county", "districts": ["breese-esd-12", "central-chsd-71"], "municipalities": ["breese"], "zips": ["62230"]},
    {"name": "Trenton, IL", "kind": "municipality", "county": "clinton-county", "districts": ["wesclin-cusd-3"], "municipalities": ["trenton-il"], "zips": ["62293"]},
    {"name": "New Baden", "kind": "municipality", "county": "clinton-county", "districts": ["wesclin-cusd-3"], "municipalities": ["new-baden"], "zips": ["62265"]},
    {"name": "Germantown, IL", "kind": "municipality", "county": "clinton-county", "districts": ["germantown-sd-60", "central-chsd-71"], "municipalities": ["germantown-il"], "zips": ["62245"]},
    {"name": "Aviston", "kind": "municipality", "county": "clinton-county", "districts": ["aviston-sd-21", "central-chsd-71"], "municipalities": ["aviston"], "zips": ["62216"]},
    {"name": "Albers", "kind": "municipality", "county": "clinton-county", "districts": ["albers-sd-63", "central-chsd-71"], "municipalities": ["albers"], "zips": ["62215"]},
    {"name": "Bartelso", "kind": "municipality", "county": "clinton-county", "districts": ["bartelso-sd-57", "central-chsd-71"], "municipalities": ["bartelso"], "zips": ["62218"]},
    {"name": "Beckemeyer", "kind": "municipality", "county": "clinton-county", "districts": ["carlyle-cusd-1"], "zips": ["62219"]},
    {"name": "Damiansville", "kind": "municipality", "county": "clinton-county", "districts": ["damiansville-sd-62", "central-chsd-71"], "zips": ["62215"]},
    # Bond County, IL
    {"name": "Greenville, IL", "kind": "municipality", "county": "bond-county", "districts": ["bond-county-cusd-2"], "municipalities": ["greenville-il"], "zips": ["62246"]},
    {"name": "Pocahontas", "kind": "municipality", "county": "bond-county", "districts": ["bond-county-cusd-2"], "municipalities": ["pocahontas"], "zips": ["62275"]},
    {"name": "Sorento", "kind": "municipality", "county": "bond-county", "districts": ["bond-county-cusd-2"], "municipalities": ["sorento"], "zips": ["62086"]},
    {"name": "Mulberry Grove", "kind": "municipality", "county": "bond-county", "districts": ["mulberry-grove-cusd-1"], "municipalities": ["mulberry-grove"], "zips": ["62262"]},
    {"name": "Smithboro", "kind": "municipality", "county": "bond-county", "districts": ["bond-county-cusd-2"], "zips": ["62284"]},
    {"name": "Pierron", "kind": "municipality", "county": "bond-county", "districts": ["bond-county-cusd-2"], "zips": ["62273"]},
    # Calhoun County, IL
    {"name": "Hardin", "kind": "municipality", "county": "calhoun-county", "districts": ["calhoun-cusd-40"], "municipalities": ["hardin"], "zips": ["62047"]},
    {"name": "Brussels, IL", "kind": "municipality", "county": "calhoun-county", "districts": ["brussels-cusd-42"], "municipalities": ["brussels-il"], "zips": ["62013"]},
    {"name": "Kampsville", "kind": "municipality", "county": "calhoun-county", "districts": ["calhoun-cusd-40"], "municipalities": ["kampsville"], "zips": ["62053"]},
    {"name": "Batchtown", "kind": "municipality", "county": "calhoun-county", "districts": ["calhoun-cusd-40"], "municipalities": ["batchtown"], "zips": ["62006"]},
    {"name": "Hamburg", "kind": "municipality", "county": "calhoun-county", "districts": ["calhoun-cusd-40"], "zips": ["62045"]},
]


def _query_in_name(query: str, name: str) -> bool:
    start = 0
    while True:
        idx = name.find(query, start)
        if idx < 0:
            return False
        after = idx + len(query)
        if not (query[-1].isdigit() and after < len(name) and name[after].isdigit()):
            return True
        start = idx + 1


def search_places(query: str, limit: int = 16) -> list[dict]:
    q = (query or "").strip().lower()
    if not q:
        return []
    digits = "".join(ch for ch in q if ch.isdigit())
    scored: list[tuple[int, dict]] = []
    for place in PLACES:
        name = place["name"].lower()
        zips = place.get("zips") or []
        score = None
        if digits and len(digits) >= 3:
            if any(z.startswith(digits) for z in zips):
                score = 0 if any(z == digits for z in zips) else 1
        if _query_in_name(q, name):
            name_score = 0 if name.startswith(q) or name.endswith(q) else 2
            score = name_score if score is None else min(score, name_score)
        if score is not None:
            scored.append((score, place))
    scored.sort(key=lambda item: (item[0], item[1]["name"]))
    results = []
    seen = set()
    for _, place in scored:
        key = (place["name"], place["county"])
        if key in seen:
            continue
        seen.add(key)
        results.append(place)
        if len(results) >= limit:
            break
    return results
