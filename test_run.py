import asyncio
from async_github.client import GitHubAPI

# Replace this with your actual GitHub token
GITHUB_TOKEN = "ghp_XXXXXXXXXXXXXXXXXXXXXXXXXX"

async def main():
    async with GitHubAPI(GITHUB_TOKEN) as api:
        # Test get_user
        print("🔍 Fetching user...")
        user = await api.get_user("torvalds")
        print("✅ User found:", user["login"], "| Name:", user.get("name"))

        # Test get_repos (paginated)
        print("\n📦 Repositories:")
        async for repo in api.get_repos("torvalds"):
            print("-", repo["name"])

if __name__ == "__main__":
    asyncio.run(main())
