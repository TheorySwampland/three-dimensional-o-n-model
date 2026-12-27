# 由物理网取得短直臂的下界

研究推导，待复核。取[开区与光面](light.md)的三、四分量真实网及同一物理实现，采用其中 L。还使用下列**原格至物理网**的输入，合记 R。

* 正距矩形的量子信息有[原单元的物理极限](../../../ising-to-o-n/work/xy-cft/cofinal/rectangle.md#结论)，成立[条带比较](../../../ising-to-o-n/work/xy-cft/guard/strip.md)，有界有限分片曲边区域与正距小盒的信息有[曲边连续性](../../../ising-to-o-n/work/xy-cft/cofinal/arc.md#结论)。允许有孔和非退化角。用完整物理网取有限输出。
* 任意格距列 $1/n$ 实现磁聚点 $P$ 时，角平均的有限直臂 $E_n(nu)$ 及条带缺额 $n i(2n)$ 有[有限直臂 (7)](../../../ising-to-o-n/work/xy-cft/selection/contact.md#同一磁聚点的有限臂)和[全部方向条带率 (5)](../../../ising-to-o-n/work/xy-cft/comparison/tilted.md#条带率由磁聚点决定)的极限 $e_P(u),z(P)=Z_P(2)$。$e_P$ 非负、递增、凹，$e_P(0)=0$，$0\le z\le C$。正的固定 $u$ 及移动半径下也按同一聚点取值。

以下得到对 $0<v\le1$ 的统一估计
$$
     \boxed{\quad q_v(P):=e_P(v)/v\ \ge\ z(P)-C v^\gamma,\qquad
                                    \gamma=\log_2(7/6). \quad}       \tag{1}
$$
并保留实际运动管，供取等时使用。这里并不要求上下两条臂共用一套磁场生成元。

## 三份物理输入

一、在半径 $R$ 的盘，记 $a=2R$，$e_R(u)=e_{S_{\log R}P}(u/R)$，$z_R=z(S_{\log R}P)/R$。真实盘代数 $\mathcal D_R$ 等于开补的对易子。确实[有余量对偶](../flat/rotation.md#整个圆盘外部与水平开集)将后者夹在开盘和每一份开增厚之间。对正距小盒取有限输出，R 令信息差趋零，故[一只开盒的严格性](../../../ising-to-o-n/work/xy-cft/cofinal/exact.md#一只开盒检验代数相等)适用。对同类曲边片亦然，包括平直有限带、截角和含帽的曲边。用[分离核性](rank.md#有限能量和信息)、[量子域生成与真空唯一](../flat/label.md#两种压缩)及[开区有限输出](light.md#开区里的有限矩阵)，取得[内矩阵及可分性](../../../ising-to-o-n/work/xy-cft/screening/matrix.md#结论)。其中真无穷性所用的非平凡磁输入由非零一次场和小开区真空循环提供。

二、取两翼运动的严格速度 $|b'|<1/R$，累积位移 $c=2\int b$。按[运动管图 (1)–(4)](../../../ising-to-o-n/work/xy-cft/armmotion/tube.md#移动前缘的图)，在光坐标 $(x,y,F)$ 上前沿的时空图满足
$$
              F_y-F_x^2/4=(1-R^2(b')^2)/(1+(R-y)b')^2>0 .
$$
[实际网的图传播及去缝](../flat/rotation.md#类空图和去缝)把拼接前后同一边界的整管认成同一份代数。两开臂和盘两两对易。水平末端可用精确对偶，非水平的字补成水平字再用补部包含。由[任意有限臂](../../../ising-to-o-n/work/xy-cft/armmotion/finite.md)，两臂在盘上的条件信息 $d(p,q)$ 为有限非负数，随续臂不减。该处只用正余量、开片内矩阵、两边各留一小肩和下段单轨有限费用。按[两种读法及链式](../../../ising-to-o-n/work/xy-cft/armmotion/tube.md#条件信息及原格直臂)，$d(p,q)+d(pq,r)=d(p,qr)+d(q,r)$。令 $C$ 在单字母为零，以 $d$ 作拼接差，便有全词的非负有限值。对于长度 $u,w$ 的两直臂，
$$
            d(\text{左},\text{右})\le e_R(u)+e_R(w)-e_R(u+w).
                                                                    \tag{2}
$$
该步先取平均以下的一次原格放置，保留相同有限输出，盘正项用紧内实现，负项由盘的精确对偶上盖，按[薄口的同图传递](light.md#直边开口)即可。只需这个方向。

三、轨道 $i=(g,k)$ 和 $i'\le i$ 用[单轨记号](../../../ising-to-o-n/work/xy-cft/screening/rail.md#剖面和结论)。以贴肩余量所许的宽 $\rho$、尺度 $s$ 退让，则
$$
         0\le N(i',i)\le
                 \frac C{s\rho}\int(g-g'+k'-k)\,dx .                \tag{3}
$$
所引退让估计将单侧剖面按小块横移，推进至直边薄片，费用即[直边 (1)](light.md#直边开口)。无界两端先取有限矩阵，在有界改动区有共同的正余量，故逐端支付。这一步独立于 $C$。再由[交叉增量](../../../ising-to-o-n/work/xy-cft/armmotion/balance.md)给有序可加性，与紧内极限相容。在平带 $i_0=(0,a)$，若上缘 $k_w$ 在除两头固定段以外高于 $a+D_*$，放弃的费用有
$$
                     N(w,i_0)\ge(z_R-\delta)L                     \tag{4}
$$
对充分大的 $D_*$ 和长度 $L$ 成立，$\delta>0$ 可先任取。这里使用[整份平带 (1)–(3)](../../../ising-to-o-n/work/xy-cft/screening/strip.md#同一列的率)。在高度 $D$、长 $D^2$ 的两对齐矩形上，R 给 $J_P(D,D^2,a)=z_R D^2+O_a(D)$。相反项通过物理推进使间隙变大，按[矩形与完整外部的分离](../flat/guard.md#上半壳及两次测量)上盖。平移长矩形前先固定一次有限输出，故费用的下界支付全部 $z_R$，不需要把有限矩形的一切物理因子识别为磁因子。

## 等末端和四步词

对水平词 $w$ 的实际轨道 $i_w$，取另一个共同退让 $u$，写
$$
       I(w)=N(u,i_w)-N(u,i_0),\qquad J=C-I .
$$
由有序可加性不读 $u$。按[有帽对偶](../../../ising-to-o-n/work/xy-cft/pulserow/capped.md)、[共同中段](../../../ising-to-o-n/work/xy-cft/pulserow/segment.md)、[同标架匹配](../../../ising-to-o-n/work/xy-cft/pulserow/matched.md)，同一末端的改动在与其它水平段拼接前后都能用同样的一对切口比较。该处所用平面端片的对偶是第一项，长轨光面开口只需[连续次二次剖面 (2)](light.md#直边开口)，因每个固定词在紧段外平直。补部公式取自同一纯真空和开区内矩阵。故[同步替换 (3)](../../../ising-to-o-n/work/xy-cft/pulserow/replace.md#同步替换)给两类所需的 $J$ 差不读其余水平字。

现在半径取一。按[严格速度脉冲](../../../ising-to-o-n/work/xy-cft/selection/pulse.md#所需的运动表)取长度 $h$、两肩各 $\epsilon h/4$，中段 $b'=\pm(1-\epsilon/(2-\epsilon))$ 的两字 $X,Y$，$D$ 表长 $4h$ 的直段。由 (2)，$C(D^m)\le m e_P(4h)$。与局部差及 (3) 合用，[固定横宽增长](../../../ising-to-o-n/work/xy-cft/armmotion/growth.md#水平词间的切口)使八段差为零。此处每一宽度 $G$ 均可取同一常数。

令 $P_0=XYYX,\ P_1=YXXY$，偶数 $n$ 取 $B_n=X^n Y^{2n} X^n$。由[周期配平](../../../ising-to-o-n/work/xy-cft/selection/pulse.md#从周期中取出短词)，
$$
           J(B_n^M)=J(D^{nM})+nM J(P_0).
$$
固定 $h,\epsilon,\delta$ 先令 $M\to\infty$，在长度 $T=4nh$ 的周期中按[分档退让](../../../ising-to-o-n/work/xy-cft/armmotion/period.md#在主体内逐档退让)使用 (3)、(4)，$I(B_n^M)/(4nhM)$ 上极限至多
$$
        -z(P)+\delta+C\sqrt\epsilon+
                  C_\delta(1+\log T)/(T\sqrt\epsilon).
$$
再令 $n\to\infty$，最后撤去 $\delta$，由 $C\ge0$ 得 $z(P)\le q_{4h}(P)+J(P_0)/(4h)+C\sqrt\epsilon$。由 (3) 两种四步词及其两两拼接的 $|I|$ 至多 $C h^2/\epsilon$，因为高度差 $O(h^2)$、长度 $O(h)$，可取宽度 $\asymp\epsilon h$。用三次续臂和 (2)，[短词 (6)](../../../ising-to-o-n/work/xy-cft/selection/pulse.md#只用两种四步词)给
$$
            J(P_0)/(4h)\le 6(q_{4h}-q_{8h})+C h/\epsilon.
$$
取 $\epsilon=h^{2/3}$，$D_v=[z-q_v]_+$ 满足 $D_{4h}\le(6/7)D_{8h}+C h^{1/3}$。因 $z$ 一致有界，迭代至固定正步得 (1)。沿任意原格列取磁极限，(1) 还给每个固定 $v$ 的全时间尾部在下极限意义下的同一下界，常数统一，开始位置可依赖 $v$。
