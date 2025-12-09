# 🚀 SETUP GUIDE - Adya AI Agent Evaluation Workbench

## Complete Step-by-Step Setup Instructions

---

## Step 1: Prerequisites Check

Ensure you have:
- ✅ Python 3.9 or higher
- ✅ pip (Python package manager)
- ✅ ~200MB free disk space
- ✅ Internet connection

Check Python version:
```bash
python --version
# or
python3 --version
```

---

## Step 2: Get Gemini API Key (FREE)

1. Open https://ai.google.dev
2. Click **"Get API Key"** button
3. Create a new API key in Google Cloud Console
4. Copy your API key (looks like: `AIzaSy...`)
5. **Keep it safe!** Don't share it publicly

**Free Tier Limits:**
- 60 requests per minute
- Plenty for demos and testing
- No credit card required

---

## Step 3: Create Project Directory

```bash
# Create a new directory
mkdir adya-agent-demo
cd adya-agent-demo
```

---

## Step 4: Create Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

---

## Step 5: Install Dependencies

Create `requirements.txt` file (already provided) and install:

```bash
pip install -r requirements.txt
```

This installs:
- `streamlit` - UI framework
- `google-generativeai` - Gemini API client
- `pandas` - Data manipulation
- `numpy` - Numerical computing
- `python-dotenv` - Environment variable management

---

## Step 6: Download Project Files

Copy these files into your `adya-agent-demo` directory:
- `requirements.txt`
- `agent.py`
- `data_generator.py`
- `eval_framework.py`
- `app.py`
- `config.py`
- `README.md`

Directory structure should look like:
```
adya-agent-demo/
├── venv/
├── requirements.txt
├── agent.py
├── data_generator.py
├── eval_framework.py
├── app.py
├── config.py
└── README.md
```

---

## Step 7: Run the Application

```bash
streamlit run app.py
```

The app will:
1. Start a local server
2. Open in your browser automatically (http://localhost:8501)
3. Show the Adya AI workbench

**First Load:** Takes 10-20 seconds to download Gemini models

---

## Step 8: Configure in App

1. **Paste your Gemini API key** in the sidebar
2. **Click "Generate Sample Data"** to create 500 test customers
3. **Review dataset** in the preview
4. **Ready to test!**

---

## 🎯 First Test Run (5 minutes)

### Step 1: Generate Data (30 seconds)
- Sidebar → Adjust slider to 500
- Click "Generate Sample Data"
- See: "✅ Generated 500 customer records"

### Step 2: Ask a Question (60 seconds)
- Column 1 → Click a sample question
- Or type your own: "What is average ARR?"
- Click "▶️ Run Agent"
- Wait for agent to think and execute tools

### Step 3: View Evaluation (60 seconds)
- Column 2 → See overall score (0-100)
- Check risk flags
- Review layer scores

### Step 4: Generate Report (60 seconds)
- Column 3 → Click "📥 Download HTML Report"
- Open the HTML file in your browser
- See professional audit report

---

## ✅ Verification Checklist

After setup, verify everything works:

- [ ] `streamlit run app.py` starts without errors
- [ ] App opens in browser at localhost:8501
- [ ] Can enter Gemini API key without error
- [ ] "Generate Sample Data" button creates 500 rows
- [ ] Can see dataset preview
- [ ] Can run a sample question (takes 30-60 seconds)
- [ ] Evaluation results appear in Column 2
- [ ] Can download HTML report
- [ ] Report opens in browser correctly

---

## 🔧 Troubleshooting

### Problem: "ModuleNotFoundError: No module named 'streamlit'"

**Solution:**
```bash
pip install -r requirements.txt
```

---

### Problem: "API key not valid"

**Solution:**
1. Verify your API key is correct (copy again from ai.google.dev)
2. Check you're using Gemini 1.5 Pro (not text-bison or other models)
3. Ensure API key has proper permissions

---

### Problem: "Connection timeout"

**Solution:**
1. Check internet connection
2. Verify Gemini API is accessible (try ai.google.dev)
3. Reduce batch size (don't run all 5 tests at once)

---

### Problem: "Agent keeps repeating same action"

**Solution:**
1. Reduce `MAX_AGENT_STEPS` in `config.py` (from 10 to 5)
2. Improve system prompt to guide agent better
3. Ask simpler questions first

---

### Problem: "Slow responses"

**Solutions:**
- Free tier has 60 req/min limit - batch requests are slower
- Upgrade to Gemini paid tier for faster responses
- Run single questions instead of batch evaluation

---

## 📊 Performance Tips

**For Faster Demo:**
1. Use 100-200 customers instead of 500
2. Ask simple questions first (filter, single aggregate)
3. Don't run batch evaluation on free tier (rate limit hits)

**For Better Results:**
1. Use longer max_steps (5-10)
2. Write detailed system prompts
3. Ask complex multi-step questions

---

## 🚀 Next Steps After Setup

### Option 1: Explore the UI
- Try all 3 difficulty levels of questions
- Edit system prompt and see difference in responses
- Generate multiple reports

### Option 2: Customize the Agent
- Edit `agent.py` to add more tools
- Add new calculation functions
- Implement caching for faster responses

### Option 3: Extend the Dataset
- Replace with your own CSV data
- Modify `data_generator.py` for different schema
- Add domain-specific fields

### Option 4: Customize Evaluation
- Edit `eval_framework.py` to add metrics
- Change weights between layers
- Add custom risk flags

---

## 📞 Support

If you encounter issues:

1. **Check the README.md** for detailed documentation
2. **Review agent.py comments** for implementation details
3. **Check Streamlit logs** in terminal for error messages
4. **Test API key** at https://ai.google.dev (try their sandbox first)

---

## 🎓 Learning Resources

- [Streamlit Docs](https://docs.streamlit.io)
- [Google Gemini API](https://ai.google.dev/docs)
- [ReAct Pattern Paper](https://arxiv.org/abs/2210.03629)
- [LLM Evaluation Guide](https://huggingface.co/blog/evaluation)

---

## ✨ You're Ready!

```bash
streamlit run app.py
```

Then:
1. Enter API key
2. Generate data
3. Ask a question
4. View evaluation
5. Download report

**Estimated total time: 10-15 minutes from start to HTML report**

Good luck with your interview demo! 🚀
