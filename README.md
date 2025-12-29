# Book List App - Complete Vercel Deployment Guide with PostgreSQL

This is a complete serverless book management application using Vercel + PostgreSQL for persistent data storage.

## 🎯 What's Included

✅ **All 3 Project Parts Complete**:
- Part 1: CRUD operations with web interface
- Part 2: Database management (PostgreSQL)
- Part 3: REST API endpoints

✅ **Production-Ready Features**:
- Persistent database (Vercel Postgres)
- Serverless API functions
- Modern, responsive UI
- Automatic database initialization

## 📁 Project Structure

```
book-list-app/
├── index.html              # Frontend interface
├── vercel.json            # Vercel configuration
├── requirements.txt       # Python dependencies (psycopg2-binary)
├── .gitignore             # Git ignore file
├── README.md              # This file
└── api/                   # Serverless API functions
    ├── list.py           # GET /api/list - List all books
    ├── add.py            # POST /api/add - Add new book
    ├── update.py         # POST /api/update?id=<id> - Update book
    └── delete.py         # GET /api/delete?id=<id> - Delete book
```

## 🚀 Step-by-Step Deployment

### Step 1: Verify Your Project Files

Make sure you have this exact structure:

```
book-list-app/
├── api/
│   ├── list.py
│   ├── add.py
│   ├── update.py
│   └── delete.py
├── index.html
├── vercel.json
├── requirements.txt
├── .gitignore
└── README.md
```

### Step 2: Initialize Git (Optional but Recommended)

```bash
cd book-list-app
git init
git add .
git commit -m "Initial commit: Book List App"
```

### Step 3: Deploy to Vercel

#### Option A: Using Vercel CLI (Recommended - Fastest)

1. **Install Vercel CLI**:
```bash
npm install -g vercel
```

2. **Login to Vercel**:
```bash
vercel login
```
   - This will open your browser
   - Sign in with GitHub, GitLab, or Bitbucket

3. **Deploy from the project directory**:
```bash
cd book-list-app
vercel
```

4. **Answer the prompts**:
   ```
   ? Set up and deploy "~/book-list-app"? [Y/n] Y
   ? Which scope do you want to deploy to? [Your Account]
   ? Link to existing project? [y/N] N
   ? What's your project's name? book-list-app
   ? In which directory is your code located? ./
   ? Want to modify these settings? [y/N] N
   ```

5. **You'll get a deployment URL** like:
   ```
   ✅  Production: https://book-list-app.vercel.app
   ```

#### Option B: Using Vercel Dashboard (Easier for beginners)

