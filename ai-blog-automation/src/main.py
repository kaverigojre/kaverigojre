
from blog_generator import generate_blog


def main():
    print("===================================")
    print("   AI TECHNICAL BLOG GENERATOR")
    print("===================================")

    topic = input("\nEnter your blog topic: ").strip()
    category = input("Enter blog category: ").strip()

    if not topic or not category:
        print("Topic and category are required.")
        return

    try:
        generate_blog(topic, category)

    except Exception as error:
        print(f"\nError generating blog: {error}")


if __name__ == "__main__":
    main()
