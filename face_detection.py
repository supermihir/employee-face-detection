import boto3
import json

BUCKET = "employee-face-detection-demo-123"
IMAGE = "employee1.jpg"

s3 = boto3.client("s3")

rekognition = boto3.client("rekognition")

print("Uploading image...")

s3.upload_file(
    f"images/{IMAGE}",
    BUCKET,
    IMAGE
)

print("Image Uploaded")

response = rekognition.detect_faces(
    Image={
        "S3Object": {
            "Bucket": BUCKET,
            "Name": IMAGE
        }
    },
    Attributes=["DEFAULT"]
)

faces = response["FaceDetails"]

print("Number of Faces:", len(faces))

result = {
    "faces": len(faces),
    "details": []
}

for i, face in enumerate(faces):

    confidence = face["Confidence"]

    print(f"Face {i+1}")

    print("Confidence:", confidence)

    result["details"].append({
        "face": i+1,
        "confidence": confidence
    })

with open("result.json", "w") as f:
    json.dump(result, f, indent=4)

print("result.json created")