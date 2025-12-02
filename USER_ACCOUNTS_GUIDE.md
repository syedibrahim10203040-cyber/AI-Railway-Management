# 👥 User Accounts Guide - Complete Testing

## 🔑 **All Available User Accounts**

### **👑 ADMIN ACCOUNTS** (Full Access)
| Username | Password | Full Name | Email |
|----------|----------|-----------|-------|
| `admin` | `admin123` | System Administrator | admin@railway.com |
| `superadmin` | `admin123` | Super Administrator | superadmin@railway.com |

**Access:** Dashboard, Trains, Passengers, Bookings, Users

---

### **👨‍💼 STAFF ACCOUNTS** (Operational Access)
| Username | Password | Full Name | Email |
|----------|----------|-----------|-------|
| `staff1` | `staff123` | Ali Hassan | ali.staff@railway.com |
| `staff2` | `staff123` | Sara Khan | sara.staff@railway.com |
| `manager1` | `manager123` | John Manager | manager1@railway.com |
| `supervisor1` | `super123` | Sarah Supervisor | supervisor1@railway.com |

**Access:** Dashboard, Trains, Passengers, Bookings (NO Users tab)

---

### **👤 PASSENGER ACCOUNTS** (Limited Access)
| Username | Password | Full Name | Email |
|----------|----------|-----------|-------|
| `passenger1` | `pass123` | Ahmed Raza | ahmed.passenger@email.com |
| `passenger2` | `pass123` | Fatima Malik | fatima.passenger@email.com |
| `passenger3` | `pass123` | Mike Johnson | mike.j@email.com |
| `passenger4` | `pass123` | Emily Davis | emily.d@email.com |
| `passenger5` | `pass123` | Robert Wilson | robert.w@email.com |

**Access:** Dashboard only (All other tabs hidden)

---

## 🎯 **Role Permissions Overview**

### **👑 Admin Role**
- ✅ **Dashboard** - Complete statistics and charts
- ✅ **Trains** - Full CRUD operations (Create, Read, Update, Delete)
- ✅ **Passengers** - Full CRUD operations
- ✅ **Bookings** - Full CRUD operations
- ✅ **Users** - User management (admin only feature)

### **👨‍💼 Staff Role**
- ✅ **Dashboard** - Complete statistics and charts
- ✅ **Trains** - Full CRUD operations
- ✅ **Passengers** - Full CRUD operations
- ✅ **Bookings** - Full CRUD operations
- ❌ **Users** - Not accessible (admin only)

### **👤 Passenger Role**
- ✅ **Dashboard** - Limited view only
- ❌ **Trains** - Not accessible
- ❌ **Passengers** - Not accessible
- ❌ **Bookings** - Not accessible
- ❌ **Users** - Not accessible

---

## 🧪 **How to Test Different Perspectives**

### **Step 1: Launch Application**
```bash
# Desktop Mode
python railway_management.py --desktop

# Web Mode
python railway_management.py --web

# Interactive Mode Selector
python railway_management.py
```

### **Step 2: Test Admin Perspective**
1. **Login:** `admin` / `admin123`
2. **What you'll see:** 5 tabs (Dashboard, Trains, Passengers, Bookings, Users)
3. **Test actions:**
   - Create new trains, passengers, bookings
   - Edit existing records
   - Delete records
   - Manage users (create/edit/delete user accounts)
   - View complete dashboard statistics

### **Step 3: Test Staff Perspective**
1. **Logout** from admin account
2. **Login:** `staff1` / `staff123`
3. **What you'll see:** 4 tabs (Dashboard, Trains, Passengers, Bookings)
4. **Note:** Users tab is hidden
5. **Test actions:**
   - Same operations as admin except user management
   - Cannot access or modify user accounts

### **Step 4: Test Passenger Perspective**
1. **Logout** from staff account
2. **Login:** `passenger1` / `pass123`
3. **What you'll see:** 1 tab (Dashboard only)
4. **Note:** All other tabs are hidden
5. **Test actions:**
   - View dashboard with limited information
   - Cannot modify any data

---

## 🌐 **Web Mode Testing**

### **Launch Web Mode**
```bash
python railway_management.py --web
```

### **Test Same Accounts in Browser**
- Open http://localhost:8000
- Test the same login credentials
- Experience the same role-based access control
- Compare desktop vs web interface

---

## 📱 **Desktop Mode Testing**

### **Launch Desktop Mode**
```bash
python railway_management.py --desktop
```

### **Test Same Accounts in Desktop App**
- Native desktop application
- Same role-based access control
- Better performance than web mode
- Professional desktop experience

---

## 🎮 **Interactive Testing Workflow**

### **Complete Testing Sequence:**
1. **Start with Admin:** `admin` / `admin123`
   - Explore all features
   - Create some test data
   - Test user management

2. **Switch to Staff:** `staff1` / `staff123`
   - Notice Users tab is missing
   - Test all other features
   - Verify data created by admin is visible

3. **Switch to Passenger:** `passenger1` / `pass123`
   - Notice only Dashboard is available
   - Verify limited access
   - Test view-only experience

4. **Test Other Accounts:**
   - Try `manager1` / `manager123` (staff)
   - Try `superadmin` / `admin123` (admin)
   - Try different passenger accounts

---

## 🔍 **Key Differences to Observe**

### **Navigation Differences:**
- **Admin:** 5 navigation items
- **Staff:** 4 navigation items (Users missing)
- **Passenger:** 1 navigation item (Dashboard only)

### **Feature Differences:**
- **Admin:** Full CRUD + User Management
- **Staff:** Full CRUD (no User Management)
- **Passenger:** View-only Dashboard

### **Dashboard Differences:**
- **Admin/Staff:** Complete statistics and charts
- **Passenger:** Limited view with restricted information

---

## 🚀 **Quick Testing Commands**

### **Test All Modes:**
```bash
# Interactive Mode (shows selector dialog)
python railway_management.py

# Direct Desktop Mode
python railway_management.py --desktop

# Direct Web Mode
python railway_management.py --web

# Show Help
python railway_management.py --help
```

### **User Management:**
```bash
# View all users
python manage_users.py
# Choose option 1

# Add more sample users
python manage_users.py
# Choose option 2

# View permissions guide
python manage_users.py
# Choose option 3
```

---

## 🎉 **Testing Complete Checklist**

### **✅ Admin Testing:**
- [ ] Login with admin/admin123
- [ ] View all 5 tabs
- [ ] Create new train
- [ ] Create new passenger
- [ ] Create new booking
- [ ] Create new user
- [ ] View dashboard statistics

### **✅ Staff Testing:**
- [ ] Login with staff1/staff123
- [ ] View only 4 tabs (Users missing)
- [ ] Create/edit/delete trains
- [ ] Create/edit/delete passengers
- [ ] Create/edit/delete bookings
- [ ] Cannot access user management

### **✅ Passenger Testing:**
- [ ] Login with passenger1/pass123
- [ ] View only Dashboard tab
- [ ] Cannot access other features
- [ ] View limited dashboard information

### **✅ Cross-Platform Testing:**
- [ ] Test in desktop mode
- [ ] Test in web mode
- [ ] Compare experiences
- [ ] Verify consistent role-based access

---

**🎯 Railway Management System - Multi-User Testing Guide 🚀**

**You now have 11 different user accounts to test! Use this guide to experience the application from admin, staff, and passenger perspectives in both desktop and web modes! 🎉**