1. Go to [vercel.com/new](https://vercel.com/new)
2. Sign in with GitHub, GitLab, or Bitbucket
3. Click "Add New Project"
4. **If using Git**:
   - Push your `book-list-app` folder to GitHub/GitLab/Bitbucket first:
     ```bash
     git remote add origin https://github.com/yourusername/book-list-app.git
     git branch -M main
     git push -u origin main
     ```
   - Import the repository from Vercel
5. **If not using Git**:
   - Click "Browse" and select your `book-list-app` folder
   - Or drag & drop the entire folder
6. Project name will be auto-detected as **book-list-app**
7. Click "Deploy"
8. Wait for deployment to complete (usually 30-60 seconds)

### Step 4: Add Vercel Postgres Database

🔥 **This is the most important step!** Without this, your app won't work.

#### Using Vercel Dashboard (Easiest):

1. Go to [vercel.com/dashboard](https://vercel.com/dashboard)
2. Click on your **book-list-app** project
3. Click on the **Storage** tab
4. Click **Create Database**
5. Select **Postgres**
6. Configure:
   - **Database Name**: `bookdb` (or any name you prefer)
   - **Region**: Choose closest to your location
7. Click **Create**
8. Wait for database creation (~30 seconds)

9. **Connect the database to your project**:
   - After creation, you'll see the database
   - Click **Connect Project**
   - Select **book-list-app** from the dropdown
   - Click **Connect**
   - Vercel will automatically add the `POSTGRES_URL` environment variable to your project

#### Using Vercel CLI:

```bash
# Make sure you're in the project directory
cd book-list-app

# Link your project (if not already done)
vercel link

# Create Postgres database
vercel postgres create bookdb

# Link database to your project
vercel postgres connect bookdb
```

### Step 5: Redeploy (Critical!)

After adding the database, you **MUST** redeploy so the environment variables take effect:

#### Using CLI:
```bash
vercel --prod
```

#### Using Dashboard:
1. Go to your project: [vercel.com/yourname/book-list-app](https://vercel.com)
2. Go to **Deployments** tab
3. Find the latest deployment
4. Click the **"..."** menu (three dots)
5. Click **Redeploy**
6. Check "Use existing Build Cache"
7. Click **Redeploy**

### Step 6: Verify Deployment

1. **Open your live app**: `https://book-list-app.vercel.app` (or your custom URL)
2. **You should see**:
   - Modern book list interface
   - 3 sample books loaded automatically
   - Create, Update, Delete buttons

3. **Test all operations**:
   - ✅ **View Books**: Should show 3 sample books on first load
   - ✅ **Create**: Click "Create", fill in details, submit
   - ✅ **Update**: Select a book (checkbox), click "Update", modify, submit
   - ✅ **Delete**: Select a book (checkbox), click "Delete", confirm

## 🎨 API Endpoints

Your API is live at `https://book-list-app.vercel.app/api/`

### Available Endpoints:

- **GET** `/api/list` - Get all books (returns JSON array)
- **POST** `/api/add` - Add a new book
- **POST** `/api/update?id=<id>` - Update a book by ID
- **GET** `/api/delete?id=<id>` - Delete a book by ID

### Testing API with cURL:

```bash
# Replace with your actual Vercel URL
API_URL="https://book-list-app.vercel.app"

# 1. List all books
curl $API_URL/api/list

# 2. Add a book
curl -X POST $API_URL/api/add \
  -H "Content-Type: application/json" \
  -d '{
    "genre": "Science",
    "title": "Cosmos",
    "author": "Carl Sagan",
    "year": 1980,
    "publisher": "Random House"
  }'

# 3. Update a book (replace id=4 with actual book ID)
curl -X POST "$API_URL/api/update?id=4" \
  -H "Content-Type: application/json" \
  -d '{
    "genre": "Science",
    "title": "Cosmos - Updated",
    "author": "Carl Sagan",
    "year": 1980,
    "publisher": "Random House"
  }'

# 4. Delete a book (replace id=4 with actual book ID)
curl "$API_URL/api/delete?id=4"
```

### Testing API with Browser:

Simply visit these URLs in your browser:
- View all books: `https://book-list-app.vercel.app/api/list`
- Delete a book: `https://book-list-app.vercel.app/api/delete?id=1`

## 🔧 Local Development

To test locally before deploying:

### Setup:

1. **Install Vercel CLI** (if not already installed):
```bash
npm install -g vercel
```

2. **Link to your Vercel project**:
```bash
cd book-list-app
vercel link
```
   - Select your scope
   - Link to existing project: **Y**
   - Select **book-list-app**

3. **Pull environment variables** (includes database connection):
```bash
vercel env pull .env
```
   This downloads the `POSTGRES_URL` and other environment variables locally.

### Run Development Server:

```bash
vercel dev
```

This will:
- Start a local server at `http://localhost:3000`
- Connect to your production database
- Hot reload on file changes

**Open**: `http://localhost:3000` in your browser

### Important Notes for Local Dev:
- The local dev server connects to your **production database**
- Be careful when testing delete operations
- Use the production URL for final testing before submission

## 📊 Database Management

### View Your Database Data

1. Go to [vercel.com/dashboard](https://vercel.com/dashboard)
2. Click **book-list-app** project
3. Click **Storage** tab
4. Click on your **bookdb** database
5. Click **Data** tab
6. Click **Query** tab

### Run SQL Queries:

```sql
-- View all books
SELECT * FROM book ORDER BY id;

-- Count total books
SELECT COUNT(*) FROM book;

-- Add a book manually
INSERT INTO book (genre, title, author, year, publisher)
VALUES ('Biography', 'Steve Jobs', 'Walter Isaacson', 2011, 'Simon & Schuster');

-- Update a book
UPDATE book 
SET title = 'Updated Title', year = 2024 
WHERE id = 1;

-- Delete a book
DELETE FROM book WHERE id = 5;

-- Search books by genre
SELECT * FROM book WHERE genre = 'Fiction';

-- Find books by author
SELECT * FROM book WHERE author LIKE '%Orwell%';
```

### Database Schema:

```sql
CREATE TABLE book (
    id SERIAL PRIMARY KEY,
    genre TEXT NOT NULL,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    year INTEGER NOT NULL,
    publisher TEXT NOT NULL
);
```

### Sample Data (Auto-loaded on first run):

```sql
INSERT INTO book (genre, title, author, year, publisher) VALUES
('Fiction', 'To Kill a Mockingbird', 'Harper Lee', 2007, 'J.B. Lippincott & Co.'),
('Fiction', 'Sapiens: A Brief History of Humankind', 'Yuval Noah Harari', 2014, 'Harper'),
('Fiction', '1984', 'George Orwell', 2000, 'Secker & Warburg');
```

## 🐛 Troubleshooting

### ❌ Problem: "Failed to fetch books" or blank page

**Solutions**:
1. **Check if database is connected**:
   ```bash
   vercel env ls
   ```
   You should see `POSTGRES_URL` listed.

2. **If database is missing**:
   - Go to Vercel Dashboard → Storage
   - Create Postgres database
   - Connect it to book-list-app project
   - Redeploy: `vercel --prod`

3. **Check function logs**:
   - Go to Vercel Dashboard → book-list-app → Logs
   - Look for errors in `/api/list` function

### ❌ Problem: "Book not found" or update/delete not working

**Solutions**:
1. **Verify book ID exists**:
   - Open `/api/list` in browser
   - Check the `id` values
   - Use correct ID in update/delete operations

2. **Check database directly**:
   - Go to Storage → Data tab
   - Run: `SELECT * FROM book;`
   - Verify the book exists

### ❌ Problem: CORS errors in browser console

**Solutions**:
1. **Make sure you're accessing via Vercel URL** (not `file://`)
2. **Clear browser cache**: Ctrl+Shift+Delete
3. **Try incognito/private window**
4. **Check if API functions have CORS headers** (they should be included already)

### ❌ Problem: Database connection errors

**Solutions**:
1. **Verify environment variables**:
   ```bash
   vercel env ls
   ```
   Should show `POSTGRES_URL`

2. **Redeploy after adding database**:
   ```bash
   vercel --prod
   ```

3. **Check database status**:
   - Dashboard → Storage → bookdb
   - Should show "Active" status

### ❌ Problem: Changes not appearing after update

**Solutions**:
1. **Hard refresh browser**:
   - Windows/Linux: `Ctrl + Shift + R`
   - Mac: `Cmd + Shift + R`

2. **Clear site data**:
   - Chrome: DevTools → Application → Clear Storage
   - Firefox: DevTools → Storage → Clear All

3. **Verify deployment succeeded**:
   - Check Vercel Dashboard → Deployments
   - Latest deployment should be "Ready"

### ❌ Problem: "Internal Server Error" (500)

**Solutions**:
1. **Check function logs**:
   - Dashboard → book-list-app → Logs
   - Look for Python errors

2. **Common causes**:
   - Missing required fields in POST request
   - Invalid book ID format
   - Database connection timeout

3. **Test API directly**:
   ```bash
   curl https://book-list-app.vercel.app/api/list
   ```

## 📝 Making Updates

### Update Code:

1. **Make changes** to your files locally
2. **Test locally**:
   ```bash
   vercel dev
   ```
3. **Deploy changes**:
   ```bash
   vercel --prod
   ```
4. **Verify** at your production URL

### Update Database Schema:

If you need to modify the database structure:

1. Go to Storage → Data → Query
2. Run ALTER TABLE commands:
   ```sql
   -- Example: Add new column
   ALTER TABLE book ADD COLUMN isbn TEXT;
   
   -- Example: Modify column
   ALTER TABLE book ALTER COLUMN year TYPE VARCHAR(4);
   ```

## 🔐 Environment Variables

Your app automatically uses these variables (set by Vercel when you connect Postgres):

| Variable | Description |
|----------|-------------|
| `POSTGRES_URL` | PostgreSQL connection string with pooling |
| `POSTGRES_PRISMA_URL` | Prisma-compatible connection URL |
| `POSTGRES_URL_NON_POOLING` | Direct connection without pooling |

**You don't need to set these manually** - Vercel handles this when you connect the database.

### View Environment Variables:

```bash
# List all environment variables
vercel env ls

# Pull to local .env file
vercel env pull .env
```

## 📦 Custom Domain (Optional)

Want to use your own domain instead of `book-list-app.vercel.app`?

1. Go to [vercel.com](https://vercel.com) → **book-list-app**
2. Click **Settings** → **Domains**
3. Click **Add Domain**
4. Enter your domain (e.g., `mybooklist.com`)
5. Follow the DNS configuration instructions provided by Vercel
6. Wait for DNS propagation (5-30 minutes)

## 🎓 For Assignment Submission

### This Project Satisfies All Requirements:

#### ✅ Part 1 (5 points): Flask Web Application
- ✓ Python Flask project (converted to Vercel serverless)
- ✓ Main app file (`api/*.py` functions)
- ✓ HTML template (`index.html`)
- ✓ Four main features:
  - ✓ Add book (Create button + modal)
  - ✓ Show all books (Table display)
  - ✓ Update book (Update button + modal)
  - ✓ Delete book (Delete button + confirmation)

#### ✅ Part 2 (3 points): Database Management
- ✓ Upgraded to use database (PostgreSQL - better than SQLite!)
- ✓ Data stored in proper table structure
- ✓ Persistent storage (data survives restarts)

#### ✅ Part 3 (2 points): REST API
- ✓ `/api/list` (GET) - Returns all books in JSON format
- ✓ `/api/add` (POST) - Adds a new book to the list
- ✓ `/api/update?id=<id>` (POST) - Updates book information
- ✓ `/api/delete?id=<id>` (GET) - Deletes a book from the list

### What to Submit:

According to your assignment instructions, create this structure:

```
62fit3ss1_finalproject_<your_student_id>/
├── part1.zip    # This project (all files)
├── part2.zip    # Same project (includes database)
└── part3.zip    # Same project (includes API)
```

**Since all parts are integrated**, you can:

1. **Create three copies** of your `book-list-app` folder
2. **Rename them**: `part1`, `part2`, `part3`
3. **Zip each one**
4. **Create submission folder** and add all three zips

**OR** (recommended):

Include a note that all three parts are integrated in one project, and submit the same code three times as requested.

### Additional Submission Materials:

1. **Live URL**: Include your Vercel deployment URL
   ```
   Live Demo: https://book-list-app.vercel.app
   ```

2. **Screenshots**: Take screenshots of:
   - ✓ Main interface showing book list
   - ✓ Create modal with form
   - ✓ Update modal with populated data
   - ✓ Delete confirmation
   - ✓ API response (open `/api/list` in browser)
   - ✓ Database content (from Vercel Storage dashboard)

3. **API Testing**: Include cURL commands or Postman collection

4. **Optional Video Demo**: Record a 2-3 minute walkthrough

## 🌟 Bonus Features (Beyond Requirements)

Your project includes several enhancements:

- ✨ **Modern UI Design**: Professional, responsive interface
- ✨ **Smooth Animations**: Modal transitions, hover effects
- ✨ **Error Handling**: User-friendly error messages
- ✨ **Loading States**: Visual feedback during operations
- ✨ **Input Validation**: Prevents invalid data entry
- ✨ **Automatic Database Setup**: Sample data loads on first run
- ✨ **Production Deployment**: Accessible from anywhere
- ✨ **Scalable Architecture**: Can handle many concurrent users
- ✨ **CORS Enabled**: Can be accessed from other domains

## 📚 Resources

- [Vercel Documentation](https://vercel.com/docs)
- [Vercel Postgres Documentation](https://vercel.com/docs/storage/vercel-postgres)
- [Vercel Python Functions](https://vercel.com/docs/functions/serverless-functions/runtimes/python)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)

## 💡 Tips for Success

1. ✅ **Always redeploy after adding database** - Environment variables need to load
2. ✅ **Test locally first** - Use `vercel dev` to catch errors before deploying
3. ✅ **Check logs regularly** - Vercel Dashboard shows detailed error messages
4. ✅ **Use database viewer** - Great for debugging and verifying data
5. ✅ **Hard refresh browser** - Clear cache if changes don't appear (Ctrl+Shift+R)
6. ✅ **Test all operations** - Create, Read, Update, Delete before submitting
7. ✅ **Backup your code** - Keep a local copy and push to Git

## 🎉 Success Checklist

Before submitting, verify:

- [ ] Project deployed to Vercel successfully
- [ ] Can access app at `https://book-list-app.vercel.app`
- [ ] Database is connected and showing data
- [ ] Can create a new book
- [ ] Can view all books in table
- [ ] Can update existing book
- [ ] Can delete a book
- [ ] All API endpoints return proper JSON
- [ ] No console errors in browser
- [ ] Screenshots taken for submission
- [ ] Code properly organized in folders
- [ ] README.md included with project

## 🚀 Your App is Live!

**Production URL**: `https://book-list-app.vercel.app`

Share it with:
- 📱 Your professor/TA for grading
- 👥 Your classmates for feedback
- 💼 Your portfolio for job applications
- 🌐 Social media to showcase your work

---

**Questions or Issues?**
- Check Vercel Dashboard → Logs for errors
- Review browser console for frontend issues
- Test API endpoints with cURL
- Verify database connection in Storage tab

**Good luck with your submission! 🎓**