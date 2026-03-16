def create_timeline(images_data: list[dict]) -> str:
    
    # מסננים רק תמונות שיש להן תאריך ומכניסים לרשימה חדשה
    valid_list = []
    for item in images_data:
        if "datetime" in item and item["datetime"] != None:
            valid_list.append(item)
    
    # מיון הרשימה לפי זמן (מהישן לחדש)
    valid_list.sort(key=lambda x: x["datetime"])

    # בניית מחרוזת ה-HTML בצורה פשוטה
    html_result = "<html><body>"
    html_result += "<h1>Photo Timeline</h1>"
    html_result += "<ul>"

    # עוברים על כל התמונות ומוסיפים פריט לרשימה
    for img in valid_list:
        date = img.get("datetime")
        name = img.get("filename")
        model = img.get("camera_model", "Unknown")
        
        html_result += "<li>"
        html_result += "<b>Date:</b> " + str(date) + " | "
        html_result += "<b>File:</b> " + str(name) + " | "
        html_result += "<b>Camera:</b> " + str(model)
        html_result += "</li>"

    html_result += "</ul>"
    html_result += "</body></html>"
    
    return html_result
