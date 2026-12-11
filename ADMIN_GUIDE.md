# ST.THOMAS CATERING - Admin Panel Guide

## 🔐 Admin Access

**URL:** http://127.0.0.1:8000/admin/

**Default Admin Credentials:**
- Username: `admin`
- Password: `admin123`

---

## 📊 Admin Dashboard Features

### 1. **Booking Management**

The admin panel provides comprehensive booking management with the following features:

#### **List View Features:**
- **Booking ID**: Unique identifier for each booking
- **Customer Info**: Full name and email in a clean format
- **Event Details**: Event type, date, and number of guests
- **Status Badge**: Color-coded status indicators
  - 🟠 **Pending**: Orange badge - Awaiting approval
  - 🟢 **Approved**: Green badge - Booking confirmed
  - 🔴 **Rejected**: Red badge - Booking declined
- **Creation Date**: When the booking was made

#### **Filtering Options:**
- Filter by status (Pending/Approved/Rejected)
- Filter by event type
- Filter by event date
- Filter by creation date
- Date hierarchy navigation

#### **Search Functionality:**
Search across:
- Customer username
- Customer email
- Customer first name and last name
- Booking notes

#### **Bulk Actions:**
Select multiple bookings and:
- ✓ **Approve selected bookings** - Approve multiple bookings at once
- ✗ **Reject selected bookings** - Reject multiple bookings at once
- ⏳ **Mark as pending** - Reset bookings to pending status

#### **Detail View:**
When viewing a single booking, you can see:
- Customer information
- Event type and date
- Number of guests
- Selected menu items (with easy selection interface)
- Status management
- Detailed notes (includes contact info and special requests)
- Total cost calculation
- Creation and last updated timestamps

---

### 2. **Menu Item Management**

#### **Features:**
- **Quick Edit**: Edit price and availability directly from the list view
- **Availability Status**: Color-coded badges showing if item is available
  - Green: ✓ Available
  - Red: ✗ Unavailable
- **Search**: Find menu items by name or description
- **Filter**: Filter by availability status

#### **Managing Menu Items:**
- Add new menu items with name, description, price per person
- Edit existing items
- Toggle availability without deleting items
- View which bookings include each menu item

---

### 3. **Event Type Management**

#### **Features:**
- **Booking Count**: See how many bookings each event type has
- **Search**: Find event types quickly
- **Color-coded Statistics**: Highlighted booking counts

#### **Common Event Types:**
- Wedding
- Birthday
- Corporate
- Anniversary
- Conference
- Custom events

---

## 🎯 Common Admin Workflows

### **Workflow 1: Approve a Pending Booking**
1. Go to **Bookings** section
2. Filter by status: **Pending**
3. Click on a booking to view details
4. Review customer info, event details, and notes
5. Change status to **Approved**
6. Click **Save**
7. Customer sees approved status in their profile

### **Workflow 2: Bulk Approve Multiple Bookings**
1. Go to **Bookings** section
2. Filter by status: **Pending**
3. Check the boxes next to bookings you want to approve
4. From the action dropdown, select **"✓ Approve selected bookings"**
5. Click **Go**
6. Confirmation message appears

### **Workflow 3: Reject a Booking**
1. Go to **Bookings** section
2. Find the booking (use search or filters)
3. Click on the booking
4. Change status to **Rejected**
5. Add a note explaining why (optional)
6. Click **Save**

### **Workflow 4: Search for Customer Bookings**
1. Go to **Bookings** section
2. Use the search box at the top
3. Enter customer email, name, or booking notes
4. View all matching bookings

### **Workflow 5: Manage Menu Availability**
1. Go to **Menu Items** section
2. Toggle the **available** checkbox directly in the list
3. Changes save automatically
4. Unavailable items won't be shown to customers

### **Workflow 6: View Booking Statistics**
1. Go to **Event Types** section
2. See booking count for each event type
3. Identify popular event types
4. Plan menu offerings accordingly

---

## 🎨 Visual Features

### **Color Coding:**
- **Orange (#ff9800)**: Pending status
- **Green (#4caf50)**: Approved/Available status
- **Red (#f44336)**: Rejected/Unavailable status
- **Orange-Red Gradient**: Primary brand colors

### **Custom Styling:**
- Clean, modern interface
- Large, readable text
- Color-coded status badges
- Easy-to-scan list views
- Responsive design

---

## 📧 Customer Notifications

### **What Customers See:**

1. **After Booking:**
   - "Booking request #ID submitted successfully!"
   - "Your request is pending admin approval"
   - "We will contact you within 24 hours"

2. **In Profile Page:**
   - Status badges showing:
     - ⏳ Pending (Orange)
     - ✓ Approved (Green)
     - ✗ Rejected (Red)

3. **Booking Details:**
   - All booking information
   - Status updates in real-time
   - Contact information visible

---

## 🔒 Security Features

- **CSRF Protection**: All forms protected
- **Authentication Required**: Only staff users can access admin
- **POST-only Logout**: Secure logout mechanism
- **Permission-based Access**: Staff and superuser permissions

---

## 📱 Mobile Friendly

The admin panel is fully responsive and works on:
- Desktop computers
- Tablets
- Mobile phones

---

## 💡 Pro Tips

1. **Use Filters**: Quickly find pending bookings that need attention
2. **Bulk Actions**: Save time by approving multiple bookings at once
3. **Search Function**: Find specific customer bookings instantly
4. **Date Hierarchy**: Navigate bookings by event date easily
5. **Notes Field**: Always check customer notes for special requests
6. **Menu Availability**: Disable items temporarily without deleting them
7. **Regular Checks**: Check pending bookings daily to keep customers happy

---

## 🆘 Troubleshooting

### **Can't Login to Admin?**
- Verify username: `admin`
- Verify password: `admin123`
- Clear browser cache
- Check if user has staff permissions

### **Bookings Not Showing?**
- Check filter settings (might be filtering out results)
- Clear search box
- Check if bookings exist in database

### **Can't Approve Bookings?**
- Make sure you're logged in as admin
- Check user permissions
- Verify booking exists

---

## 📞 Additional Resources

- **Main Site**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/
- **Customer Profile**: http://127.0.0.1:8000/profile/
- **Menu Page**: http://127.0.0.1:8000/menu/

---

## 🎉 Summary

The enhanced admin panel provides:
- ✅ Complete booking management system
- ✅ Approve/reject workflow
- ✅ Bulk action support
- ✅ Advanced filtering and searching
- ✅ Color-coded status indicators
- ✅ Menu item management
- ✅ Event type tracking
- ✅ Customer communication features
- ✅ Mobile-responsive interface
- ✅ Professional, clean design

**The admin panel is now fully functional and ready to manage your catering business!** 🍽️
