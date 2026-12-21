// 将 $movieId 设为电影来源 ID。只返回两部影片中角色相同的人物。
MATCH (m:Movie {id: $movieId})<-[a:DIRECTED|ACTED_IN]-(p:Person)-[b:DIRECTED|ACTED_IN]->(other:Movie)
WHERE m <> other AND type(a) = type(b)
RETURN DISTINCT other.id AS movieId, other.title AS title, p.id AS personId,
       p.name AS person, type(a) AS relation
ORDER BY movieId, relation, personId
LIMIT 20
