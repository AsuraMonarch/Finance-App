# 🚀 Deployment Guide

Deploy your AI Assistant App to the cloud!

## Option 1: Streamlit Cloud (Easiest) ⭐

### Prerequisites
- GitHub account
- Code pushed to GitHub

### Steps

1. **Push to GitHub**
   ```bash
   git add .
   git commit -m "Initial commit"
   git push origin main
   ```

2. **Go to Streamlit Cloud**
   - Visit: https://share.streamlit.io

3. **Connect Repository**
   - Click "New app"
   - Select your GitHub repo
   - Set main file: `app.py`
   - Click "Deploy"

4. **Set Secrets**
   - In Streamlit Cloud dashboard
   - Click app settings → Secrets
   - Add `OPENAI_API_KEY=your_key`

5. **Done!**
   - Your app is live at: `https://[username]-[appname].streamlit.app`

## Option 2: Heroku

### Prerequisites
- Heroku account
- Heroku CLI installed

### Steps

1. **Create Heroku App**
   ```bash
   heroku create your-app-name
   ```

2. **Add Buildpack**
   ```bash
   heroku buildpacks:add heroku/python
   ```

3. **Create Procfile**
   ```
   web: streamlit run --server.port $PORT --server.address 0.0.0.0 app.py
   ```

4. **Set Environment Variables**
   ```bash
   heroku config:set OPENAI_API_KEY=your_key
   ```

5. **Deploy**
   ```bash
   git push heroku main
   ```

## Option 3: AWS EC2

### Prerequisites
- AWS account
- EC2 instance running Ubuntu

### Steps

1. **Connect to EC2 Instance**
   ```bash
   ssh -i your-key.pem ec2-user@your-instance-ip
   ```

2. **Install Dependencies**
   ```bash
   sudo apt update
   sudo apt install python3-pip
   pip install -r requirements.txt
   ```

3. **Set Environment Variables**
   ```bash
   export OPENAI_API_KEY=your_key
   ```

4. **Run with Gunicorn**
   ```bash
   pip install gunicorn
   gunicorn -w 4 app:app
   ```

## Option 4: Docker

### Create Dockerfile
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

ENV OPENAI_API_KEY=""

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### Build and Run
```bash
docker build -t ai-assistant .
docker run -p 8501:8501 -e OPENAI_API_KEY=your_key ai-assistant
```

## Option 5: Railway

### Prerequisites
- Railway account

### Steps

1. **Connect GitHub Repository**
   - Go to: https://railway.app
   - Create new project
   - Select GitHub repo

2. **Add Environment Variables**
   - In project settings
   - Add `OPENAI_API_KEY`

3. **Deploy**
   - Railway automatically deploys on push

## Comparison Table

| Platform | Cost | Setup Time | Best For |
|----------|------|-----------|----------|
| Streamlit Cloud | Free tier available | 5 mins | Quick sharing |
| Heroku | ~$7-50/month | 10 mins | Small projects |
| AWS EC2 | Pay-as-you-go | 20 mins | Production apps |
| Docker | Any host | 15 mins | Flexibility |
| Railway | Free tier available | 5 mins | Modern stack |

## Environment Variables

All deployments need `OPENAI_API_KEY` set:

```
OPENAI_API_KEY=sk-your-actual-key-here
```

## Monitoring & Logs

### Streamlit Cloud
- Dashboard shows app performance
- Logs available in deployment

### Heroku
```bash
heroku logs --tail
```

### AWS EC2
- Check application logs
- Monitor CPU/memory usage

## Security Tips

✅ **Do's**
- Use environment variables for secrets
- Enable HTTPS
- Set API rate limits
- Monitor usage

❌ **Don'ts**
- Don't commit API keys to GitHub
- Don't expose secrets in logs
- Don't use free tier for production

## Cost Estimation

| Component | Free Tier | Paid Tier |
|-----------|-----------|-----------|
| Hosting | ✅ Available | $5-50/month |
| OpenAI API | ❌ No | 0.002-0.004 per 1K tokens |
| Database | ✅ Limited | $15+/month |
| **Monthly Cost** | **$0** | **$20-100+** |

## Troubleshooting

### App won't start
- Check logs: `streamlit logs`
- Verify Python version compatibility
- Ensure all dependencies installed

### API errors
- Verify OPENAI_API_KEY is set
- Check API quota/billing
- Review error messages

### Memory issues
- Reduce model size
- Use smaller batch sizes
- Enable GPU if available

## Next Steps

1. Choose deployment platform
2. Follow platform-specific steps
3. Set environment variables
4. Test the deployed app
5. Share with others!

---

**Need help?** Check platform documentation or raise an issue on GitHub.
