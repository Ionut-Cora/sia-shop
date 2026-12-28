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
