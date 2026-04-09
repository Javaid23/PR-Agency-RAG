import asyncio
from sqlalchemy import select
from database import engine, AsyncSessionLocal, Base
from models import Profile
from services.embedding import embed_text

SEED_PROFILES = [
    {
        "name": "Ahmed Khan",
        "email": "ahmed.khan@gmail.com",
        "profile_link": "https://linkedin.com/in/ahmed-khan",
        "summary": "Sports journalist covering cricket and PSL with a decade of experience across major Pakistani outlets. Known for deep analytical match reporting and player interviews. Regular contributor to broadcast panels and digital sports desks.",
        "tags": ["sports", "cricket", "lahore", "journalist"],
        "past_clients": ["PSL", "Pepsi", "ARY Sports"],
    },
    {
        "name": "Sana Malik",
        "email": "sana.malik@gmail.com",
        "profile_link": "https://linkedin.com/in/sana-malik",
        "summary": "Tech and startup reporter focused on SaaS, fintech, and early-stage founders in Pakistan. Covers funding rounds, product launches, and innovation policy. Strong network across Karachi and Islamabad startup ecosystems.",
        "tags": ["tech", "startups", "fintech", "karachi", "journalist"],
        "past_clients": ["Zameen", "Airlift", "Systems Limited"],
    },
    {
        "name": "Hira Qureshi",
        "email": "hira.qureshi@gmail.com",
        "profile_link": "https://linkedin.com/in/hira-qureshi",
        "summary": "Fashion and lifestyle influencer known for modest fashion trends and luxury brand collaborations. Produces high-quality Instagram reels and lookbooks. Based in Lahore with a national audience.",
        "tags": ["fashion", "lifestyle", "lahore", "influencer"],
        "past_clients": ["Khaadi", "Sapphire", "Alkaram"],
    },
    {
        "name": "Bilal Siddiqui",
        "email": "bilal.siddiqui@gmail.com",
        "profile_link": "https://linkedin.com/in/bilal-siddiqui",
        "summary": "Political analyst and journalist covering elections, parliament, and governance reforms. Known for long-form explainers and TV debates. Based in Islamabad with national reach.",
        "tags": ["politics", "current affairs", "islamabad", "journalist"],
        "past_clients": ["Geo News", "Dawn", "PTV"],
    },
    {
        "name": "Ayesha Noor",
        "email": "ayesha.noor@gmail.com",
        "profile_link": "https://linkedin.com/in/ayesha-noor",
        "summary": "Entertainment blogger covering Pakistani dramas, celebrity interviews, and Bollywood crossovers. Runs a popular YouTube channel with weekly reviews and behind-the-scenes features.",
        "tags": ["entertainment", "bollywood", "karachi", "blogger"],
        "past_clients": ["Hum TV", "ARY Digital", "Coke Studio"],
    },
    {
        "name": "Farhan Iqbal",
        "email": "farhan.iqbal@gmail.com",
        "profile_link": "https://linkedin.com/in/farhan-iqbal",
        "summary": "Travel and food content creator spotlighting hidden gems across Pakistan. Produces cinematic travel guides and restaurant reviews. Strong engagement on TikTok and Instagram.",
        "tags": ["travel", "food", "lahore", "influencer"],
        "past_clients": ["Coca-Cola", "Foodpanda", "Tourism Pakistan"],
    },
    {
        "name": "Nadia Farooq",
        "email": "nadia.farooq@gmail.com",
        "profile_link": "https://linkedin.com/in/nadia-farooq",
        "summary": "Business reporter focusing on banking, capital markets, and corporate earnings. Delivers data-driven stories and weekly market analysis. Based in Karachi with strong finance readership.",
        "tags": ["finance", "business", "karachi", "journalist"],
        "past_clients": ["HBL", "MCB", "PSX"],
    },
    {
        "name": "Zara Rehman",
        "email": "zara.rehman@gmail.com",
        "profile_link": "https://linkedin.com/in/zara-rehman",
        "summary": "Digital creator covering beauty, wellness, and lifestyle trends with a strong female audience. Known for honest product reviews and brand storytelling.",
        "tags": ["beauty", "lifestyle", "islamabad", "influencer"],
        "past_clients": ["L'Oreal", "Nivea", "Olivia"],
    },
    {
        "name": "Usman Tariq",
        "email": "usman.tariq@gmail.com",
        "profile_link": "https://linkedin.com/in/usman-tariq",
        "summary": "Football journalist and commentator specializing in national league coverage and international tournaments. Produces match previews and tactical breakdowns.",
        "tags": ["sports", "football", "karachi", "journalist"],
        "past_clients": ["PSL", "Pepsi", "SportsPlus"],
    },
    {
        "name": "Mariam Yousuf",
        "email": "mariam.yousuf@gmail.com",
        "profile_link": "https://linkedin.com/in/mariam-yousuf",
        "summary": "Startup founder turned influencer who mentors female entrepreneurs and speaks on innovation and leadership. Shares founder stories and growth lessons.",
        "tags": ["startups", "leadership", "lahore", "influencer"],
        "past_clients": ["NIC", "Plan9", "WomenX"],
    },
]

async def seed():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)

    async with AsyncSessionLocal() as session:
        existing = await session.execute(select(Profile))
        if existing.scalars().first():
            return

        for data in SEED_PROFILES:
            combined = (
                f"{data['name']}. {data['summary']}. Tags: {', '.join(data['tags'])}. "
                f"Past clients: {', '.join(data['past_clients'])}"
            )
            embedding = await embed_text(combined)
            profile = Profile(**data, embedding=embedding)
            session.add(profile)

        await session.commit()

if __name__ == "__main__":
    asyncio.run(seed())
