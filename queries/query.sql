\dt

\d+ blog_post


select id,
       external_id
from blog_post
limit 20

delete from blog_post


select external_id,
       title
from blog_post
order by external_id
limit 10


select count(*)
from blog_post



select title,
       text
from blog_post
group by title, text
having count(*) > 1


delete
from blog_post
where title = 'Bozza automatica'

count(*)
from blog_post


select *
from blog_post
where external_id = 23


select length(text) len,
       text
from blog_post
where length(text) > 1000
order by len asc
limit 10

delete
from blog_post
where length(text) < 1000


select *
from blog_post
where external_id = 10
