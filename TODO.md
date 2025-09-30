# Book Swapping App Redesign TODO

## Backend Updates for Profile
- [x] Add profile fields to User model: location, favorite_novel, favorite_writer, books_read (TextField), currently_reading (TextField), profile_picture (ImageField)
- [x] Update UserSerializer to include these fields
- [x] Update ProfileView to handle PUT for updating profile including image upload
- [x] Run migrations for new fields
- [x] Configure media settings for image uploads

## Frontend Redesign
- [x] Update index.css for pastel colors, fonts (Poppins/Inter)
- [x] Create BottomTabBar component
- [x] Redesign Login/Register: split screen, illustration, social buttons
- [x] Redesign Profile: display/edit all fields, image upload, wizard if needed
- [x] Redesign Discover: swipe cards with animations, big action buttons
- [x] Redesign BookCollection: grid with FAB for add
- [x] Redesign Requests: tabbed layout, accept/reject
- [x] Redesign DMChat: chat bubbles, input bar
- [ ] Add Notifications page
- [x] Update App.js for bottom nav routing
- [ ] Add animations (swipe, transitions)
- [x] Add book illustrations/icons

## Testing
- [ ] Test profile updates and image upload
- [ ] Test swipe functionality
- [ ] Test all redesigned pages
- [ ] Ensure responsive on mobile
