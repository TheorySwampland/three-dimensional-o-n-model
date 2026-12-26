# 每一对有肩轨道的带帽区域对偶

**研究推导，待复核。** 对[物理两轨](seam.md#几何与三个等式)的全部 $a>0,L\ge0$ 和有肩、严格分离的有界 Lipschitz 剖面 $i=(g,k)$，有
$$
             \boxed{\qquad
           D_i' = U_g\vee V_k\vee Z .
                   \qquad}                                          \tag{1}
$$
这里 $D_i=\mathcal F(\mathcal D_i)$ 是带帽开区域的代数，$U_g,V_k$ 为两外部，$Z$ 为时间零的固定尾部。该式在同一份三维自由 XY 磁聚点及超滤的物理空间上成立。不必删去例外半径或指定字长，只使用[全平面曲边的精确对偶](../cofinal/exact.md)、[带帽重接](seam.md)、[单侧有限信息](../screening/rail.md)及[一次平台抬升](plateau.md)。这给出 [Ising 物理行的 CappedAll](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/Pulse/Variation/Physical.lean#L86)。

## 平直起点

若 $g=0,k=a$，取时间零面开片
$$
          S=\{(x,z):\operatorname{dist}_2((x,z),
                           [0,L]\times\{a/2\})<a/2\}.
$$
则 $\mathcal D_i=\operatorname{dev}S$。事实上通道就是整条 $0<z<a$ 带的发展，带中另须避开闭尾，即要求整只时间零影盘在 $S$ 开内部。若 $L=0$ 也是同一说法。由[曲边区域的精确对偶 (2)](../cofinal/exact.md#所有边界位置的对偶)，
$$
         D_i'=\mathcal R(\overline S^{\,c})
                    =U_0\vee V_a\vee Z ,
$$
最后一步只须从开外部移去 $z=0,a$ 两条直缝，然后按三个开部分取并。边界由两段圆弧及两直线组成，接合处为 $C^{1,1}$，符合所引条件。

## 单侧后退

固定下轨，若 $g_1\le g$，有 $D_i\subset D_{i_1}$，$U_{g_1}\subset U_g$，$i_1=(g_1,k)$。置 $Y=V_k\vee Z$。两次[轨道重接 (1)](seam.md#几何与三个等式)给
$$
             d_Y(D_i)=U_g,\qquad
             d_Y(D_{i_1})=U_{g_1},
                      \qquad d_Y(A)=(A\vee Y)' .
$$
两端有肩，改动支撑紧含 $(0,L)$，故由[单侧轨道费用 (1)](../screening/rail.md#剖面和结论)有 $c(U_{g_1},U_g;Y)<\infty$。若 (1) 对 $i$ 成立，则 $d_Y^2(D_i)=D_i$。应用[有限费用传递 (5)](complement.md#有限费用传递相对闭性)，得到 $d_Y^2(D_{i_1})=D_{i_1}$，即 (1) 对 $i_1$ 成立。这里 $Y$ 含非空的尾片，$D_i$ 也有非空开内区。例如取 $x=0$、$q=v>0$ 充分小，所在时间零点在 $S$ 中，上轨内侧由肩部和远处平方项保证，下轨内侧由间隙保证。故所用循环性成立。交换上下轨给出 $k$ 增大时的同一结论。

## 有限次抬升

在变量 $u=g,w=a-k$ 中，任一变量下降是上一节的后退，任一变量在所属平台上升一小步用[一次平台抬升 (1)](plateau.md)或其反射。设目标间隙下界为 $\Delta>0$，
$$
              a-u(x)-w(y)+(x-y)^2/a\ge\Delta .
$$
取 $\beta>0$，使 $1026\beta\le\Delta$。以下每个中间变量都不超过其目标加 $\beta$，故全程间隙至少 $1024\beta$。给出达到任一单变量目标 $f=u,w$ 的具体步骤，参照 [Ising 的平台分层](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Geometry/Pulse/LayerPath.lean#L16)。

选择 Lipschitz 截断 $0\le\chi\le1$，紧支于 $(0,L)$，在 $\operatorname{supp}f$ 的邻域等于一。零目标无需移动。定义
$$
 \begin{aligned}
       r&=\min(0,f+\beta),& m&=f+\beta(\chi-1/2),\\
       h_j&=\min\{\beta,\,2(m-j\beta)_+\},&
       f_n&=r+\sum_{j=0}^{n-1}h_j .
 \end{aligned}
$$
先把两个变量从零分别降到各自的 $r$。这两步也满足上述间隙要求，两个还未下降的零变量若超出目标加 $\beta$，仍可直接用平直起点的间隙 $a\ge\Delta$。其后先对上轨、再对下轨按 $f_n\to f_{n+1}$ 抬升。

每个 $h_n$ 的闭支撑在 $\{m\ge n\beta\}\Subset(0,L)$，此集合的一个邻域内有 $r=0$ 且所有先前的 $h_j=\beta$。故 $f_n=n\beta$ 在该邻域内，满足平台条件。$m<0$ 时 $f_n=r\le f+\beta$。$m\ge0$ 时 $r=0$，各项中只有至多一项介于零和 $\beta$ 之间，已经填满的项总长加该项至多是 $m+\beta/2\le f+\beta$。当 $n\beta>\sup m$ 时，$f_n\ge f$，因为 $f>0$ 处 $m=f+\beta/2$ 且全部已加项之和至少是 $m$；$f\le0$ 处仅 $r$ 已不小于 $f$。全程都是有肩 Lipschitz 轨道。最后分别后退到两个目标。有限次使用前两节和平台抬升即得 (1)。

按[有界光面切口的平移](profile.md#任意背景上的平移)及[物理协变性](../armmotion/boost.md)，(1) 可在任意共同 Poincaré 标架内读取。对中间带帽区域是否为真运动词的轨迹没有要求。两个尾帽在本次比较中固定不动。
