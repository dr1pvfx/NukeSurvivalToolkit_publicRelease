import nuke

def setRefFrame():
    n = nuke.thisGroup()
    n.begin()
    nuke.toNode("Switch1")['disable'].setValue(0)
    nuke.toNode("ScanlineRender1")['disable'].setValue(0)
    nuke.toNode("StabFrameHold")['first_frame'].setValue(n['refFrame'].value())

    if n['S'].value() == 1:
        n['Stabilize'].execute()
    # Changing reference frames must not clear the source camera's clip animation.
    n.end()
    ss=n['scene'].value()
    n.begin()

    nuke.toNode("NoOp1")['pick'].execute()
    n['refFrame'].setValue(nuke.frame())
    nuke.toNode("Switch")['which'].setValue(0)

    r=nuke.toNode("Perspective")
    r.setSelected(False)
    r.hideControlPanel()
    r['rotate'].setValue(0)
    r['translate'].setValue(0)
    r['scaling'].setValue(1)
    r['uniform_scale'].setValue(ss)
    n.end()
        
    if n['extraHelper'].value() in [0,1,2]:
        n['findZ'].clearFlag(1)
        n['happyGroup'].setFlag(1)
        n['goGroup'].setFlag(1)
    if n['extraHelper'].value() in [1,2,5]:
        n['Adjust'].execute()

def stabilize():
    node = nuke.thisGroup() 
    t = node['S']
    h = node['HighPass']

    if t.value() == 0:
       nuke.thisKnob().setLabel('<font color="Red"><b>Stabilized')
       t.setValue(1)
       nuke.toNode("StabFrameHold")['disable'].setValue(0)
       nuke.toNode("StabFrameHold")['first_frame'].setValue(node['refFrame'].value())
       nuke.toNode("StabRef")['first_frame'].setValue(node['refFrame'].value())
       nuke.toNode("StabSwitch")['disable'].setValue(0)
    else:
       nuke.thisKnob().setLabel('Stabilize')
       t.setValue(0)
       h.setValue(0)
       nuke.toNode("StabFrameHold")['disable'].setValue(1)
       nuke.toNode("StabSwitch")['disable'].setValue(1)

def consolidateAnimatedNodeTransforms():
    # This is based on Ivan B's consolidateNodeTransforms().
    # Added support for animated Axis/Camera nodes. Also, if it's
    # a Camera being concatenated, then projection settings get copied.
    # -Ean C 24/Feb/2011
    import math
    import nuke
    axisNode = nuke.toNode('Z_finder')
    m = nuke.math.Matrix4()

    nuke.toNode("Switch")['which'].setValue(1)
    n = nuke.toNode('Perspective')
    n['scaling'].setExpression('curve')
    n['rotate'].setExpression('curve')
    n['translate'].setExpression('curve')

    first_frame_v = nuke.root()['first_frame'].value()
    last_frame_v = nuke.root()['last_frame'].value()
    scale_anim = n['scaling'].animations()
    rotate_anim = n['rotate'].animations()
    translate_anim = n['translate'].animations()

    for i in range(int(first_frame_v), int(last_frame_v+1)):
        k = axisNode['world_matrix']
        k_time_aware = axisNode['world_matrix'].getValueAt(i)
        for y in range(k.height()):
            for x in range(k.width()):
                m[x+(y*k.width())] = k_time_aware[y + k.width()*x]
            transM =nuke.math.Matrix4(m)
            transM.translationOnly()
            rotM = nuke.math.Matrix4(m)
            rotM.rotationOnly()
            scaleM = nuke.math.Matrix4(m)
            scaleM.scaleOnly()
            scale = (scaleM.xAxis().x, scaleM.yAxis().y, scaleM.zAxis().z)
            rot = rotM.rotationsZXY()
            rotDegrees = ( math.degrees(rot[0]), math.degrees(rot[1]), math.degrees(rot[2]) )
            trans = (transM[12], transM[13], transM[14])

            for s in range(3):
                scale_anim[s].setKey(i, scale[s])
                rotate_anim[s].setKey(i, rotDegrees[s])
                translate_anim[s].setKey(i, trans[s])
    n['translate'].clearAnimated()
    n['rotate'].clearAnimated()
    n['scaling'].clearAnimated()
    n['uniform_scale'].setValue(nuke.toNode("Card1")['uniform_scale'].value())
    #nuke.show((n), True)
    n.setSelected(True)
    r=nuke.toNode("look_at_Axis")
    r.setSelected(False)
    r.hideControlPanel()            

