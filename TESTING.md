# Testing

> [!NOTE]
> Return back to the [README.md](README.md) file.

Testing was used for the functionality, usability, responsiveness, accessibility, authentication, authorisation, payment and deployment of Sia Shop during the development.
Types of testing used included manual testing, Django testing, acceptance testing using user stories, responsiveness testing, payment testing and code testing.
Testing was carried out on both the local programme and on the deployed programme on Heroku.
For payment testing, the Stripe test account was used. Actual payments were not made.

## Manual Testing
Manual testing was performed to evaluate the main functionality available to guest customers, registered customers and authorised administrators.

### Homepage and Navigation

| Feature | Test | Expected Result | Result | Screenshot |
|---|---|---|---|---|
| Homepage | Open homepage | Homepage loads and displays the main website content | Pass | ![screenshot](documentation/images/testing-screenshots/chrome-desktop-home.png) |
| Hero Banner | View homepage hero banner | Hero image, heading, description and Shop Now button are displayed correctly | Pass | ![screenshot](documentation/images/testing-screenshots/hero-banner.png) |
| Shop Now | Click Shop Now button | Product catalogue opens | Pass | ![screenshot](documentation/images/testing-screenshots/hero-banner.png) |
| Navigation | Click each navigation link | Correct page or product category opens | Pass | ![screenshot](documentation/images/testing-screenshots/navigation.png) |
| Mobile Navigation | Open collapsed mobile navigation | Navigation menu opens correctly | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-navigation.png) |
| Mobile Navigation | Close collapsed mobile navigation | Navigation menu closes correctly | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-navigation-closed.png) |
| Accessories Dropdown | Open Accessories navigation dropdown | Available accessory categories are displayed | Pass | ![screenshot](documentation/images/testing-screenshots/accessories-dropdown.png) |
| New Arrivals | View homepage New Arrivals section | Products marked as new arrivals are displayed | Pass | ![screenshot](documentation/images/testing-screenshots/new-arrivals.png) |
| Latest Offers | View homepage Latest Offers section | Discounted products and promotional prices are displayed | Pass | ![screenshot](documentation/images/testing-screenshots/latest-offers.png) |
| Collections | View homepage collection cards | Four product collections are displayed | Pass | ![screenshot](documentation/images/testing-screenshots/collections.png) |
| Collections | Select a collection | Products belonging to the selected collection are displayed | Pass | ![screenshot](documentation/images/testing-screenshots/collections.png) |
| Why Shop With Us | View homepage benefits section | Four customer benefits and associated icons are displayed | Pass | ![screenshot](documentation/images/testing-screenshots/why-shop-with-us.png) |
| About Section | View homepage About section | Sia Shop information is displayed correctly | Pass | ![screenshot](documentation/images/testing-screenshots/about-section.png) |
| Footer | View website footer | Footer content and navigation links are displayed correctly | Pass | ![screenshot](documentation/images/testing-screenshots/footer.png) |

### Product Catalogue and Product Details

| Feature | Test | Expected Result | Result | Screenshot |
|---|---|---|---|---|
| Product Catalogue | Open Shop All page | All 30 products are displayed | Pass | ![screenshot](documentation/images/testing-screenshots/product-catalogue.png) |
| Men's Clothing | Select Men's Clothing | 10 matching products are displayed | Pass | ![screenshot](documentation/images/testing-screenshots/mens-clothing.png) |
| Women's Clothing | Select Women's Clothing | 10 matching products are displayed | Pass | ![screenshot](documentation/images/testing-screenshots/womens-clothing.png) |
| Men's Accessories | Select Men's Accessories | 5 matching products are displayed | Pass | ![screenshot](documentation/images/testing-screenshots/mens-accessories.png) |
| Women's Accessories | Select Women's Accessories | 5 matching products are displayed | Pass | ![screenshot](documentation/images/testing-screenshots/womens-accessories.png) |
| Product Images | Browse product catalogue | Product images load correctly from Cloudinary | Pass | ![screenshot](documentation/images/testing-screenshots/product-catalogue.png) |
| Product Details | Select a product | Product image, name, description, price and purchase options are displayed | Pass | ![screenshot](documentation/images/testing-screenshots/product-details.png) |
| Product Sizes | Open a product requiring a size | Available product sizes are displayed | Pass | ![screenshot](documentation/images/testing-screenshots/product-details.png) |
| Product Without Sizes | Open a product without size options | Product can be purchased without selecting a size | Pass | ![screenshot](documentation/images/testing-screenshots/product-without-sizes.png) |
| Product Quantity | Select a valid quantity | Selected quantity is accepted | Pass | ![screenshot](documentation/images/testing-screenshots/product-details.png) |
| Sale Products | Open Sale page | 10 discounted products are displayed | Pass | ![screenshot](documentation/images/testing-screenshots/sale-products.png) |
| Sale Price | Open a discounted product | Original price and discounted price are displayed | Pass | ![screenshot](documentation/images/testing-screenshots/sale-price.png) |
| Product Search | Search for a valid product name | Matching products are displayed | Pass | ![screenshot](documentation/images/testing-screenshots/search-valid-product.png) |
| Product Search | Search for an unknown term | No-results feedback is displayed | Pass | ![screenshot](documentation/images/testing-screenshots/search-unknown.png) |
| Category Filter | Select a product category | Only products belonging to the selected category are displayed | Pass | ![screenshot](documentation/images/testing-screenshots/category-filter.png) |
| Product Sorting | Sort products by price | Products are displayed in the selected price order | Pass | ![screenshot](documentation/images/testing-screenshots/sort-price.png) |
| Product Sorting | Sort products by name | Products are displayed in the selected alphabetical order | Pass | ![screenshot](documentation/images/testing-screenshots/sort-name.png) |
| Product Sorting | Sort products within a category | Selected category is retained and products are sorted correctly | Pass | ![screenshot](documentation/images/testing-screenshots/sort-category.png) |
| Clear Filters | Clear active search and filtering options | Product catalogue returns to its default state | Pass | ![screenshot](documentation/images/testing-screenshots/product-catalogue.png) |

### Customer Registration and Authentication

| Feature | Test | Expected Result | Result |
|---|---|---|---|
| Register | Open registration page | Registration form is displayed | Pass |
| Register | Submit valid registration information | Customer account is created | Pass |
| Register | Submit empty required fields | Validation feedback is displayed | Pass |
| Register | Enter mismatched passwords | Registration is prevented and validation feedback is displayed | Pass |
| Register | Enter mismatched email addresses | Registration is prevented and validation feedback is displayed | Pass |
| Register | Enter an existing username | Duplicate username registration is prevented | Pass |
| Register | Enter an existing email address | A duplicate customer account is not created | Pass |
| Email Verification | Complete valid registration | Verification email is generated | Pass |
| Email Verification | Follow valid verification link | Customer email address is verified | Pass |
| Login | Enter valid username and password | Customer is authenticated successfully | Pass |
| Login | Enter valid email address and password | Customer is authenticated successfully | Pass |
| Login | Enter an incorrect password | Authentication is prevented and feedback is displayed | Pass |
| Login | Enter an unknown username | Authentication is prevented | Pass |
| Logout | Confirm logout | Customer session is logged out | Pass |
| Protected Profile | Open profile page while logged out | Visitor is redirected to the login page | Pass |

