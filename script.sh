tailwindcss -i ./style/input.css -o ./style/output.css --watch &

uvicorn main:app --reload