def happy():
    consolidateAnimatedNodeTransforms()
    a=nuke.thisNode()
    if a['S'].value() == 1:
        a['Stabilize'].execute()

    n=a
    if n['extraHelper'].value() in [0,1,2,5]:
        n['findZ'].setFlag(1)
        n['happyGroup'].clearFlag(1)
        n['goGroup'].clearFlag(1)

def go():
    group = nuke.thisNode()
    if group.input(0) is None or group.input(1) is None:
        nuke.message("Connect footage and a camera before calculating the track.")
        return
    if group["extraHelper"].value() in (3, 4) and group.input(2) is None:
        nuke.message("Connect a Card or Axis to Extra.")
        return

    switch = group.node("Switch")["which"]
    previous = switch.toScript()
    temporary = []
    with nuke.root():
        try:
            _project(group, temporary)
        except Exception:
            switch.fromScript(previous)
            raise
        finally:
            # Only helpers made for this calculation belong to us.
            for helper in reversed(temporary):
                nuke.delete(helper)


def _project(a, temporary):
    C2Tgroup = a

    def helper(factory, **options):
        created = factory(**options)
        temporary.append(created)
        return created

    #check if camera has animation and if yes collect first and last frame of it
    with nuke.Root():
        try:
            n = a.input(1)
            topnode_name = nuke.tcl("full_name [topnode %s]" % n.fullName())
            topnode = nuke.toNode(topnode_name)
            n = topnode
            tr = n['translate'].getKeyList()
            first_frame_v = min(tr)
            last_frame_v = max(tr)
        except:
            first_frame_v = int(nuke.toNode('root')['first_frame'].value())
            last_frame_v = int(nuke.toNode('root')['last_frame'].value())


    mode = a['extraHelper'].value()
    source = a.input(2) if mode in (3, 4) else None
    panel = nuke.Panel("C2T")
    panel.addSingleLineInput("label:", source["label"].value() if mode == 3 else "")
    panel.addSingleLineInput("firstFrame:", str(int(first_frame_v)))
    panel.addSingleLineInput("lastFrame:", str(int(last_frame_v)))
    panel.addSingleLineInput("ref frame:", str(nuke.frame()))
    if not panel.show():
        return
    first = int(panel.value("firstFrame:"))
    last = int(panel.value("lastFrame:"))
    ref = int(panel.value("ref frame:"))
    if first > last:
        raise ValueError("First frame must not exceed last frame")
    if not first <= ref <= last:
        ref = first
    label = panel.value("label:")
    x, y = a.xpos(), a.ypos()
    with a:
        perspective = nuke.toNode("Perspective")
        nuke.toNode("Switch")['which'].setValue(1)

    n = helper(nuke.nodes.Card2)
    n.setXYpos(x, y + 100)
    if mode == 4:
        import math
        axisNode = source
        m = nuke.math.Matrix4()
        n['scaling'].setExpression('curve')
        n['rotate'].setExpression('curve')
        n['translate'].setExpression('curve')
        n['name'].setValue("consolidate of "+axisNode.name())
        n['xpos'].setValue(int(x))
        n['ypos'].setValue(int(y+50))
        scale_anim = n['scaling'].animations()
        rotate_anim = n['rotate'].animations()
        translate_anim = n['translate'].animations()
        
        for i in range(first, last + 1):
            k = axisNode['world_matrix']
            k_time_aware = axisNode['world_matrix'].getValueAt(i)
            for y in range(k.height()):
                for x in range(k.width()):
                    m[x+(y*k.width())] = k_time_aware[y + k.width()*x]
        
            transM =nuke.math.Matrix4(m)
            transM.translationOnly()
            rotM = nuke.math.Matrix4(m)
            rotM.rotationOnly()
            scaleM = nuke.math.Matrix4(m)
            scaleM.scaleOnly()
            scale = (scaleM.xAxis().x, scaleM.yAxis().y, scaleM.zAxis().z)
            rot = rotM.rotationsZXY()
            rotDegrees = ( math.degrees(rot[0]), math.degrees(rot[1]), math.degrees(rot[2]) )
            trans = (transM[12], transM[13], transM[14])
            for s in range(3):
                scale_anim[s].setKey(i, scale[s])
                rotate_anim[s].setKey(i, rotDegrees[s])
                translate_anim[s].setKey(i, trans[s])
    else:
        # Keep the connected Card intact, even when Card output is disabled.
        original = source if mode == 3 else perspective
        for key in ('translate', 'rotate', 'scaling', 'uniform_scale'):
            if mode == 3:
                n[key].fromScript(original[key].toScript())
            else:
                n[key].setValue(original[key].value())

    with nuke.root():
        def C2T(card, first, last, ref, label):
            cam = nuke.toNode(nuke.tcl("full_name [topnode %s]" % C2Tgroup.input(1).fullName()))
            footage = C2Tgroup.input(0)
            bg = helper(nuke.nodes.Constant, postage_stamp=False)
            bg['format'].setValue(footage.format())
            rootAspect = nuke.root()['format'].value().pixelAspect()
            x, y = card.xpos(), card.ypos()
            bg.setXYpos(x, y + 50)

            # create master axis and corner slaves
            
            aM = helper(nuke.nodes.Axis2, name = 'aM', xform_order = 3, xpos = x, ypos = y+50)
            uscale = card['uniform_scale'].value()
            scalex = card['scaling'].value(0)
            scaley = card['scaling'].value(1)
            
            if card['translate'].isAnimated() is True:
                aM['translate'].copyAnimations(card['translate'].animations())
            else:
                aM['translate'].setValue(card['translate'].value())
            
            if card['rotate'].isAnimated() is True:
                aM['rotate'].copyAnimations(card['rotate'].animations())
            else:
                aM['rotate'].setValue(card['rotate'].value())
                
                
            # slaves
            a1 = helper(nuke.nodes.Axis2, name = 'a1', xform_order = 1, xpos = x, ypos = y+50)
            a2 = helper(nuke.nodes.Axis2, name = 'a2', xform_order = 1, xpos = x, ypos = y+50)
            a3 = helper(nuke.nodes.Axis2, name = 'a3', xform_order = 1, xpos = x, ypos = y+50)
            a4 = helper(nuke.nodes.Axis2, name = 'a4', xform_order = 1, xpos = x, ypos = y+50)
            
            a1['translate'].setValue([-0.5*uscale*scalex,rootAspect*-0.5*uscale*scaley,0])
            a2['translate'].setValue([0.5*uscale*scalex,rootAspect*-0.5*uscale*scaley,0])
            a3['translate'].setValue([0.5*uscale*scalex,rootAspect*0.5*uscale*scaley,0])
            a4['translate'].setValue([-0.5*uscale*scalex,rootAspect*0.5*uscale*scaley,0])
            
            aL = [a1,a2,a3,a4]
            
            for a in aL:
                a.setInput(0,aM)

            # reconcile
            r1 = helper(nuke.nodes.Reconcile3D, name = 'r1', xpos = x, ypos = y+50)
            r2 = helper(nuke.nodes.Reconcile3D, name = 'r2', xpos = x, ypos = y+50)
            r3 = helper(nuke.nodes.Reconcile3D, name = 'r3', xpos = x, ypos = y+50)
            r4 = helper(nuke.nodes.Reconcile3D, name = 'r4', xpos = x, ypos = y+50)
            
            rL = [r1,r2,r3,r4]
            
            for r in rL:
                r.setInput(2,aL[rL.index(r)])
                r.setInput(1,cam)
                r.setInput(0,bg)
                
            # Execute the actual nodes even if r1...r4 were already in use.
            for reconcile in rL:
                nuke.execute(reconcile, first, last)

            problem = 0


            import math
            timeline = ["beginning","end"]#######looping to fix stuff before and after ref frame
            for side in timeline:##########################################################################################################: Fixing the curve###############################
                if side == "beginning":
                    firstT = first
                    lastT = ref
                if side == "end":
                    firstT = ref
                    lastT = last

                for one in rL:########fixing stuff
                    curveXUp = 0
                    curveXDown = 0
                    curveYUp = 0
                    curveYDown = 0
                    fuckedFrames = []
                    k = one["output"]
                    valsx = [];valSortx =[]
                    valsy = [];valSorty =[]
                    for i in range(firstT,lastT+1):
                        valsx.append(k.valueAt(i,0))
                        valSortx.append(k.valueAt(i,0))
                        valsy.append(k.valueAt(i,1))
                        valSorty.append(k.valueAt(i,1))
                    valSortx.sort()
                    valSorty.sort()
                    minX = valSortx[0]
                    maxX = valSortx[-1]
                    minY = valSorty[0]
                    maxY = valSorty[-1]
                    if math.fabs(valsx.index(maxX)-valsx.index(minX)) == 1:
                        problem = 1
            if problem == 1:
                if nuke.ask("Perspective problem detected! would you like to fix it? \n your card did pass the Camera center, this causes the track to break, i will try to fix the problem. if my fix will not succeed you should use a bit smaller card so corners of the card will not cross the camera so fast."):
                    problem = 0
                    import math
                    timeline = ["beginning","end"]#######looping to fix stuff before and after ref frame
                    lastB = last
                    firstB = first
                    for side in timeline:##########################################################################################################: Fixing the curve###############################
                        if side == "beginning":
                            last = ref
                        if side == "end":
                            first = ref
                            last = lastB

                        for one in rL:########fixing stuff
                            curveXUp = 0
                            curveXDown = 0
                            curveYUp = 0
                            curveYDown = 0
                            fuckedFrames = []
                            k = one["output"]
                            valsx = [];valSortx =[]
                            valsy = [];valSorty =[]
                            for i in range(first,last+1):
                                valsx.append(k.valueAt(i,0))
                                valSortx.append(k.valueAt(i,0))
                                valsy.append(k.valueAt(i,1))
                                valSorty.append(k.valueAt(i,1))
                            valSortx.sort()
                            valSorty.sort()
                            minX = valSortx[0]
                            maxX = valSortx[-1]
                            minY = valSorty[0]
                            maxY = valSorty[-1]
                            if math.fabs(valsx.index(maxX)-valsx.index(minX)) == 1:
                                problem = 1
                                if valsx.index(maxX)-valsx.index(minX) < 0:    ###############checking if the curve going up or down
                                    curveXUp = 1
                                else:
                                    curveXDown = 1
                                if valsy.index(maxY)-valsy.index(minY) < 0:    ###############checking if the curve going up or down
                                    curveYUp = 1
                                else:
                                    curveYDown = 1
                                if valsx.index(maxX)+first > ref:                                  ##### kill tail X
                                    if curveXDown == 1: ##### curve X is going down####################################################################################FIXEDforEnd
                                        lastGoodX= k.valueAt(valsx.index(minX)+first,0)
                                        prelastGoodX= k.valueAt(valsx.index(minX)+first-1,0)
                                        diffX= abs(lastGoodX) - abs(prelastGoodX)
                                        offsetX = abs(lastGoodX)+maxX+diffX*2
                                        for i in range(valsx.index(maxX)+first,last+1):
                                            val = k.valueAt(i)[0]
                                            k.setValueAt(val-offsetX,i,0)
                                    if curveXUp == 1: ##### curve X is going up####################################################################################FIXEDforEnd
                                        lastGoodX = k.valueAt(valsx.index(maxX)+first,0) 
                                        prelastGoodX= k.valueAt(valsx.index(maxX)+first-1,0) 
                                        diffX= abs(lastGoodX)- abs(prelastGoodX)
                                        offsetX= maxX+abs(minX)+diffX*2
                                        for i in range(valsx.index(minX)+first,last+1):
                                            val = k.valueAt(i)[0]
                                            k.setValueAt(val+offsetX,i,0)
                                if valsy.index(maxY)+first > ref:                                  ##### kill tail Y
                                    if curveYDown == 1: ##### curve Y is going down#####################################################################################FIXEDforEnd
                                        lastGoodY= k.valueAt(valsy.index(minY)+first,1)
                                        prelastGoodY= k.valueAt(valsy.index(minY)+first-1,1)
                                        diffY= abs(lastGoodY) - abs(prelastGoodY) 
                                        offsetY = abs(lastGoodY)+maxY+diffY*2
                                        for i in range(valsy.index(maxY)+first,last+1):
                                            val = k.valueAt(i)[1]
                                            k.setValueAt(val-offsetY,i,1)
                                    if curveYUp == 1: ##### curve Y is going up####################################################################################FIXEDforEnd
                                        lastGoodY = k.valueAt(valsy.index(maxY)+first,1) 
                                        prelastGoodY= k.valueAt(valsy.index(maxY)+first-1,1) 
                                        diffY=abs(lastGoodY) - abs(prelastGoodY) 
                                        offsetY= maxY+abs(minY)+diffY*2
                                        for i in range(valsy.index(minY)+first,last+1):
                                            val = k.valueAt(i)[1]
                                            k.setValueAt(val+offsetY,i,1)
                                if valsx.index(maxX)+first < ref:                                  ##### kill head X-------------------------------------------------------------------------------------
                                    if curveXDown == 1: ##### curve X is going down#####################################################################################FIXEDforBeginning
                                        firstGoodX= k.valueAt(valsx.index(maxX)+first,0)
                                        prefirstGoodX= k.valueAt(valsx.index(maxX)+first+1,0)
                                        diffX= abs(firstGoodX) - abs(prefirstGoodX) 
                                        offsetX = abs(firstGoodX)+abs(minX)+diffX*2
                                        for i in range(first,valsx.index(maxX)+first):
                                            val = k.valueAt(i)[0]
                                            k.setValueAt(val+offsetX,i,0)
                                    if curveXUp == 1: ##### curve X is going up#####################################################################################FIXEDforBeginning
                                        firstGoodX = k.valueAt(valsx.index(minX)+first,0) 
                                        prefirstGoodX= k.valueAt(valsx.index(minX)+first+1,0) 
                                        diffX= abs(firstGoodX) - abs(prefirstGoodX) 
                                        offsetX= abs(firstGoodX)+maxX+diffX*2
                                        for i in range(first,valsx.index(minX)+first):
                                            val = k.valueAt(i)[0]
                                            k.setValueAt(val-offsetX,i,0)
                                if valsy.index(maxY)+first < ref:                                  ##### kill head Y
                                    if curveYDown == 1: ##### curve Y is going down#####################################################################################FIXEDforBeginning
                                        firstGoodY = k.valueAt(valsy.index(maxY)+first,1)
                                        prefirstGoodY =  k.valueAt(valsy.index(maxY)+first+1,1)
                                        diffY =  abs(firstGoodY) - abs(prefirstGoodY)
                                        offsetY =  abs(firstGoodY)+abs(minY)+diffY*2
                                        for i in range(first,valsy.index(maxY)+first):
                                            val = k.valueAt(i)[1]
                                            k.setValueAt(val+offsetY,i,1)
                                    if curveYUp == 1: ##### curve Y is going up#####################################################################################FIXEDforBeginning
                                        firstGoodY = k.valueAt(valsy.index(minY)+first,1)
                                        prefirstGoodY = k.valueAt(valsy.index(minY)+first+1,1)
                                        diffY = abs(firstGoodY) - abs(prefirstGoodY)
                                        offsetY = abs(firstGoodY)+maxY+diffY*2
                                        for i in range(first,valsy.index(minY)+first):
                                            val = k.valueAt(i)[1]
                                            k.setValueAt(val-offsetY,i,1)

                    last = lastB
                    first = firstB
                else:
                    pass




            # corner pin normal or NST_CProject
            try :
                cp = helper(nuke.nodes.NST_CProject, xpos = x+110, ypos = y)
                cp['camera'].setValue(cam.name())
                cp['translate'].setValue(card['translate'].value())
                cp['rotation'].setValue(card['rotate'].value())
                cp['element'].setValue(label)
                cp.setName("CP_"+label)
                cp['refFrame'].setValue(ref)
            except:
                cp = helper(nuke.nodes.CornerPin2D, label = label +' ('+str(ref)+')', xpos = x+110, ypos = y)
            cp['to1'].copyAnimations(r1['output'].animations())
            cp['to2'].copyAnimations(r2['output'].animations())
            cp['to3'].copyAnimations(r3['output'].animations())
            cp['to4'].copyAnimations(r4['output'].animations())
            cp['from1'].setValue(r1['output'].getValueAt(ref))
            cp['from2'].setValue(r2['output'].getValueAt(ref))
            cp['from3'].setValue(r3['output'].getValueAt(ref))
            cp['from4'].setValue(r4['output'].getValueAt(ref))

            #transform normal or NST_TProject
            try:
                tr = helper(nuke.nodes.NST_TProject, xpos = x+330, ypos = y)
                tr.setName("TP_"+label)
                tr['translate'].setAnimated() 
            except:
                tr = helper(nuke.nodes.Transform, label = label+' transform ('+str(ref)+')',xpos = x+330, ypos = y)
                tr['translate'].setAnimated()


            # corner pin matrix & roto & transform  
            if C2Tgroup["Matrix"].value() == True or C2Tgroup["Roto"].value() == True or C2Tgroup["Transform"].value() == True:
                cpm = helper(nuke.nodes.CornerPin2D, label = label+' matrix ('+str(ref)+')', xpos = x+440, ypos = y)
                cpm['transform_matrix'].setAnimated()



                roto = helper(nuke.nodes.Roto, xpos = x+220, ypos = y)
                roto.setName(roto['name'].value().replace('Roto','R')+"_"+label)
                roto_transform = roto['curves'].rootLayer.getTransform() # transform of root layer in roto
                if nuke.GUI:
                    nuke.show(roto)

                projectionMatrixTo = nuke.math.Matrix4()
                projectionMatrixFrom = nuke.math.Matrix4()
                frame = first
                while frame<last+1:

                    to1x = cp['to1'].valueAt(frame)[0]
                    to1y = cp['to1'].valueAt(frame)[1]
                    to2x = cp['to2'].valueAt(frame)[0]
                    to2y = cp['to2'].valueAt(frame)[1]
                    to3x = cp['to3'].valueAt(frame)[0]
                    to3y = cp['to3'].valueAt(frame)[1]
                    to4x = cp['to4'].valueAt(frame)[0]
                    to4y = cp['to4'].valueAt(frame)[1]

                    from1x = cp['from1'].valueAt(frame)[0]
                    from1y = cp['from1'].valueAt(frame)[1]
                    from2x = cp['from2'].valueAt(frame)[0]
                    from2y = cp['from2'].valueAt(frame)[1]
                    from3x = cp['from3'].valueAt(frame)[0]
                    from3y = cp['from3'].valueAt(frame)[1]
                    from4x = cp['from4'].valueAt(frame)[0]
                    from4y = cp['from4'].valueAt(frame)[1]
                
                    projectionMatrixTo.mapUnitSquareToQuad(to1x,to1y,to2x,to2y,to3x,to3y,to4x,to4y)
                    projectionMatrixFrom.mapUnitSquareToQuad(from1x,from1y,from2x,from2y,from3x,from3y,from4x,from4y)
                    theCornerpinAsMatrix = projectionMatrixTo*projectionMatrixFrom.inverse()
                    theCornerpinAsMatrix.transpose()

                    
                    for i in range(0,16):
                        if C2Tgroup["Matrix"].value() == True:
                            cpm['transform_matrix'].setValueAt(theCornerpinAsMatrix[i],frame,i)
                        if C2Tgroup["Roto"].value() == True:
                            if C2Tgroup["Matrix"].value() == False:
                                cpm['transform_matrix'].setValueAt(theCornerpinAsMatrix[i],frame,i) 
                            roto_transform.getExtraMatrixAnimCurve(0,i).addKey(frame,cpm['transform_matrix'].getValueAt(frame,i))  

                    if C2Tgroup["Transform"].value() == True:
                        tr['translate'].setValueAt((to1x+to2x+to3x+to4x)/4-bg.width()/2,frame,0)
                        tr['translate'].setValueAt((to1y+to2y+to3y+to4y)/4-bg.height()/2,frame,1)
                        tr['center'].setValue([bg.width()/2,bg.height()/2])


                

                    frame = frame + 1
                roto['curves'].changed()
                if C2Tgroup["Matrix"].value():
                    temporary.remove(cpm)
                if C2Tgroup["Roto"].value():
                    temporary.remove(roto)
            if C2Tgroup["Transform"].value():
                temporary.remove(tr)
            if C2Tgroup["CornerPin"].value():
                temporary.remove(cp)
            if C2Tgroup["Card_1"].value():
                card["label"].setValue(label)
                temporary.remove(card)

        C2T(n, first, last, ref, label)
        if a['S'].value() == 1:
            a['Stabilize'].execute()


def objectOnly():
    a=nuke.thisGroup()

    t = a['translate'].value()
    r = a['rotate'].value()
    s = a['scaling'].value()
    u = a['uniform_scale'].value()
    a.end()
    panel = nuke.Panel("object")
    panel.addSingleLineInput("Object Name:","")
    panel.addEnumerationPulldown("objects:", "Card Axis Cube Sphere Cylinder Light TransformGeo Camera")

    if panel.show(): 
        ob = panel.value("objects:")
        name = panel.value("Object Name:")
        obj = nuke.createNode(ob)
        x = a['xpos'].value()
        y = a['ypos'].value()
        obj.setInput(0,None)
        obj['xpos'].setValue(int(x))
        obj['ypos'].setValue(int(y+100))
        obj['translate'].setValue(t)
        obj['rotate'].setValue(r)
        obj['scaling'].setValue(s)
        obj['uniform_scale'].setValue(u)
        obj.setName(name)