### Password Management

| Feature | Test | Expected Result | Result |
|---|---|---|---|
| Password Reset | Open password reset page | Password reset request form is displayed | Pass |
| Password Reset | Submit registered email address | Password reset request is processed | Pass |
| Password Reset | Check registered email inbox | Password reset email is received | Pass |
| Password Reset | Follow valid reset link | New password form is displayed | Pass |
| Password Reset | Enter mismatched new passwords | Password reset is prevented | Pass |
| Password Reset | Submit matching valid passwords | Password is successfully updated | Pass |
| Password Reset | Attempt login using old password | Authentication is prevented | Pass |
| Password Reset | Attempt login using new password | Customer is authenticated successfully | Pass |
| Password Reset | Reuse a completed reset link | Previously used reset link is rejected | Pass |
| Password Change | Open password change page | Password change form is displayed | Pass |
| Password Change | Enter incorrect current password | Password change is prevented | Pass |
| Password Change | Submit correct current password and valid new password | Password is successfully changed | Pass |
| Password Change | Log in using updated password | Customer is authenticated successfully | Pass |

### Email Address Management

| Feature | Test | Expected Result | Result |
|---|---|---|---|
| Email Management | Open email management page | Existing account email addresses are displayed | Pass |
| Primary Email | View existing primary email | Primary and verification statuses are displayed | Pass |
| Add Email | Add an additional valid email address | Additional email address is associated with the account | Pass |
| Email Verification | Request another verification email | Verification email is generated again | Pass |
| Email Verification | Verify additional email address | Additional email is marked as verified | Pass |
| Primary Email | Select verified secondary email as primary | Primary email address is updated | Pass |
| Remove Email | Remove an additional email address | Selected email address is removed | Pass |
| Remove Email | Attempt to remove the only remaining email address | Removal is prevented | Pass |

### Shopping Bag

| Feature | Test | Expected Result | Result |
|---|---|---|---|
| Add Product | Add a product with a selected size | Product and selected size are added to the shopping bag | Pass |
| Size Validation | Attempt to add a sized product without selecting a size | Product is not added and validation feedback is displayed | Pass |
| Add Product | Add a product without size options | Product is added successfully | Pass |
| Product Quantity | Add the same product with the same size again | Existing shopping bag quantity increases | Pass |
| Product Sizes | Add the same product with a different size | Separate size entries are maintained | Pass |
| Update Quantity | Change an existing product quantity | Shopping bag quantity and total are updated | Pass |
| Quantity Validation | Submit a quantity of zero | Invalid quantity is rejected | Pass |
| Quantity Validation | Submit a negative quantity | Invalid quantity is rejected | Pass |
| Sale Price | Add a discounted product | Discounted price is used in the shopping bag total | Pass |
| Remove Product | Remove a product from the shopping bag | Product is removed and total is recalculated | Pass |
| Session Persistence | Refresh the shopping bag page | Existing shopping bag contents are retained | Pass |
| Empty Shopping Bag | Remove all products | Empty shopping bag message is displayed | Pass |
| Empty Checkout | Attempt to access checkout with an empty shopping bag | Customer is redirected to the shopping bag page | Pass |
| Continue Shopping | Click Continue Shopping | Customer returns to the product catalogue | Pass |

### Checkout and Payment Processing

| Feature | Test | Expected Result | Result |
|---|---|---|---|
| Checkout | Proceed to checkout with products in the shopping bag | Checkout form and order summary are displayed | Pass |
| Checkout Validation | Submit checkout with missing required fields | Checkout submission is prevented | Pass |
| Order Summary | Review checkout order summary | Products, quantities, sizes and totals match the shopping bag | Pass |
| Stripe Payment Element | Open checkout page | Stripe payment interface loads correctly | Pass |
| Successful Payment | Submit a successful Stripe test payment | Payment is processed successfully | Pass |
| Payment Intent | Review successful payment in Stripe Dashboard | Payment Intent displays the correct amount, currency and successful status | Pass |
| Successful Webhook | Process successful payment event | Webhook returns a successful HTTP response | Pass |
| Paid Order | Review order in Django administration | Order payment status is marked as paid | Pass |
| Order Confirmation | Complete a successful payment | Order confirmation page displays order information | Pass |
| Shopping Bag | Complete a confirmed paid order | Shopping bag is cleared when the paid confirmation page is processed | Pass |
| Confirmation Email | Complete a successful payment | Customer receives an order confirmation email | Pass |
| Order History | Complete a payment while authenticated | Paid order appears within the customer order history | Pass |

### Failed Payments and Payment Retries

| Feature | Test | Expected Result | Result |
|---|---|---|---|
| Declined Payment | Submit a declined Stripe test card | Payment is unsuccessful | Pass |
| Payment Error | Submit unsuccessful payment | Appropriate payment error feedback is displayed | Pass |
| Failed Payment | Attempt an unsuccessful payment | Customer remains within the checkout process | Pass |
| Failed Payment | Review shopping bag following declined payment | Shopping bag contents are retained | Pass |
| Failed Payment Email | Complete an unsuccessful payment attempt | Successful order confirmation email is not sent | Pass |
| Failed Order History | Review registered customer order history | Failed orders are excluded from paid order history | Pass |
| Payment Button | Complete an unsuccessful payment attempt | Payment submission becomes available again | Pass |
| Failed Payment Webhook | Process failed payment event | Webhook returns a successful HTTP response | Pass |
| Payment Retry | Retry an eligible failed payment using a successful test card | Existing eligible order is reused | Pass |
| Pending Payment | Reach confirmation page before webhook completion | Pending payment information is displayed | Pass |
| Payment Status | Refresh confirmation page after successful webhook processing | Order confirmation displays successful payment | Pass |
| Duplicate Orders | Review database after successful payment retry | Additional duplicate order is not created | Pass |
| Retry Confirmation Email | Complete a successful payment retry | Order confirmation email is received | Pass |

### Guest Checkout

| Feature | Test | Expected Result | Result |
|---|---|---|---|
| Guest Shopping | Add products while logged out | Products are added to the shopping bag | Pass |
| Guest Checkout | Proceed to checkout while logged out | Checkout is available without registration | Pass |
| Guest Payment | Submit valid checkout information and successful test payment | Payment is processed successfully | Pass |
| Guest Webhook | Process successful guest payment event | Webhook returns a successful HTTP response | Pass |
| Guest Confirmation | Complete guest payment | Guest order confirmation page is displayed | Pass |
| Guest Confirmation Email | Complete successful guest payment | Guest customer receives confirmation email | Pass |
| Guest Shopping Bag | Complete confirmed paid guest order | Shopping bag is cleared | Pass |
| Guest Order | Review guest order in administration | Order is paid and is not associated with a registered user | Pass |

### Order Confirmation Emails

