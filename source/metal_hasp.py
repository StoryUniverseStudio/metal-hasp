"""Builds the Metal hasp node group: a Metal hinge with a loop, made from a Metal bar, riveted to its swinging leaf. Imported by the other scripts."""
import bpy, math
LOOP_TURN = 0, 0, 0   # the bar's bow already hangs down


def build(hinge, bar, fastener):
    g = bpy.data.node_groups.new('Metal hasp', 'GeometryNodeTree'); g.is_modifier = True; I = g.interface; N = g.nodes.new; L = g.links.new
    I.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry'); I.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry')
    def S(p, n, t, d=None, lo=None, hi=None, sub=None, tip=''):
        s = I.new_socket(n, in_out='INPUT', socket_type='NodeSocket' + t, parent=p); s.description = tip
        if sub: s.subtype = sub
        if d is not None: s.default_value = d
        if lo is not None: s.min_value = lo
        if hi is not None: s.max_value = hi
        return s
    S(None, 'Open', 'Float', 0., 0, math.radians(255), 'ANGLE', '0 is closed. Lift it to swing the loop out of the lock')
    S(None, 'Corner', 'Float', math.pi / 2, math.pi / 2, math.pi, 'ANGLE', '90 folds over an edge, like a chest lid. 180 lies flat, like a door')
    p = I.new_panel('Size'); S(p, 'Width', 'Float', .033, .006, .4, 'DISTANCE'); S(p, 'Thickness', 'Float', .003, .0008, .03, 'DISTANCE'); S(p, 'Edge radius', 'Float', .0006, .0001, .01, 'DISTANCE'); S(p, 'Knuckles', 'Int', 3, 2, 25, tip='How many interlocking loops the pin passes through')
    ends = {}
    p = I.new_panel('Fixed leaf'); S(p, 'Fixed length', 'Float', .13, .02, 5, 'DISTANCE', 'From the middle of the pin to the end'); ends['Fixed end'] = S(p, 'Fixed end', 'Menu'); S(p, 'Holes', 'Int', 3, 0, 100, tip='Along the fixed leaf'); S(p, 'Tip length', 'Float', .03, .005, .5, 'DISTANCE', 'For pointed and leaf ends'); S(p, 'Hole size', 'Float', .005, .001, .05, 'DISTANCE', 'Diameter'); S(p, 'Hole margin', 'Float', .035, .002, .5, 'DISTANCE', 'From the end to the last hole')
    p = I.new_panel('Swinging leaf'); S(p, 'Swinging length', 'Float', .077, .02, 5, 'DISTANCE', 'From the middle of the pin to the end'); ends['Swinging end'] = S(p, 'Swinging end', 'Menu'); S(p, 'Taper', 'Float', .15, 0, .9, 'FACTOR', 'How much narrower it gets towards the end')
    p = I.new_panel('Loop'); S(p, 'Loop', 'Bool', True, tip='On the back, for a bolt to pass through'); S(p, 'Loop position', 'Float', .0592, .01, 5, 'DISTANCE', 'From the middle of the pin to the middle of the loop'); S(p, 'Loop length', 'Float', .014, .004, .5, 'DISTANCE', 'Between the middles of its two legs'); S(p, 'Loop depth', 'Float', .018, .004, .5, 'DISTANCE', 'From the back of the leaf to the far side of the loop'); S(p, 'Loop width', 'Float', .004, .001, .05, 'DISTANCE', 'Thickness of the bar it is made from')
    p = I.new_panel('Rivet'); S(p, 'Rivet', 'Bool', True, tip='On the front, over the loop. It is also what you lift the hasp by'); S(p, 'Rivet size', 'Float', .018, .003, .2, 'DISTANCE', 'Diameter')
    p = I.new_panel('Pin'); S(p, 'Pin width', 'Float', .005, .001, .05, 'DISTANCE')
    p = I.new_panel('Condition'); S(p, 'Seed', 'Int', 1, 0, 100000, tip='A different hasp for each number')
    cond = ('Unevenness', .5, 'Slightly wavy, from being forged by hand'), ('Hammer marks', .5, 'Shallow, overlapping dents'), ('Edge wear', .4, 'Rubbed, softened edges'), ('Pitting', .3, 'Small rust pits. Hero only')
    for n, d, tip in cond: S(p, n, 'Float', d, 0, 1, 'FACTOR', tip)
    p = I.new_panel('Materials'); S(p, 'Metal', 'Material')
    detail = S(None, 'Detail', 'Menu', tip='Hero for close-ups, Standard for a few metres away, Background for filling a scene')
    gi = N('NodeGroupInput').outputs
    def put(v, s):
        if isinstance(v, bpy.types.NodeSocket): L(v, s)
        else: s.default_value = v
    def m(op, *a):
        n = N('ShaderNodeMath'); n.operation = op
        for i, v in enumerate(a): put(v, n.inputs[i])
        return n.outputs[0]
    add, sub, mul = (lambda a, b, op=op: m(op, a, b) for op in ('ADD', 'SUBTRACT', 'MULTIPLY'))
    def xyz(*v):
        n = N('ShaderNodeCombineXYZ'); [put(q, n.inputs[i]) for i, q in enumerate(v)]; return n.outputs[0]
    LEVELS = 'Hero', 'Standard', 'Background'; which = N('GeometryNodeMenuSwitch'); which.data_type = 'INT'; which.enum_items.clear(); L(gi['Detail'], which.inputs[0])
    for i, q in enumerate(LEVELS): which.enum_items.new(q); which.inputs[q].default_value = i
    def level(target):   # every part has its own Detail menu, so read the choice once and pass it on by name
        n = N('GeometryNodeIndexSwitch'); n.data_type = 'MENU'; n.index_switch_items.new(); L(which.outputs[0], n.inputs[0]); L(n.outputs[0], target)
        for i, q in enumerate(LEVELS): n.inputs[i + 1].default_value = q
    def part(group, **k):
        n = N('GeometryNodeGroup'); n.node_tree = group
        for q in [c[0] for c in cond] + ['Metal']: L(gi[q], n.inputs[q])
        for q, v in k.items(): put(v, n.inputs[q.replace('_', ' ')])
        level(n.inputs['Detail']); return n
    def place(geo, move, turn):
        n = N('GeometryNodeTransform'); L(geo, n.inputs['Geometry']); put(move, n.inputs['Translation']); put(turn, n.inputs['Rotation']); return n.outputs[0]
    def wanted(socket, geo):
        n = N('GeometryNodeSwitch'); n.input_type = 'GEOMETRY'; L(gi[socket], n.inputs[0]); L(geo, n.inputs[2]); return n.outputs[0]
    outer = add(mul(gi['Pin width'], .535), gi['Thickness']); out = N('GeometryNodeJoinGeometry'); angle = add(gi['Corner'], gi['Open']); seed = mul(gi['Seed'], 4)
    n = part(hinge, Angle=angle, Length_1=gi['Fixed length'], Length_2=gi['Swinging length'], End_1=gi['Fixed end'], End_2=gi['Swinging end'], Taper_1=0., Taper_2=gi['Taper'], Holes_1=gi['Holes'], Holes_2=0, Seed=seed, **{q.replace(' ', '_'): gi[q] for q in ('Width', 'Thickness', 'Edge radius', 'Knuckles', 'Tip length', 'Hole size', 'Hole margin', 'Pin width')})
    L(n.outputs[0], out.inputs[0])
    # the loop and rivet are placed on the leaf while it lies flat, then turn with it
    both = N('GeometryNodeJoinGeometry'); sunk = mul(gi['Thickness'], .5); length = gi['Loop length']
    n = part(bar, Shape='Bow', Length=length, Height=add(gi['Loop depth'], sunk), Corner_radius=mul(length, .36), Bar_width=gi['Loop width'], End_1='Cut', End_2='Cut', Section='Round', Seed=add(seed, 1))
    L(wanted('Loop', place(n.outputs[0], xyz(gi['Loop position'], 0, add(mul(outer, -1), sunk)), LOOP_TURN)), both.inputs[0])
    n = part(fastener, Length=.004, Shaft_width=mul(gi['Rivet size'], .3), End_1='Rose', End_2='None', Size_1=gi['Rivet size'], Height_1=mul(gi['Rivet size'], .36), Seed=add(seed, 2))
    L(wanted('Rivet', place(n.outputs[0], xyz(gi['Loop position'], 0, sub(gi['Thickness'], outer)), (0, 0, 0))), both.inputs[0])
    L(place(both.outputs[0], (0, 0, 0), xyz(0, sub(math.pi, angle), 0)), out.inputs[0]); L(out.outputs[0], N('NodeGroupOutput').inputs[0])
    ends['Fixed end'].default_value = 'Leaf'; ends['Swinging end'].default_value = 'Rounded'; detail.default_value = 'Hero'; return g


def new(name, g, col, **k):
    o = bpy.data.objects.new(name, bpy.data.meshes.new(name)); col.objects.link(o); md = o.modifiers.new('Metal hasp', 'NODES'); md.node_group = g; setin(md, **k); return o


def setin(md, **k):
    ids = {s.name: s.identifier for s in md.node_group.interface.items_tree if s.item_type == 'SOCKET' and s.in_out == 'INPUT'}
    for n, v in k.items(): getattr(md.properties.inputs, ids[n.replace('_', ' ')]).value = v
