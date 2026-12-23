"""VectorTracker v1.1 by Jorrit Schulte. NST Python 3 callbacks."""
import re

import nuke


def allScriptNodes():
    return nuke.allNodes(group=nuke.root(), recurseGroups=True)


def track_range(text):
    """Parse signed frame endpoints without splitting a minus sign."""
    match = re.fullmatch(r"\s*(-?\d+)\s*(?:-\s*(-?\d+))?\s*", text)
    if not match:
        nuke.critical("Invalid frame range")
        return
    first, last = match.groups()
    J_VTT_Track(int(first), int(last or first))


def J_VTT_Track(first, last, pb = True):
    node = nuke.thisNode()
    vectors = node.input(1)

    #bool to check track direction
    forward = last > first

    #get number of frames
    totalFrames = int(max(first, last) - min(first, last))

    #check vector type
    if vectors is not None:
        layers = {channel.partition('.')[0] for channel in vectors.channels()}
    else:
        layers = []

    if 'smartvector' in layers:
        if forward:
            u = 'smartvector.fn1vp0_u'
            v = 'smartvector.fn1vp0_v'
        else:
            u = 'smartvector.fp1vp0_u'
            v = 'smartvector.fp1vp0_v'
        run = True
    elif 'forward' in layers and forward:
        u = 'forward.u'
        v = 'forward.v'
        run = True
    elif 'backward' in layers and not forward:
        u = 'backward.u'
        v = 'backward.v'
        run = True
    else:
        run = False

    #check if there are vectors
    if run:
        #collect existing trackers
        trackers = [i.name() for i in node.allKnobs() if i.Class() == 'XY_Knob' and 'tracker' in i.name()]
        #remove inactive trackers
        trackers = [i for i in trackers if node['enable_' + i].value()]

        #lists where tracker position data get stored
        xpos = []
        ypos = []
        xsize = []
        ysize = []
        for tracker in trackers:
            #Append initial positions
            trackerVal = node[tracker].valueAt(first)
            xpos.append(trackerVal[0])
            ypos.append(trackerVal[1])
            #append sample area sizes
            xsize.append(node['sampleArea_'+tracker].value(0))
            ysize.append(node['sampleArea_'+tracker].value(1))

            #make tracker knobs keyable
            node[tracker].setAnimated()

        #set frame list
        if forward:
            rangeList = range(first, last+1)
        else:
            rangeList = reversed(range(last, first+1))

        #set up pogress window
        if pb:
            task = nuke.ProgressTask("VectorTracker")
            count = 0

        #cycle through frames
        for frame in rangeList:

            #stop tracking if process is cancelled
            if pb:
                if task.isCancelled():
                    break

            #update process window
            if frame != last and pb:
                count += 1
                task.setMessage("sampling frame " + str(frame) + ' (frame ' + str(count) +' of ' + str(totalFrames) + ')')
                task.setProgress(count * 100 // totalFrames)

            #execute for each tracker
            for i, tracker in enumerate(trackers):
                #get current position from list
                curx = xpos[i]
                cury = ypos[i]

                #set keyframe
                node[tracker].animations()[0].setKey(frame, curx)
                node[tracker].animations()[1].setKey(frame, cury)

                if frame != last:
                    #sample vectors
                    x = vectors.sample(u, curx+.5, cury+.5, xsize[i],ysize[i], frame)
                    y = vectors.sample(v, curx+.5, cury+.5, xsize[i],ysize[i], frame)

                    #set new position
                    xpos[i] = curx + x
                    ypos[i] = cury + y

            #jump to frame
            nuke.frame(frame)
        if pb:
            del task
    #message when there is no vector data
    else:
        nuke.message('No vectors found!')

def J_VTT_AddTracker():
    node = nuke.thisNode()

    trackerCount = int(node['count'].value() + 1)
    node['count'].setValue(trackerCount)

    name = 'tracker' + str(trackerCount)

    #enable knob
    enableKnob = nuke.Boolean_Knob('enable_' + name, '')
    enableKnob.setValue(True)
    enableKnob.setFlag(nuke.STARTLINE)
    enableKnob.setTooltip('Enable this tracker for tracking')
    node.addKnob( enableKnob )

    #position knob
    posKnob = nuke.XY_Knob(name, name)
    posKnob.clearFlag(nuke.STARTLINE)
    node.addKnob( posKnob )

    #area size knob
    areaKnob = nuke.WH_Knob('sampleArea_' + name, 'area')
    areaKnob.setValue(1)
    areaKnob.setRange(1,50)
    areaKnob.clearFlag(nuke.STARTLINE)
    areaKnob.clearFlag(0x00000004) #clear LOG_SLIDER flag
    areaKnob.setFlag(0x00000010) #set FORCE_RANGE flag
    areaKnob.setTooltip('Size of the area that will get sampled in the vector channels')
    node.addKnob( areaKnob )

    #remove knob
    removeKnob = nuke.PyScript_Knob('remove_' + name, '@ColorMult', "node = nuke.thisNode()\nname = '" + name + "'\n\nknobs = ['', 'sampleArea_', 'enable_', 'remove_' ]\n\nfor i in knobs:\n    try:\n        node.removeKnob(node.knobs()[i + name])\n    except:\n        pass")
    removeKnob.setTooltip('Remove this tracker')
    node.addKnob( removeKnob )

def J_VTT_Export():
    node = nuke.thisNode()

    #deselect nodes
    an = allScriptNodes()
    selnodes = [i for i in an if i['selected'].value()]
    for snode in selnodes:
        snode['selected'].setValue(False)
    #select VectorTracker node
    node['selected'].setValue(True)

    #find group name if node is in group
    fnn = node.fullName().split('.')
    groupName = 'root.'
    for i in range(len(fnn)-1):
        groupName += fnn[i] + '.'
    #get parent
    if groupName != 'root.':
        parent = nuke.toNode(groupName[:-1])
    else:
        parent = nuke.root()

    #create node in parent root
    with parent:
        #create tracker node
        trackerNode = nuke.nodes.Tracker4()
        trackerNode['xpos'].setValue(node['xpos'].value()+100)
        trackerNode['ypos'].setValue(node['ypos'].value()+50)

        #define tracks container knob
        container = trackerNode['tracks']

        #collect existing trackers
        trackers = [i.name() for i in node.allKnobs() if i.Class() == 'XY_Knob' and 'tracker' in i.name()]

        # The add_track button is a GUI action and does nothing in terminal Nuke.
        # Use the empty Tracker4 table's actual column definitions. Never call
        # setAnimated on the table (Nuke 17.1v2 can crash on an empty row).
        header = container.toScript()
        prefix, count = re.subn(r"^\{\s*1\s+31\s+0\s*\}", "{ 1 31 %d }" % len(trackers), header)
        prefix, body = re.subn(r"\{\s*\}\s*$", "", prefix)
        if count != 1 or body != 1:
            nuke.delete(trackerNode)
            raise RuntimeError("Unexpected Tracker4 table format")
        rows = []
        for i, tracker in enumerate(trackers):
            position = node[tracker]
            coords = []
            for axis in (0, 1):
                animation = position.animation(axis)
                keys = animation.keys() if animation is not None else []
                if position.hasExpression(axis) or keys:
                    if position.hasExpression(axis):
                        times = range(nuke.root().firstFrame(), nuke.root().lastFrame() + 1)
                    else:
                        times = (key.x for key in keys)
                    data = " ".join(f"x{t!r} {position.valueAt(t, axis)!r}" for t in times)
                    coords.append("{curve " + data + "}")
                else:
                    coords.append("{%r}" % position.value(axis))
            # Offsets, TRS switches, error, pattern/search boxes, key flags.
            values = ("{0} {0} 0 0 0 {0} 1 0 -32 -32 32 32 -22 -22 22 22 "
                      + " ".join(["{0}"] * 11))
            rows.append('{ {1} "track %d" %s %s }' % (i + 1, " ".join(coords), values))
        if rows:
            container.fromScript(prefix + "{\n" + "\n".join(rows) + "\n}")
        if nuke.GUI:
            trackerNode.showControlPanel()

        #reselect nodes
        trackerNode['selected'].setValue(False)
        for snode in selnodes:
            snode['selected'].setValue(True)
        #deselect VectorTracker node
        if node not in selnodes:
            node['selected'].setValue(False)

