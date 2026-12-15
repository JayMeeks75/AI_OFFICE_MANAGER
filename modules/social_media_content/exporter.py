import os


def write_file(folder, name, lines):

    path = os.path.join(folder, name)

    with open(path, "w", encoding="utf-8") as f:

        for line in lines:
            f.write(line + "\n\n")

    return path


def export_marketing_files(posts, folder):

    facebook = []
    instagram = []
    linkedin = []
    tiktok = []
    image_prompts = []
    hashtags = []
    captions = []

    for p in posts:

        facebook.append(p["post"])
        instagram.append(p["caption"])
        linkedin.append(p["post"])
        tiktok.append(p["topic"])
        image_prompts.append(p["image_prompt"])
        hashtags.append(p["hashtags"])
        captions.append(p["caption"])

    files = []

    files.append(write_file(folder, "facebook_posts.txt", facebook))
    files.append(write_file(folder, "instagram_posts.txt", instagram))
    files.append(write_file(folder, "linkedin_posts.txt", linkedin))
    files.append(write_file(folder, "tiktok_hooks.txt", tiktok))
    files.append(write_file(folder, "image_prompts.txt", image_prompts))
    files.append(write_file(folder, "hashtags_master.txt", hashtags))
    files.append(write_file(folder, "captions.txt", captions))

    return files


def export_outreach(emails, folder):

    path = os.path.join(folder, "outreach_emails.txt")

    with open(path, "w", encoding="utf-8") as f:

        for email in emails:

            f.write(email)
            f.write("\n\n---\n\n")

    return path