| Feature | Test | Expected Result | Result |
|---|---|---|---|
| Email Sender | Review received confirmation email | Correct sender information is displayed | Pass |
| Email Subject | Review confirmation email subject | Appropriate order confirmation subject is displayed | Pass |
| Email Branding | Review email content | Sia Shop branding is displayed | Pass |
| Customer Information | Review customer name | Correct customer name is displayed | Pass |
| Order Number | Compare email order number with database record | Order numbers match | Pass |
| Purchased Products | Compare email products with completed order | Purchased products match | Pass |
| Product Quantities and Sizes | Review purchased quantities and sizes | Quantities and selected sizes match completed order | Pass |
| Order Total | Compare email total with paid order | Order totals match | Pass |
| Delivery Information | Review delivery information | Correct customer delivery information is displayed | Pass |
| Website Links | Review links within email | Links reference the correct Sia Shop website | Pass |
| Email Formatting | Review complete email | Email is readable and does not contain unintended placeholder content | Pass |

### Customer Profile and Order History

| Feature | Test | Expected Result | Result |
|---|---|---|---|
| Customer Profile | Open profile while authenticated | Personal profile is displayed | Pass |
| Delivery Information | Submit valid default delivery information | Delivery information is saved | Pass |
| Delivery Information | Update existing delivery information | Updated information is saved | Pass |
| Profile Persistence | Refresh profile page | Saved delivery information is retained | Pass |
| Profile Persistence | Log out and log in again | Saved delivery information is retained | Pass |
| Checkout Prepopulation | Open checkout while authenticated with saved details | Saved delivery information populates checkout form | Pass |
| Email Management | Select email management link | Email management page opens | Pass |
| Password Management | Select password management link | Password management page opens | Pass |
| Protected Profile | Open profile while logged out | Visitor is redirected to login | Pass |
| Order History | Open registered customer profile | Previous paid orders are displayed | Pass |
| Order Details | Select a previous paid order | Correct order details are displayed | Pass |
| Order Items | Review purchased products within order details | Correct products, quantities and sizes are displayed | Pass |
| Order Total | Review previous order total | Correct historical order total is displayed | Pass |
| Delivery Information | Review previous order delivery information | Correct historical delivery information is displayed | Pass |
| Order Sorting | Review multiple paid orders | Most recent paid orders appear first | Pass |
| Order Status | Review customer order history | Pending and failed orders are excluded | Pass |
| Invalid Order | Request a non-existent order number | Application returns a 404 response | Pass |
| Order Ownership | Attempt to access another customer's order | Unauthorised access is prevented | Pass |
| Protected Order History | Request order details while logged out | Visitor is redirected to login | Pass |

### Administration and Product Management

| Feature | Test | Expected Result | Result |
|---|---|---|---|
| Administrator Login | Log in using valid superuser credentials | Django administration interface opens | Pass |
| Create Product | Submit valid product information | New product is created | Pass |
| Product Category | Assign a product to an existing category | Product is associated with the selected category | Pass |
| Product Price | Assign a valid product price | Product price is saved | Pass |
| Sale Price | Assign a valid discounted price | Discounted price is saved and displayed | Pass |
| Product Sizes | Configure available product sizes | Configured sizes are saved | Pass |
| Product Image | Configure product image | Product image is saved and displayed | Pass |
| Read Product | Open newly created product on website | Product information is displayed correctly | Pass |
| Update Product | Edit existing product information | Updated product information is saved | Pass |
| Update Price | Change existing product price | Updated price is displayed on website | Pass |
| Delete Product | Confirm deletion of temporary test product | Product is removed from the database and catalogue | Pass |
| Catalogue Integrity | Review catalogue after deleting temporary test product | Original 30 products and four categories remain | Pass |
| New Arrivals | Mark selected products as new arrivals | Selected products appear in homepage New Arrivals section | Pass |
| Category Management | Create, edit and delete a temporary category | Category CRUD operations complete successfully | Pass |
| Anonymous Admin Access | Open administration interface while logged out | Administration login page is displayed | Pass |
| Customer Admin Access | Attempt administration access using an ordinary customer account | Administrative access is prevented | Pass |
| Administration Models | Open registered administration model pages | Authorised administrator can access management pages | Pass |
| Administrator Logout | Log out of administration interface | Administrator session is logged out | Pass |
| Protected Administration | Reopen protected administration page after logout | Administrator is required to authenticate again | Pass |

### Responsive Layout

| Feature | Test | Expected Result | Result | Screenshot |
|---|---|---|---|---|
| Responsive Layout | Test mobile viewport | Content adapts without horizontal overflow | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-layout.png) |
| Responsive Layout | Test tablet viewport | Content adapts correctly to tablet screen dimensions | Pass | ![screenshot](documentation/images/testing-screenshots/tablet-layout.png) |
| Responsive Layout | Test desktop viewport | Full desktop layout displays correctly | Pass | ![screenshot](documentation/images/testing-screenshots/chrome-desktop-home.png) |
| Responsive Layout | Test large desktop viewport | Homepage content and hero banner display correctly | Pass | ![screenshot](documentation/images/testing-screenshots/large-desktop-layout.png) |
| Responsive Navigation | Open mobile navigation menu | Menu opens without pushing the main page content down | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-navigation.png) |
| Responsive Product Catalogue | Browse products on smaller screens | Product grid adapts to available screen width | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-product-catalogue.png) |
| Responsive Product Details | Open product details on mobile | Product information and purchase controls remain accessible | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-product-details.png) |
| Responsive Shopping Bag | Open shopping bag on mobile | Product information and shopping bag controls remain accessible | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-shopping-bag.png) |
| Responsive Checkout | Open checkout on mobile | Order summary, delivery form and payment interface remain accessible | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-checkout.png) |
| Responsive Authentication | Open authentication pages on mobile | Forms remain readable and usable | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-authentication.png) |
| Responsive Profile | Open customer profile on mobile | Profile information and order history remain accessible | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-profile.png) |
| Responsive Footer | Review footer across different screen widths | Footer content adapts without overlapping | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-footer.png) |

---

## User Story Testing

User story testing was carried out to evaluate whether the implemented functionality meets the requirements defined during the planning and Agile development stages of Sia Shop.

The user stories were organised within the GitHub Project Board and used to guide the development of the application.

Each user story was evaluated against its associated functionality and acceptance criteria.

The testing process focused on three main user groups:

- Guest customers.
- Registered customers.
- Store owners and authorised administrators.

### User Story Acceptance Testing

| User Story | Acceptance Criteria Met | Result |
|---|---|---|
| US01 - User Registration | Visitors can register an account, submit valid registration information, receive a verification email and verify their email address. | Pass |
| US02 - Login and Logout | Registered customers can log in using their username or email address, receive feedback for invalid credentials and securely log out. | Pass |
| US03 - Personal User Profile | Registered customers can access their personal profile, save and update default delivery information and view previous paid orders. | Pass |
| US04 - View Products | Customers can browse the complete product catalogue, view product images, names, prices and available product categories. | Pass |
| US05 - View Individual Product Details | Customers can select a product and view its image, name, description, price, available sizes and purchase options. | Pass |
| US06 - View Clearance and Special Offers | Customers can browse discounted products and identify original prices, sale prices and promotional offers. | Pass |
| US07 - Sort Products | Customers can sort products using the available sorting options. Price and name sorting have been tested. Remaining sorting options require confirmation. | Pass |
| US08 - Sort Products Within a Category | Customers can select a category and sort products while retaining the selected category filter. Final combined filtering and sorting verification is required. | Pass |
| US09 - Search for Products | Customers can search for products and view matching results. Final verification of no-results feedback is required. | Pass |
| US10 - Select Product Size and Quantity | Customers can select available product sizes and quantities. Required size selection and invalid quantities are validated. | Pass |
| US11 - View Shopping Bag | Customers can view selected products, images, sizes, quantities, individual prices, subtotals and the shopping bag total. | Pass |
| US12 - Modify Shopping Bag | Customers can update product quantities, remove products and view recalculated shopping bag totals. Shopping bag contents are retained during page refreshes. | Pass |
| US13 - Enter Payment Details | Guest and registered customers can access checkout, review their order summary, enter delivery information and submit payment details using Stripe Payment Elements. | Pass |
| US14 - Secure Payment and Personal Details | Stripe test payments, server-side payment validation, webhook processing, failed payment handling, payment retries, order confirmation emails and order ownership checks have been tested. | Pass |
| US15 - Add Products | Authorised administrators can create products with the required product information, categories, prices, images and size options. Newly created products appear within the catalogue. | Pass |
| US16 - Edit Products | Authorised administrators can update existing product information and the changes are reflected within the product catalogue. | Pass |
| US17 - Delete Products | Authorised administrators can confirm product deletion and remove products from the database and product catalogue. | Pass |

