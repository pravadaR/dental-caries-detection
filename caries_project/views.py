import base64

from django.shortcuts import render

from .predict import predict


def home(request):
    context = {}
    if request.method == "POST":
        photo = request.FILES.get("photo")
        if not photo or photo.content_type not in ("image/jpeg", "image/png"):
            context["error"] = "Choose a JPG or PNG photo."
        elif photo.size > 10 * 1024 * 1024:
            context["error"] = "Choose a photo smaller than 10 MB."
        else:
            data = photo.read()  # the photo is not saved to disk
            try:
                score = predict(data)
            except ValueError as e:
                print(e)
                context["error"] = "Could not check this photo. See Terminal for the reason."
            else:
                context["caries"] = score >= 0.5
                context["score"] = round(score * 100)
                context["photo"] = f"data:{photo.content_type};base64,{base64.b64encode(data).decode()}"
    return render(request, "index.html", context)
