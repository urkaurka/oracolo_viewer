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