### Guest Customer User Stories

The following functionality was evaluated from the perspective of an unauthenticated customer:
- Browsing the product catalogue.
- Viewing individual product details.
- Browsing product categories.
- Viewing discounted products.
- Searching for products.
- Sorting products.
- Selecting product sizes and quantities.
- Adding products to the shopping bag.
- Updating shopping bag quantities.
- Removing products from the shopping bag.
- Completing guest checkout.
- Receiving an order confirmation email.
- Accessing the associated guest order confirmation page.
- Registering for a customer account.

### Registered Customer User Stories

The following functionality was evaluated from the perspective of a registered customer:
- Registering and verifying an account.
- Logging in using a username or email address.
- Logging out.
- Resetting a forgotten password.
- Changing an existing password.
- Managing account email addresses.
- Accessing a personal profile.
- Saving and updating default delivery information.
- Using saved delivery information during checkout.
- Completing successful payments.
- Receiving order confirmation emails.
- Viewing previous paid orders.
- Viewing individual order details.
- Accessing only information associated with the authenticated account.

### Store Owner and Administrator User Stories

The following functionality was evaluated from the perspective of an authorised administrator:
- Accessing the Django administration interface.
- Viewing existing product records.
- Creating new products.
- Assigning products to categories.
- Configuring product prices.
- Configuring discounted prices.
- Configuring available product sizes.
- Managing product images.
- Editing existing products.
- Deleting products.
- Managing new arrival statuses.
- Reviewing customer orders.
- Reviewing payment statuses.
- Reviewing guest and registered customer orders.
- Preventing ordinary customers from accessing administrative functionality.

---

## Responsive Testing
I have tested Sia Shop to highlight any responsiveness problems and also to make sure the shopping experience appears to remain constant regardless of the size of the screen.
To test the responsiveness I used the viewport size alteration when testing both locally and on the live website as well as using Google Chrome DevTools.
Sia Shop implements responsive by using flexible layouts, responsive images, custom CSS, media queries and Bootstrap 5 to adapt the page to various sizes.

### Screen Sizes Tested

The following viewport widths were used during responsive testing:

| Device / Size | Viewport Width |
|---|---:|
| Mobile Small | 320px |
| Mobile Medium | 375px |
| Mobile Large | 425px |
| Tablet | 768px |
| Laptop | 1024px |
| Desktop | 1440px |
| Large Desktop | 1920px |

These viewport sizes represent common mobile, tablet, laptop and desktop screen dimensions.

Testing through browser device emulation does not replace testing on physical devices.

### Responsive Design Testing

| Device / Size | Area Tested | Expected Result | Result | Screenshot |
|---|---|---|---|---|
| Mobile Small - 320px | Homepage | Content remains readable without horizontal scrolling | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-small-home.png) |
| Mobile Medium - 375px | Homepage | Homepage sections adapt correctly to available screen width | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-medium-home.png) |
| Mobile Large - 425px | Homepage | Images, headings and buttons display correctly | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-large-home.png) |
| Tablet - 768px | Homepage | Homepage layout adapts correctly to tablet dimensions | Pass | ![screenshot](documentation/images/testing-screenshots/tablet-portrait-home.png) |
| Tablet Landscape | Homepage | Content remains readable and correctly positioned | Pass | ![screenshot](documentation/images/testing-screenshots/tablet-landscape-home.png) |
| Laptop - 1024px | Homepage | Desktop navigation and homepage content display correctly | Pass | ![screenshot](documentation/images/testing-screenshots/laptop-home.png) |
| Desktop - 1440px | Homepage | Full desktop layout displays correctly | Pass | ![screenshot](documentation/images/testing-screenshots/chrome-desktop-home.png) |
| Large Desktop - 1920px | Homepage | Hero banner and homepage content remain correctly positioned | Pass | ![screenshot](documentation/images/testing-screenshots/large-desktop-layout.png) |

### Header and Navigation

| Device / Size | Area Tested | Expected Result | Result | Screenshot |
|---|---|---|---|---|
| Mobile Phone | Header | Website branding, account icon and shopping bag icon remain accessible | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-header.png) |
| Mobile Phone | Navigation | Collapsed navigation button is displayed | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-navigation.png) |
| Mobile Phone | Navigation | Navigation menu opens correctly | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-navigation.png) |
| Mobile Phone | Navigation | Navigation menu closes correctly | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-navigation-closed.png) |
| Mobile Phone | Navigation Overlay | Expanded navigation does not push the homepage content down | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-navigation.png) |
| Mobile Phone | Search Bar | Search input and submission button remain accessible | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-navigation-closed.png) |
| Tablet Portrait | Navigation | Collapsed navigation remains accessible | Pass | ![screenshot](documentation/images/testing-screenshots/tablet-navigation.png) |
| Tablet Landscape | Navigation | Navigation adapts according to the available viewport width | Pass | ![screenshot](documentation/images/testing-screenshots/tablet-landscape-navigation.png) |
| Laptop | Navigation | Desktop navigation links are displayed correctly | Pass | ![screenshot](documentation/images/testing-screenshots/navigation.png) |
| Desktop | Navigation | Navigation links, dropdowns and search functionality remain accessible | Pass | ![screenshot](documentation/images/testing-screenshots/navigation.png) |

### Homepage Sections

