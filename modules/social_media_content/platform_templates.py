PLATFORM_TEMPLATES = {

    "facebook": {
        "max_length": 2000,
        "style": "conversational",
        "hashtags": True,
        "emoji": True
    },

    "instagram": {
        "max_length": 2200,
        "style": "caption",
        "hashtags": True,
        "emoji": True
    },

    "linkedin": {
        "max_length": 3000,
        "style": "professional",
        "hashtags": True,
        "emoji": False
    },

    "twitter": {
        "max_length": 280,
        "style": "short",
        "hashtags": True,
        "emoji": True
    },

    "tiktok": {
        "max_length": 300,
        "style": "hook",
        "hashtags": True,
        "emoji": True
    }

}


def get_template(platform):

    platform = platform.lower()

    return PLATFORM_TEMPLATES.get(platform, PLATFORM_TEMPLATES["facebook"])