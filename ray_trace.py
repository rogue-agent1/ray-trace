#!/usr/bin/env python3
"""Simple ray tracer. Zero dependencies."""
import math, sys

class V:
    def __init__(s,x=0,y=0,z=0): s.x,s.y,s.z=float(x),float(y),float(z)
    def __add__(s,o): return V(s.x+o.x,s.y+o.y,s.z+o.z)
    def __sub__(s,o): return V(s.x-o.x,s.y-o.y,s.z-o.z)
    def __mul__(s,k): return V(s.x*k,s.y*k,s.z*k)
    def dot(s,o): return s.x*o.x+s.y*o.y+s.z*o.z
    def mag(s): return math.sqrt(s.dot(s))
    def norm(s): m=s.mag(); return V(s.x/m,s.y/m,s.z/m) if m>0 else V()

class Ray:
    def __init__(s,o,d): s.origin=o; s.dir=d.norm()
    def at(s,t): return s.origin+s.dir*t

class Sphere:
    def __init__(s,center,radius,color): s.center=center; s.radius=radius; s.color=color
    def intersect(s,ray):
        oc=ray.origin-s.center; a=ray.dir.dot(ray.dir); b=2*oc.dot(ray.dir); c=oc.dot(oc)-s.radius**2
        d=b*b-4*a*c
        if d<0: return None
        t=(-b-math.sqrt(d))/(2*a)
        return t if t>0.001 else None
    def normal(s,p): return (p-s.center).norm()

def render(w, h, spheres, light):
    pixels = []
    for y in range(h):
        row = []
        for x in range(w):
            u = (x - w/2) / w
            v = -(y - h/2) / h
            ray = Ray(V(0,0,0), V(u, v, -1))
            color = trace(ray, spheres, light)
            row.append(color)
        pixels.append(row)
    return pixels

def trace(ray, spheres, light, depth=0):
    closest_t = float("inf"); closest = None
    for s in spheres:
        t = s.intersect(ray)
        if t and t < closest_t:
            closest_t = t; closest = s
    if not closest: return (0,0,0)
    hit = ray.at(closest_t)
    n = closest.normal(hit)
    to_light = (light - hit).norm()
    diff = max(0, n.dot(to_light))
    ambient = 0.15
    r = min(255, int(closest.color[0] * (ambient + diff * 0.85)))
    g = min(255, int(closest.color[1] * (ambient + diff * 0.85)))
    b = min(255, int(closest.color[2] * (ambient + diff * 0.85)))
    return (r, g, b)

def to_ppm(pixels):
    h, w = len(pixels), len(pixels[0])
    data = f"P6\n{w} {h}\n255\n".encode()
    for row in pixels:
        for r,g,b in row:
            data += bytes([r,g,b])
    return data

if __name__ == "__main__":
    spheres = [Sphere(V(0,0,-3),1,(255,100,100)), Sphere(V(1.5,-0.5,-4),0.8,(100,100,255)),
               Sphere(V(0,-101,-3),100,(200,200,200))]
    light = V(2,3,0)
    pixels = render(160, 120, spheres, light)
    with open("scene.ppm","wb") as f: f.write(to_ppm(pixels))
    print("Wrote scene.ppm")