| Device / Size | Area Tested | Expected Result | Result | Screenshot |
|---|---|---|---|---|
| Mobile Phone | Hero Banner | Hero image, heading, description and button remain visible | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-hero-banner.png) |
| Tablet | Hero Banner | Hero image and promotional content adapt to tablet dimensions | Pass | ![screenshot](documentation/images/testing-screenshots/tablet-hero-banner.png) |
| Desktop | Hero Banner | Hero image and promotional content display correctly | Pass | ![screenshot](documentation/images/testing-screenshots/hero-banner.png) |
| Large Desktop | Hero Banner | Main subject of hero image remains appropriately positioned | Pass | ![screenshot](documentation/images/testing-screenshots/large-desktop-monitor-home.png) |
| Mobile Phone | New Arrivals | Product cards adapt to available screen width | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-new-arrivals.png) |
| Tablet | New Arrivals | Product cards remain readable and correctly aligned | Pass | ![screenshot](documentation/images/testing-screenshots/tablet-new-arrivals.png) |
| Desktop | New Arrivals | Product cards are displayed correctly | Pass | ![screenshot](documentation/images/testing-screenshots/new-arrivals.png) |
| Mobile Phone | Latest Offers | Promotional product cards and prices remain readable | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-latest-offers.png) |
| Tablet | Latest Offers | Promotional product grid adapts correctly | Pass | ![screenshot](documentation/images/testing-screenshots/tablet-latest-offers.png) |
| Desktop | Latest Offers | Discounted products are displayed correctly | Pass | ![screenshot](documentation/images/testing-screenshots/latest-offers.png) |
| Mobile Phone | Collections | Collection cards stack correctly | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-collections.png) |
| Tablet | Collections | Collection cards adapt to available screen width | Pass | ![screenshot](documentation/images/testing-screenshots/tablet-collections.png) |
| Desktop | Collections | Collection cards display correctly in the desktop layout | Pass | ![screenshot](documentation/images/testing-screenshots/collections.png) |
| Mobile Phone | Why Shop With Us | Benefit icons and descriptions remain readable | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-why-shop-with-us.png) |
| Tablet | Why Shop With Us | Benefit cards adapt correctly to tablet dimensions | Pass | ![screenshot](documentation/images/testing-screenshots/tablet-why-shop-with-us.png) |
| Desktop | Why Shop With Us | Four customer benefits are displayed correctly | Pass | ![screenshot](documentation/images/testing-screenshots/why-shop-with-us.png) |
| Mobile Phone | About Section | Website information remains readable | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-about-section.png) |
| Desktop | About Section | Website information remains correctly aligned | Pass | ![screenshot](documentation/images/testing-screenshots/about-section.png) |

### Product Catalogue and Product Details

| Device / Size | Area Tested | Expected Result | Result | Screenshot |
|---|---|---|---|---|
| Mobile Phone | Product Catalogue | Product cards adapt to smaller screen dimensions | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-product-catalogue.png) |
| Tablet | Product Catalogue | Product grid adapts correctly to tablet dimensions | Pass | ![screenshot](documentation/images/testing-screenshots/tablet-product-catalogue.png) |
| Laptop | Product Catalogue | Product grid displays correctly | Pass | ![screenshot](documentation/images/testing-screenshots/product-catalogue.png) |
| Desktop | Product Catalogue | Product cards display correctly within the available content area | Pass | ![screenshot](documentation/images/testing-screenshots/product-catalogue.png) |
| Mobile Phone | Product Filters | Search, filtering and sorting controls remain accessible | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-product-filters.png) |
| Mobile Phone | Product Images | Images retain suitable proportions without distortion | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-product-catalogue.png) |
| Mobile Phone | Product Details | Product image and information stack correctly | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-product-details.png) |
| Tablet | Product Details | Product information adapts correctly to tablet dimensions | Pass | ![screenshot](documentation/images/testing-screenshots/tablet-product-details.png) |
| Desktop | Product Details | Product image and product information display correctly | Pass | ![screenshot](documentation/images/testing-screenshots/product-details.png) |
| Mobile Phone | Product Size and Quantity | Size selection and quantity controls remain accessible | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-product-details.png) |
| Mobile Phone | Add to Bag | Add to Bag button remains visible and usable | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-product-details.png) |

### Shopping Bag and Checkout

| Device / Size | Area Tested | Expected Result | Result | Screenshot |
|---|---|---|---|---|
| Mobile Phone | Shopping Bag | Product information remains readable without horizontal overflow | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-shopping-bag.png) |
| Tablet | Shopping Bag | Shopping bag content adapts correctly | Pass | ![screenshot](documentation/images/testing-screenshots/tablet-shopping-bag.png) |
| Desktop | Shopping Bag | Product information and order summary display correctly | Pass | ![screenshot](documentation/images/testing-screenshots/shopping-bag.png) |
| Mobile Phone | Quantity Controls | Quantity controls and update buttons remain accessible | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-bag-controls.png) |
| Mobile Phone | Remove Product | Remove product controls remain accessible | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-bag-controls.png) |
| Mobile Phone | Checkout | Checkout form and order summary adapt correctly | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-checkout.png) |
| Tablet | Checkout | Delivery form and order summary remain accessible | Pass | ![screenshot](documentation/images/testing-screenshots/tablet-checkout.png) |
| Desktop | Checkout | Checkout form and order summary display correctly | Pass | ![screenshot](documentation/images/testing-screenshots/checkout-page.png) |
| Mobile Phone | Stripe Payment Element | Payment fields remain visible and usable | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-stripe-payment.png) |
| Desktop | Order Confirmation | Order confirmation content displays correctly | Pass | ![screenshot](documentation/images/testing-screenshots/checkout-success.png) |

### Authentication and Customer Profile

| Device / Size | Area Tested | Expected Result | Result | Screenshot |
|---|---|---|---|---|
| Mobile Phone | Registration | Registration form fits within available screen width | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-registration.png) |
| Tablet | Registration | Registration form remains correctly positioned | Pass | ![screenshot](documentation/images/testing-screenshots/tablet-registration.png) |
| Desktop | Registration | Registration form remains readable and correctly aligned | Pass | ![screenshot](documentation/images/testing-screenshots/registration-page.png) |
| Mobile Phone | Login | Login fields and buttons remain accessible | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-login.png) |
| Mobile Phone | Password Reset | Password reset form remains readable and usable | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-password-reset.png) |
| Mobile Phone | Password Change | Password change form adapts correctly | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-password-change.png) |
| Mobile Phone | Customer Profile | Delivery information form and account links remain accessible | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-profile.png) |
| Tablet | Customer Profile | Profile content adapts correctly to tablet dimensions | Pass | ![screenshot](documentation/images/testing-screenshots/tablet-profile.png) |
| Desktop | Customer Profile | Profile information and order history display correctly | Pass | ![screenshot](documentation/images/testing-screenshots/customer-profile.png) |
| Mobile Phone | Order History | Previous orders remain readable and accessible | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-order-history.png) |

### Footer

| Device / Size | Area Tested | Expected Result | Result | Screenshot |
|---|---|---|---|---|
| Mobile Phone | Footer | Footer sections stack correctly without overlapping | Pass | ![screenshot](documentation/images/testing-screenshots/mobile-footer.png) |
| Tablet | Footer | Footer content adapts to available screen width | Pass | ![screenshot](documentation/images/testing-screenshots/tablet-footer.png) |
| Desktop | Footer | Footer content remains correctly aligned | Pass | ![screenshot](documentation/images/testing-screenshots/footer.png) |

### Responsive Issues Identified During Development

#### Homepage Hero Banner Cropping

During responsive testing, an issue was identified where the homepage hero image was cropped incorrectly on larger desktop screens.
The main subject of the image was not positioned appropriately when the available screen dimensions increased.

The issue was addressed by:
- Adjusting the hero banner background positioning.
- Introducing additional responsive media queries.
- Increasing the hero banner minimum height on larger desktop screens.
- Adjusting mobile hero banner dimensions.
- Applying a mobile-specific Cloudinary image transformation.
- Adjusting the positioning of promotional content.

The updated hero banner was visually reviewed and approved during development.

#### Mobile Navigation Layout

