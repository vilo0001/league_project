import streamlit as st
import requests
from bs4 import BeautifulSoup

website = requests.get("https://www.leagueoflegends.com/en-us/news/tags/patch-notes/")

soup = BeautifulSoup(website.content, "html.parser")

league_patches = []

def getPatchNotes():
    global league_patches
    # Find the div with links to each new patch.
    content_div = soup.find('div', class_='sc-4d29e6fd-0 hzTXxn')
    if content_div:
        # Find all the links and add them to league_patches.
        for a in content_div.find_all('a'):
            if(f"https://www.leagueoflegends.com{a["href"]}" not in league_patches):
                league_patches.insert(0, f"https://www.leagueoflegends.com{a["href"]}")
        # Sort the set in reverse so the newest patch is first.
        league_patches = sorted(league_patches, reverse=True)
    else:
        st.error("❌ Error: Patch notes not found.")

def getChampions(links: list):
    for patch in links:
        website = requests.get(patch)
        soup = BeautifulSoup(website.content, "html.parser")

        content_div = soup.find("h2", class_="patch-champions")
        if content_div:
            print("Hello :3") # Ikke færdig.
        else:
            st.error("❌ Error: Champions couldn't be found.")    
    return links


# Initialize the patch notes.
getPatchNotes()

st.set_page_config(layout="centered")

st.title("League of Legends")
st.header("Patch notes stats")

st.write("Hello :3")

st.write(league_patches)