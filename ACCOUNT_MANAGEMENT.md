# Account Management Guide

## Password Reset

### Forgot Password
1. Click "Forgot Password?" on login page
2. Enter your username
3. You'll receive a confirmation message

### Direct Password Reset
1. Go to `/reset-password`
2. Enter username
3. Enter new password
4. Confirm new password
5. Click "Reset Password"

**Note:** Current implementation is simplified. In production, implement email tokens.

## Delete Your Account

### From Game UI
1. Click "Account" button in header
2. Select "Delete My Account"
3. Confirm twice (this cannot be undone!)
4. Account and all progress will be permanently deleted

### What Gets Deleted
- Your user account
- All story progress
- All statistics (wisdom, faith, points)
- All choices made
- All achievements

**Warning:** This action is irreversible!

## Admin: Delete All Users

### Enable Feature
```bash
# Add to .env
ALLOW_DELETE_ALL_USERS=true
```

### Usage
```javascript
// In browser console (F12):
deleteAllUsers()
```

**SECURITY:** This is disabled by default for obvious reasons!

### What Gets Deleted
- All user accounts
- All progress from all players
- All statistics
- Active player sessions

## Account Settings

### Change Password
1. Click "Account" button
2. Select "Change Password"
3. Enter new password
4. Confirm password
5. Log in with new password

## Security Features

### Password Protection
- Passwords are hashed with bcrypt
- Never stored in plain text
- Session-based authentication
- Auto-logout on sensitive actions

### Data Privacy
- Deleted accounts are permanently removed
- No recovery possible
- No backups of deleted data
- GDPR compliant deletion

## Technical Details

### Password Reset Flow
```
User Request → Verification → Password Update → Login
```

### Account Deletion Flow
```
User Request → Confirmation → Data Deletion → Session Cleanup → Redirect
```

## Best Practices

1. **Keep your password secure**
2. **Don't share accounts**
3. **Log out on shared devices**
4. **Regular password updates**
5. **Use strong passwords**

## Support

For account issues:
1. Try password reset
2. Check browser console for errors
3. Verify server is running
4. Check Docker logs

---

**Remember: Always backup important data before deletion!**