The original mobile navigation expanded by pushing the main website content further down the page.
This created an undesirable layout shift when opening and closing the navigation menu.
The navigation was updated to use an overlay-style layout on smaller screens.

Additional improvements included:
- Responsive navigation positioning.
- Appropriate navigation stacking order.
- Maximum navigation menu height.
- Vertical scrolling within the expanded menu when required.
- Improved navigation toggle icons.
- Accessible navigation toggle labels.
- Visible keyboard focus styling.

The updated mobile navigation was visually reviewed during development.

---

## Cross-Browser Testing

Cross-browser testing is used to evaluate the compatibility of Sia Shop across different web browsers, operating systems and devices.
The aim of cross browser testing is to allow the user to utilise the website and complete the primary shopping processes using their preferred supported browser regardless of browser.
Sia Shop aims to function across all current popular browsers using Django templates, JavaScript, Bootstrap 5, CSS3 and HTML5 to provide a uniform experience across all modern browsers.
Chrome was used mainly for the development and testing of Sia Shop.
Further cross browser testing will be carried out using Mozilla Firefox, Safari, Microsoft Edge and Chrome on Android.

### Browser Compatibility Testing

| Browser | Device | Page | Result | Screenshot |
|---|---|---|---|---|
| Google Chrome | Desktop | Homepage | Pass | ![screenshot](documentation/images/testing-screenshots/chrome-desktop-home.png) |
| Google Chrome | Desktop | Product Catalogue | Pass | ![screenshot](documentation/images/testing-screenshots/product-catalogue.png) |
| Google Chrome | Desktop | Product Details | Pass | ![screenshot](documentation/images/testing-screenshots/product-details.png) |
| Google Chrome | Desktop | Shopping Bag | Pass | ![screenshot](documentation/images/testing-screenshots/shopping-bag.png) |
| Google Chrome | Desktop | Checkout | Pass | ![screenshot](documentation/images/testing-screenshots/checkout-page.png) |
| Google Chrome | Desktop | Order Confirmation | Pass | ![screenshot](documentation/images/testing-screenshots/checkout_success.png) |
| Google Chrome | Desktop | Customer Registration | Pass | ![screenshot](documentation/images/testing-screenshots/registration-page.png) |
| Google Chrome | Desktop | Customer Login | Pass | ![screenshot](documentation/images/testing-screenshots/login-page.png) |
| Google Chrome | Desktop | Customer Profile | Pass | ![screenshot](documentation/images/testing-screenshots/customer-profile.png) |
| Google Chrome | Desktop | Order History | Pass | ![screenshot](documentation/images/testing-screenshots/order-history.png) |
| Microsoft Edge | Desktop | Homepage | Pass | ![screenshot](documentation/images/testing-screenshots/edge-desktop-home.png) |
| Microsoft Edge | Desktop | Product Catalogue | Pass | ![screenshot](documentation/images/testing-screenshots/edge-desktop-products.png) |
| Microsoft Edge | Desktop | Product Details | Pass | ![screenshot](documentation/images/testing-screenshots/edge-desktop-product-details.png) |
| Microsoft Edge | Desktop | Shopping Bag | Pass | ![screenshot](documentation/images/testing-screenshots/edge-desktop-bag.png) |
| Microsoft Edge | Desktop | Checkout | Pass | ![screenshot](documentation/images/testing-screenshots/edge-desktop-checkout.png) |
| Microsoft Edge | Desktop | Order Confirmation | Pass | ![screenshot](documentation/images/testing-screenshots/edge-desktop-checkout-success.png) |
| Microsoft Edge | Desktop | Customer Registration | Pass | ![screenshot](documentation/images/testing-screenshots/edge-desktop-registration.png) |
| Microsoft Edge | Desktop | Customer Login | Pass | ![screenshot](documentation/images/testing-screenshots/edge-desktop-login.png) |
| Microsoft Edge | Desktop | Customer Profile | Pass | ![screenshot](documentation/images/testing-screenshots/edge-desktop-profile.png) |
| Microsoft Edge | Desktop | Order History | Pass | ![screenshot](documentation/images/testing-screenshots/edge-desktop-order-history.png) |
| Mozilla Firefox | Desktop | Homepage | Pass | ![screenshot](documentation/images/testing-screenshots/firefox-desktop-home.png) |
| Mozilla Firefox | Desktop | Product Catalogue | Pass | ![screenshot](documentation/images/testing-screenshots/firefox-desktop-products.png) |
| Mozilla Firefox | Desktop | Product Details | Pass | ![screenshot](documentation/images/testing-screenshots/firefox-desktop-product-details.png) |
| Mozilla Firefox | Desktop | Shopping Bag | Pass | ![screenshot](documentation/images/testing-screenshots/firefox-desktop-bag.png) |
| Mozilla Firefox | Desktop | Checkout | Pass | ![screenshot](documentation/images/testing-screenshots/firefox-desktop-checkout.png) |
| Mozilla Firefox | Desktop | Order Confirmation | Pass | ![screenshot](documentation/images/testing-screenshots/firefox-desktop-checkout-success.png) |
| Mozilla Firefox | Desktop | Customer Registration | Pass | ![screenshot](documentation/images/testing-screenshots/firefox-desktop-registration.png) |
| Mozilla Firefox | Desktop | Customer Login | Pass | ![screenshot](documentation/images/testing-screenshots/firefox-desktop-login.png) |
| Mozilla Firefox | Desktop | Customer Profile | Pass | ![screenshot](documentation/images/testing-screenshots/firefox-desktop-profile.png) |
| Mozilla Firefox | Desktop | Logout | Pass | ![screenshot](documentation/images/testing-screenshots/firefox-desktop-logout.png) |
| Safari | iPhone | Homepage | Pass | ![screenshot](documentation/images/testing-screenshots/safari-iphone-home.png) |
| Safari | iPhone | Mobile Navigation | Pass | ![screenshot](documentation/images/testing-screenshots/safari-iphone-navigation.png) |
| Safari | iPhone | Product Catalogue | Pass | ![screenshot](documentation/images/testing-screenshots/safari-iphone-products.png) |
| Safari | iPhone | Product Details | Pass | ![screenshot](documentation/images/testing-screenshots/safari-iphone-product-details.png) |
| Safari | iPhone | Shopping Bag | Pass | ![screenshot](documentation/images/testing-screenshots/safari-iphone-bag.png) |
| Safari | iPhone | Checkout | Pass | ![screenshot](documentation/images/testing-screenshots/safari-iphone-checkout.png) |
| Safari | iPhone | Order Confirmation | Pass | ![screenshot](documentation/images/testing-screenshots/safari-iphone-checkout-success.png) |
| Safari | iPhone | Customer Login | Pass | ![screenshot](documentation/images/testing-screenshots/safari-iphone-login.png) |
| Safari | iPhone | Customer Profile | Pass | ![screenshot](documentation/images/testing-screenshots/safari-iphone-profile.png) |
| Google Chrome | Android | Homepage | Pass | ![screenshot](documentation/images/testing-screenshots/chrome-android-home.png) |
| Google Chrome | Android | Mobile Navigation | Pass | ![screenshot](documentation/images/testing-screenshots/chrome-android-navigation.png) |
| Google Chrome | Android | Product Catalogue | Pass | ![screenshot](documentation/images/testing-screenshots/chrome-android-products.png) |
| Google Chrome | Android | Product Details | Pass | ![screenshot](documentation/images/testing-screenshots/chrome-android-product-details.png) |
| Google Chrome | Android | Shopping Bag | Pass | ![screenshot](documentation/images/testing-screenshots/chrome-android-bag.png) |
| Google Chrome | Android | Checkout | Pass | ![screenshot](documentation/images/testing-screenshots/chrome-android-checkout.png) |
| Google Chrome | Android | Customer Login | Pass | ![screenshot](documentation/images/testing-screenshots/chrome-android-login.png) |
| Google Chrome | Android | Customer Profile | Pass | ![screenshot](documentation/images/testing-screenshots/chrome-android-profile.png) |

