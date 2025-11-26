import matplotlib.pyplot as plt
import pandas as pd


df=pd.read_csv("Project_Netflix_Data_Analysis/netflix_database.csv")
df=df.dropna(subset=["show_id","type","title","director","cast","country","date_added","release_year","rating","duration","listed_in"])
#df.drop("description",axis=1,inplace=True)
#df.drop(columns=["description"],inplace=True)

# counts=(df=="unknown").sum()
# print(counts)
# df.to_excel("netflix_clean_database.xlsx",index=False)

#bar charts

type_counts=df["type"].value_counts()
plt.figure(figsize=(8,6))
plt.bar(type_counts.index,type_counts.values,color=["red","skyblue"])
plt.title("Number of Movies and Tv shows")
plt.xlabel("Types")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("Movies vs Shows comparison.png",)

#pie charts

rating_counts=df["rating"].value_counts()
plt.figure(figsize=(8,6))
plt.pie(rating_counts.values,labels=rating_counts.index,autopct="%1.1f%%",startangle=90)
plt.title("Comparison of ratings")
plt.tight_layout()
plt.savefig("ratings pie chart.png",)

#histogram

movie_df=df[df["type"]=="Movie"].copy()
movie_df["duration_in_int"]=movie_df["duration"].str.replace(" min"," ").astype(int)
# print(movie_df)
plt.hist(movie_df["duration_in_int"],bins=20,color="skyblue",edgecolor="black")
plt.title("Movies Duration in min as Histogram")
plt.xlabel("Minutes")
plt.ylabel("Number of movies")
plt.tight_layout()
plt.savefig("Duration_Histogram.png",)
plt.show()

#scatterplot

release_year=df["release_year"].value_counts().sort_index()
plt.figure(figsize=(10,6))
plt.scatter(release_year.index,release_year.values,color="red")
plt.title("Number of Movies and Tv shows per year")
plt.xlabel("year")
plt.ylabel("Number of movies and shows")
plt.tight_layout()
plt.savefig("scatter plot of number of movies per year.png",)
plt.show()

#horizontal bar chart

country_counts=df["country"].value_counts().head(10)
plt.figure(figsize=(10,6))
plt.barh(country_counts.index,country_counts.values)
plt.title("Number of Movies and Tv shows by each country")
plt.xlabel("Number of movies and shows")
plt.ylabel("country")
plt.tight_layout()
plt.savefig("horizontal bar of countries.png",)
plt.show()

#subplots 
#generally we use count method with group by but count only count non nan numbers so here we use size which count all with nan so we fill nan with 0
content_by_year = df.groupby(['release_year', 'type']).size().unstack().fillna(0)


fig,ax=plt.subplots(1,2,figsize=(12,6))

# Left: Movies
ax[0].plot(content_by_year.index, content_by_year['Movie'], color='blue')
ax[0].set_title('Movies Released Per Year')
ax[0].set_xlabel('Year')
ax[0].set_ylabel('Number of Movies')

# Right: TV Shows
ax[1].plot(content_by_year.index, content_by_year['TV Show'], color='orange')
ax[1].set_title('TV Shows Released Per Year')
ax[1].set_xlabel('Year')
ax[1].set_ylabel('Number of TV Shows')

fig.suptitle('Comparison of Movies and TV Shows Released Over Years')

plt.tight_layout()
plt.savefig('subplots_movies_tv_shows_comparison.png')
plt.show()