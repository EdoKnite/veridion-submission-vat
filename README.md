# veridion-submission-vat

This is a repository made for holding the result of my work for the Veridion recruiting process.

*UK VAT numbers are nine digits with a checksum, so only a small fraction of the possible combinations are valid. What happens if you point that \*observation at HMRC’s checker, and is it a good idea?*

You actually could brute force check the number for every company you need the number for. You could make this data public for everyone, once a year so there is an incentive in buying the most up-to-date dataset from you. Maybe it is not legal to do it forcefully and surely by occupying HMRC's resources we would not be in the clear. But if we use this method, taking into consideration the limit of requests put by HMRC, to at least have a basic dataset that does not update real time is a good start for any project regarding this data. 3 requests per second per application should be enough to build this dataset in under 40 days. I came up with this number by searching for how many valid numbers there can be. After it's made public, there is no need for other people to do it again and could bring more clients in.

*How would you keep this dataset current, given companies register and deregister continuously?*

Every daily update from the Companies house I would retrieve all the companies that have changed in their database and check if they are part of the ones I have stored in the dataset. If they deregistered I would keep the information stored on that VAT number and mark it as deregistered, but I would check if there is a new company that got that number with the HMRC checker and branch out of the number's history.

*How would you know your dataset was wrong at scale, with nothing complete to compare it against?*

I do not think the dataset would be wrong at scale because of the use of HMRC's checker. If the number does not match the company's details I would just not put it in. I think it is better to have a partial dataset than a wrong one. If I really have to check it, there should be a smart way of comparing the data in the set that tells you if it is good. Maybe with the help of the checksum to at least see if the numbers are correct and if none repeat.

*Which of your sources would you not be comfortable using in a product we sell, and why?*

I believe that the source I used for getting the VAT numbers is actually a good one, but needs to be compensated to get the data legally. I would not use it because I think that I could build something that does that. Also the fact that I used it in a cheaty way makes me feel not very comfortable with using it as I did in something that people buy.