---

## Authentication and Authorisation Testing
Testing was carried out for authentication and authorisation to ensure that the customer accounts, private data, admin access and safe features are all managed correctly in Sia Shop.
Customer registration, email verification, login, logout, password and security are all implemented using Django’s authentication system and Django Allauth.
Authentication refers to verifying who a user is, and authorisation refers to what features and data once a user has been authenticated may be accessed.

The application supports three main access levels:
- Unauthenticated visitors and guest customers.
- Authenticated registered customers.
- Authorised administrators and superusers.

### Authentication Testing

| User Story | Result |
|---|---|
| Open the customer registration page while logged out | Pass |
| Register a new customer account using valid information | Pass |
| Attempt registration with empty required fields | Pass |
| Attempt registration with mismatched passwords | Pass |
| Attempt registration with mismatched email addresses | Pass |
| Attempt registration using an existing username | Pass |
| Attempt registration using an existing email address and confirm that a duplicate account is not created | Pass |
| Receive an account verification email following registration | Pass |
| Follow the verification link and verify the customer account | Pass |
| Attempt to access authenticated functionality before email verification | Pass |
| Log in using a valid username and password | Pass |
| Log in using a valid email address and password | Pass |
| Attempt login using an incorrect password | Pass |
| Attempt login using a non-existent username | Pass |
| Confirm that invalid login credentials do not authenticate the customer | Pass |
| Log out of an authenticated customer account | Pass |
| Attempt to access the customer profile after logging out | Pass |
| Confirm that protected functionality requires authentication | Pass |

### Password Management Testing

| User Story | Result |
|---|---|
| Open the password reset request page | Pass |
| Submit a registered email address to request a password reset | Pass |
| Receive a password reset email | Pass |
| Follow the valid password reset link | Pass |
| Attempt to reset the password using mismatched passwords | Pass |
| Reset the password using valid matching passwords | Pass |
| Attempt login using the previous password | Pass |
| Log in successfully using the new password | Pass |
| Attempt to reuse a previously completed password reset link | Pass |
| Open the password change page while authenticated | Pass |
| Attempt to change the password using an incorrect current password | Pass |
| Change the password using the correct current password | Pass |
| Confirm that the updated password can be used to authenticate | Pass |

### Email Address Management Testing

| User Story | Result |
|---|---|
| Open the email management page while authenticated | Pass |
| View the existing primary email address | Pass |
| Confirm that the existing email verification status is displayed | Pass |
| Add an additional email address to the customer account | Pass |
| Request another email verification message | Pass |
| Verify the additional email address | Pass |
| Change the primary email address to a verified secondary address | Pass |
| Remove an additional email address | Pass |
| Attempt to remove the only remaining email address | Pass |
| Attempt to access email management while logged out | Pass |

### Guest Customer Authorisation Testing

Guest customers are permitted to browse products and complete purchases without creating an account.
However, guest customers must not be able to access registered customer profiles, personal order histories or administrative functionality.

| User Story | Result |
|---|---|
| Open the homepage while logged out | Pass |
| Browse the product catalogue while logged out | Pass |
| Open individual product details while logged out | Pass |
| Search for products while logged out | Pass |
| Add products to the shopping bag while logged out | Pass |
| Update shopping bag quantities while logged out | Pass |
| Remove products from the shopping bag while logged out | Pass |
| Access checkout without creating an account | Pass |
| Complete a successful guest test payment | Pass |
| Access the associated guest order confirmation page | Pass |
| Receive a guest order confirmation email | Pass |
| Confirm that the guest order is not associated with a registered customer account | Pass |
| Attempt to access the customer profile while logged out | Pass |
| Attempt to access registered customer order history while logged out | Pass |
| Attempt to access another guest customer's order confirmation page | Pass |
| Attempt to access the administration interface while logged out | Pass |

### Registered Customer Authorisation Testing

Registered customers are permitted to access their personal profiles, manage their account information and view their own paid orders.
Registered customers are not permitted to access personal information or order records belonging to other customers.

| User Story | Result |
|---|---|
| Log in as a registered customer | Pass |
| Access the authenticated customer's personal profile | Pass |
| Save default delivery information | Pass |
| Update existing default delivery information | Pass |
| Confirm that saved delivery information is retained after logging out and logging in again | Pass |
| Confirm that saved delivery information populates the checkout form | Pass |
| Access personal email management functionality | Pass |
| Access personal password management functionality | Pass |
| View previous paid orders associated with the authenticated customer | Pass |
| Open individual paid order details | Pass |
| Confirm that pending orders are excluded from the paid order history | Pass |
| Confirm that failed orders are excluded from the paid order history | Pass |
| Attempt to access a non-existent order number | Pass |
| Attempt to access another registered customer's order history record | Pass |
| Confirm that unauthorised access to another customer's order is prevented | Pass |
| Attempt to access the administration interface using an ordinary customer account | Pass |

### Administrator Authorisation Testing

The administrative product management functionality can only be accessed by authorised users and superusers using the correct Django permissions.
Unauthenticated users and normal registered users should not have the ability to create, edit or delete products via the admin.

| User Story | Result |
|---|---|
| Attempt to access the Django administration interface while logged out | Pass |
| Confirm that the administration login page is displayed | Pass |
| Attempt administration login using an ordinary registered customer account | Pass |
| Confirm that administrative access is denied to the ordinary customer | Pass |
| Log in using valid superuser credentials | Pass |
| Confirm that the Django administration interface is accessible | Pass |
| Access the product management section | Pass |
| Access the category management section | Pass |
| Access the order management section | Pass |
| Access the registered customer and profile management sections | Pass |
| Create a new temporary product | Pass |
| Assign a product category and configure product information | Pass |
| Update an existing product | Pass |
| Delete a temporary product | Pass |
| Log out of the administration interface | Pass |
| Attempt to reopen a protected administration page after logging out | Pass |
| Confirm that administrative authentication is required again | Pass |
| Attempt to access a direct product creation URL using an ordinary customer account | Pass |
| Attempt to access a direct product editing URL using an ordinary customer account | Pass |
| Attempt to access a direct product deletion URL using an ordinary customer account | Pass |

---

## Checks and Validation

### Lighthouse

I have used Google Lighthouse to evaluate the performance, accessibility, best practices and SEO of the Sia Shop website.

