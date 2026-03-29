from ray_trace import V, Ray, Sphere, trace
s = Sphere(V(0,0,-3), 1, (255,0,0))
r = Ray(V(0,0,0), V(0,0,-1))
t = s.intersect(r)
assert t is not None and abs(t-2)<0.01
r2 = Ray(V(0,0,0), V(0,1,0))
assert s.intersect(r2) is None
color = trace(r, [s], V(2,3,0))
assert color[0] > 0
print("Ray trace tests passed")