| Page | Screenshot |
|---|---|
| Home | ![Home](./documentation/images/lighthouse_screenshots/lighthouse-home.png) |
| Products | ![Products](./documentation/images/lighthouse_screenshots/lighthouse-products.png) |
| Product Details | ![Product Details](./documentation/images/lighthouse_screenshots/lighthouse-product-details.png) |
| Sale | ![Sale](./documentation/images/lighthouse_screenshots/lighthouse-products-sale.png) |
| Shopping Bag | ![Shopping Bag](./documentation/images/lighthouse_screenshots/lighthouse-bag.png) |
| Checkout | ![Checkout](./documentation/images/lighthouse_screenshots/lighthouse-checkout.png) |
| My Profile | ![My Profile](./documentation/images/lighthouse_screenshots/lighthouse-profile.png) |
| Register | ![Register](./documentation/images/lighthouse_screenshots/lighthouse-register.png) |
| Login | ![Login](./documentation/images/lighthouse_screenshots/lighthouse-login.png) |
| Logout | ![Logout](./documentation/images/lighthouse_screenshots/lighthouse-logout.png) |
| Change Password | ![Change Password](./documentation/images/lighthouse_screenshots/lighthouse-password-change.png) |
| Manage Email Addresses | ![Manage Email Addresses](./documentation/images/lighthouse_screenshots/lighthouse-accounts-email.png) |

---

### W3C Markup Validator

The [W3C Markup Validator](https://validator.w3.org/) is used to validate the rendered HTML pages of the Sia Shop website.

| Page | Screenshot |
|---|---|
| Home | ![Home](./documentation/images/w3c_markup_validator/html-checker-home.png) |
| Products | ![Products](./documentation/images/w3c_markup_validator/html-checker-products.png) |
| Sale | ![Sale](./documentation/images/w3c_markup_validator/html-checker-sale.png) |
| Shopping Bag | ![Shopping Bag](./documentation/images/w3c_markup_validator/html-checker-bag.png) |
| My Profile | ![My Profile](./documentation/images/w3c_markup_validator/html-checker-profile.png) |
| Login | ![Login](./documentation/images/w3c_markup_validator/html-checker-login.png) |
| Logout | ![Logout](./documentation/images/w3c_markup_validator/html-checker-logout.png) |
| Change Password | ![Change Password](./documentation/images/w3c_markup_validator/html-checker-password-change.png) |
| Manage Email Addresses | ![Manage Email Addresses](./documentation/images/w3c_markup_validator/html-checker-accounts-email.png) |
| Accessories Page | ![Accessories Page](./documentation/images/w3c_markup_validator/html-checker-accessories.png) |
| Mens Accessories Page | ![Mens Accessories Page](./documentation/images/w3c_markup_validator/html-checker-mens-accessories.png) |
| Womens Accessories Page | ![Womens Accessories Page](./documentation/images/w3c_markup_validator/html-checker-womens-accessories.png) |
| Mens Clothing Page | ![Mens Clothing Page](./documentation/images/w3c_markup_validator/html-checker-mens-clothing.png) |
| Womens Clothing Page | ![Womens Clothing Page](./documentation/images/w3c_markup_validator/html-checker-womens-clothing.png) |

---

### W3C CSS Validator

The [W3C CSS Validator](https://jigsaw.w3.org/css-validator/) is used to validate the custom CSS stylesheet.

| File | Screenshot |
|---|---|
| `static/css/base.css` | ![CSS Validation](./documentation/images/w3c_css_validator/css-validator.png) |

---

### WAVE Web Accessibility Evaluation

The [WAVE Web Accessibility Evaluation Tool](https://wave.webaim.org/) is used to evaluate the accessibility of the Sia Shop website.

| Page | Screenshot |
|---|---|
| Home | ![Home](./documentation/images/wave_screenshots/wave-home.png) |
| Products | ![Products](./documentation/images/wave_screenshots/wave-products.png) |
| Product Details | ![Product Details](./documentation/images/wave_screenshots/wave-product-details.png) |
| Sale | ![Sale](./documentation/images/wave_screenshots/wave-sale.png) |
| Shopping Bag | ![Shopping Bag](./documentation/images/wave_screenshots/wave-bag.png) |
| Register | ![Register](./documentation/images/wave_screenshots/wave-register.png) |
| Login | ![Login](./documentation/images/wave_screenshots/wave-login.png) |
| Accessories Page | ![Accessories Page](./documentation/images/wave_screenshots/wave-accessories.png) |
| Mens Accessories Page | ![Mens Accessories Page](./documentation/images/wave_screenshots/wave-mens-accessories.png) |
| Womens Accessories Page | ![Womens Accessories Page](./documentation/images/wave_screenshots/wave-womens-accessories.png) |
| Mens Clothing Page | ![Mens Clothing Page](./documentation/images/wave_screenshots/wave-mens-clothing.png) |
| Womens Clothing Page | ![Womens Clothing Page](./documentation/images/wave_screenshots/wave-womens-clothing.png) |

---

### JSHint JavaScript Code Validation

I have used the recommended [JSHint Validator](https://jshint.com/) to validate the custom JavaScript code used in the Sia Shop project.

| File | Screenshot |
|---|---|
| Stripe Elements JavaScript | ![Stripe Elements](./documentation/images/jshint/stripe-elements.png) |
| Email Removal Confirmation JavaScript | ![Email Removal Confirmation](./documentation/images/jshint/email-removal.png) |

---

### CI Python Linter (PEP8)

The [CI Python Linter](https://pep8ci.herokuapp.com/) is used to validate the Python code against the PEP8 style guidelines.

#### Sia Shop

| File | Screenshot |
|---|---|
| `sia_shop/settings.py` | ![Settings](./documentation/images/python-linter-screenshots/sia-shop-settings.png) |
| `sia_shop/urls.py` | ![URLs](./documentation/images/python-linter-screenshots/sia-shop-urls.png) |
| `sia_shop/asgi.py` | ![ASGI](./documentation/images/python-linter-screenshots/sia-shop-asgi.png) |
| `sia_shop/wsgi.py` | ![WSGI](./documentation/images/python-linter-screenshots/sia-shop-wsgi.png) |

#### Home Application

| File | Screenshot |
|---|---|
| `home/views.py` | ![Home Views](./documentation/images/python-linter-screenshots/home-views.png) |
| `home/urls.py` | ![Home URLs](./documentation/images/python-linter-screenshots/home-urls.png) |
| `home/apps.py` | ![Home Apps](./documentation/images/python-linter-screenshots/home-apps.png) |

#### Products Application

| File | Screenshot |
|---|---|
| `products/models.py` | ![Products Models](./documentation/images/python-linter-screenshots/products-models.png) |
| `products/views.py` | ![Products Views](./documentation/images/python-linter-screenshots/products-views.png) |
| `products/urls.py` | ![Products URLs](./documentation/images/python-linter-screenshots/products-urls.png) |
| `products/admin.py` | ![Products Admin](./documentation/images/python-linter-screenshots/products-admin.png) |
| `products/apps.py` | ![Products Apps](./documentation/images/python-linter-screenshots/products-apps.png) |

#### Bag Application

| File | Screenshot |
|---|---|
| `bag/views.py` | ![Bag Views](./documentation/images/python-linter-screenshots/bag-views.png) |
| `bag/urls.py` | ![Bag URLs](./documentation/images/python-linter-screenshots/bag-urls.png) |
| `bag/apps.py` | ![Bag Apps](./documentation/images/python-linter-screenshots/bag-apps.png) |
