# 一张图上的运动臂、整管与盘外拼接

**研究推导，待复核。** 取三维最近邻自由 XY 的 $\beta_\chi$，任意方差单位磁聚点和同列自由超滤。在[物理网](boost.md) $\mathcal F$ 上工作。把 [Ising 运动管](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Geometry/Pulse/Arm.lean#L37)的前缘铺成一张整图。只需一个二阶矩阵的正性，便可同时处理拼接时的截面、边界及平直臂。盘外还需补两条光面上的有限曲线，采用[单帐篷回收](../pulserow/seam.md#一张图补出有限光边)。不要求 W 或磁空间等于物理空间。

## 移动前缘的图

半径 $R>0$，直径 $a=2R$。采用[光坐标](balance.md#四个端点) $(q,x,v)=(z-t,x,z+t)$，把初盘放在 $t=0,\ x^2+(z-R)^2<R^2$。与 [Ising 的原点盘坐标](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Geometry/Pulse/Frame.lean#L18)之间用 $(q,x,v)\mapsto(R-v,x,R-q)$，即空间反射再平移。写
$$
                 W(y)=\sqrt{y(a-y)},\qquad u=R-y .
$$
取一段长度 $L>0$ 的轨迹，$b(0)=c(0)=0,\ c'=2b$，$b$ 为连续分段仿射函数，$R\|b'\|_\infty\le1-\eta$，$\eta>0$。在 $[0,L]$ 外延为常数，$c$ 继续按同一导数。取右向运动
$$
 M(s,b,c)\,(q,x,v)=
             (q,\ x+s+(R-q)b,\ v+2bx+(R-q)b^2+c).
$$
它为 Poincaré 运动，保真空，作用于代数也记为 $M$。其乘法中第三坐标为 $c_1+c_2+2b_1s_2$，前两项分别相加。左向运动取 $M(-s,-b,c)$。将右半圆前缘从起点移动至参数 $s$，所得式子为
$$
    q=y,\qquad x=W(y)+s+u b(s),\qquad
    v=F(x,y)=y+2W(y)b(s)+u b(s)^2+c(s).                             \tag{1}
$$
对每个 $0\le y\le a$，$s\mapsto x$ 是双射，增量斜率在 $[\eta,2]$ 内。因而 $F$ 定义在整条闭带上，对 $x\le W(y)$ 恒有 $F=y$。

在各光滑处，记 $p=b'(s)$，则
$$
 \begin{aligned}
     F_x&=2b+2pW/(1+up),\\
     F_y&=1+b^2-2pW(W'-b)/(1+up),\\
     \boxed{\quad F_y-\tfrac14 F_x^2
               =\frac{1-R^2p^2}{(1+up)^2}>0.\quad}                  \tag{2}
 \end{aligned}
$$
用 $WW'=u$ 和 $u^2+W^2=R^2$ 即得。虽然半圆在两头有竖直切线，这里的两份导数全带有界。且最后一式有共同正下界。因此存在 $\delta>0$ 使任意两点满足
$$
                (\Delta x)^2+\Delta y\,\Delta F
                        \ge\delta[(\Delta x)^2+(\Delta y)^2].
                                                                    \tag{3}
$$
事实上积分线段上的二次式，矩阵对角为 $1,F_y$，非对角为 $F_x/2$，有界且行列式有正下界。各分片界线为 $W(y)+s_i+(R-y)b(s_i)$，直线与它在开带内至多有两个交点，端点按连续性。故 $F$ 也有全带 Lipschitz 上界。交换 $x$ 的符号得到左向图，左右可用不同的轨迹，在 $|x|\le W(y)$ 以 $F=y$ 拼合，仍有相同类型的 (3)。

把 $z=(F+y)/2,\ t=(F-y)/2$ 代回。(3) 给出了关于 $(x,z)$ 的严格类空图，时间 Lipschitz 常数严格小于一。因 $F_y$ 有正下界，空间投影在每个 $x$ 上是连续严格递增坐标。对所得时间函数作同一常数的全平面 Lipschitz 延拓即得一张全局图 $\Sigma$。对固定 $x$，$\Sigma$ 上的 $q=z-t$ 是从负无穷到正无穷的严格递增坐标，因此在整张图上均可用 $(x,q)$，且在原带中与 (1) 相同。

## 由边界确定的开区

给有界开片 $A$，其闭包在 $(x,y)$ 带内，令
$$
  O_F(A)=\{(q,x,v):(x,q)\in A,\ \,
            (q,x,v)\text{ 同 }\Sigma|_{\partial A}\text{ 每点严格类空}\}.
$$
它是开集，且包含 $\Sigma|_A$。其任一点在 $\Sigma$ 上的全部因果影都落在 $\Sigma|_A$。确实，固定 $q,x$ 的零线给出影中的一个点，恰在 $\Sigma|_A$。影在空间投影上关于该时空点的空间坐标星形，因为从任一影点向此坐标靠近时，时间差绝对值至多按严格小于一的斜率减少。因此影连通，又不能碰到 $\Sigma|_{\partial A}$，即得结论。

由[图传播](graph.md)，$\mathcal F(O_F(A))$ 可由覆盖 $\Sigma|_A$ 的任意开邻域中的代数生成，亦即它包含在该邻域代数内。$A$ 被一条或多条移过的半圆弧切开时，所得开片的发展代数分别包含于原代数中，其并等于原代数。反包含用[移动圆缝的逐点删除](seam.md#回到整片量子算子)再作图传播。不同开片的两个发展若有因果相连的点，过该两点的一条完整因果直线必与严格整图相交，影就有公共点，矛盾。故两片对易。在更换图时，只要两图在 $\partial A$ 上相同，$O_F(A)$ 也完全相同。上述结论对初盘片、半圆臂片和整管片适用。

## 任意字的两种读法

取[严格速度脉冲](period.md#条件及结论)的字 $w$。步长 $h>0$，$0<\tau<1/4$，每个脉冲开头和结尾各有长 $\tau h$ 的静肩，中段 $b'=\pm k$，$R|k|<1$。字母 $D$ 是长 $4h$ 的直段。对字的全过程按连续拼接累计 $b$ 并取 $c=2\int b$。末端运动记 $M_w=M(L,b(L),c(L))$。在 (1) 中取
$$
 \begin{aligned}
  A_D&=\{0<y<a,\ -W(y)<x<W(y)\},\\
  A_w&=\{0<y<a,\ W(y)<x<W(y)+L+u b(L)\},\\
  B_w&=\{0<y<a,\ -W(y)<x<W(y)+L+u b(L)\}.
 \end{aligned}
$$
记 $\mathcal D_R=\mathcal F(O_F(A_D))$，$R(w)=\mathcal F(O_F(A_w))$。$\mathcal D_R$ 是初盘发展代数，因水平片边界的严格类空条件连同 $(x,q)\in A_D$ 等价于开发展条件。事实上 $(x,q)$ 已在闭影盘中，若闭影盘离开水平片，就必碰其边界。$L(w)$ 取**逆序字**的左向开臂，用 $x\mapsto-x$ 的图。对空字取左右代数均为标量。以上是[两处开臂](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/Pulse/PathArm.lean#L20)的同一表示，左右朝外的参数均非负。开臂的边界恰为起终两半圆及 $y=0,a$ 的轨迹，因在两边 $s$ 到 $x$ 严格递增。

对任意字 $p,w,r$，有
$$
 \boxed{\begin{aligned}
    R(wr)&=R(w)\vee M_w R(r),\\
    M_w L(pw)&=M_wL(w)\vee L(p),\\
    \mathcal D_R\vee R(w)
        &=\mathcal F(O_F(B_w))=M_w(\mathcal D_R\vee L(w)).
             \end{aligned}}                                        \tag{4}
$$
并号两侧在相应分解中对易。另有 $L(p),\mathcal D_R,R(r)$ 两两对易。先看第一式，运动的乘法和积分给出后一段的前缘恰为前一末端运动作用后的前缘。$M_w$ 保持 $q$ 并在投影上作 $x\mapsto x+L+(R-q)b(L)$，所以子片及其边界同时相合。沿内部半圆删除即得。向左同理。把从末端往回的参数写成 $s$，反向字的累计参数是
$$
       b_\leftarrow(s)=b(L)-b(L-s),\qquad
       c_\leftarrow(s)=2s b(L)-c(L)+c(L-s),
$$
这里用了每枚脉冲两肩等长。因而 $M_w M(-s,-b_\leftarrow,c_\leftarrow)$ 恰为原正向在 $L-s$ 处的运动。取 $s=L$ 得反向读法的末端运动是 $M_w^{-1}$，给第二式。

第三式从右图删除初盘的右半圆，或从末端的左图删除末盘的左半圆。两张图的整管边界均为初盘左半圆、末盘右半圆及同一对侧轨，且投影都是 $B_w$，所以整管相同。最后的三片两两对易用左右合图及前节的一条完整因果直线。由此得到 [Ising 三处拼接](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/Pulse/Gluing.lean#L31)和两次读法所需的全部开区关系。

## 水平字的带帽轨道

若 $w$ 水平，$b(L)=c(L)=0$。带两边 $y=0,a$ 在图上的 $v$ 坐标分别为
$$
             g(s+R b(s))=c(s)+R b(s)^2,\qquad
             k_*(s-R b(s))=a+c(s)-R b(s)^2.
$$
这正是[实际两轨](period.md#两个标记之间的精确间隔)，两侧在闭带外端平直，间隔至少 $a$。用[有帽轨道](../pulserow/seam.md#几何与三个等式)的通道 $\mathcal C$、平面尾部 $E$、有帽开集 $\mathcal B$。则
$$
          \boxed{\qquad O_F(B_w)=\mathcal B,\qquad
                 \mathcal F(\mathcal B)=\mathcal D_R\vee R(w).
                \qquad}                                             \tag{5}
$$
这里用 $k_*$ 区别于脉冲强度 $k$。初盘、左右两头的闭尾部在 $\Sigma$ 上全为水平。

给出第一项的几何证明。对 $p\in O_F(B_w)$，其图上因果影严格在 $B_w$ 内，故 $p$ 同两轨所有点、两头水平尾部的闭包均严格类空。由 $0<q<a$ 就在通道内，且同尾部的开发展类空。确实，若与发展点因果相连，则在该发展点的闭水平影盘中必有一点与 $p$ 因果相连。这些条件在开集 $O_F(B_w)$ 上均成立，故取内部也成立。

反向，对 $p\in\mathcal B$，有 $0<q<a$，且 $p$ 同两轨及尾部的水平闭包都严格类空。对闭包用开性，若存在极限处光状接触，向时向微调 $p$ 再取尾内近点即矛盾。因而 $(x,q)$ 不能在闭尾部，因为该处的水平点 $(q,x,q)$ 同 $p$ 在一根零线上。故 $(x,q)\in B_w$，整份边界条件均已验证。这也给出 [Ising 的有帽整管](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/Pulse/CappedTube.lean#L55)的识别。

## 同一圆盘外去掉一臂

对任一非空臂 $A=R(w)$ 或 $L(w)$，有
$$
           \boxed{\quad \mathcal D_R'
                      = A\vee(\mathcal D_R\vee A)' .\quad}          \tag{6}
$$
先证水平字的右臂，令 $T$ 为右边。由[平面片的精确对偶](../cofinal/exact.md)，只须把初盘的开外部全读入 $T$。该盘的整个闭底面在 $\Sigma$ 上。对水平外部中任意一点，其在 $\Sigma$ 上的全部因果影避开闭盘。因此只须证 $\Sigma$ 上闭盘外每一点均有邻域可由 $T$ 读取。

在 $(x,q)$ 投影中，$B_w$ 以外且不在其边界的图点可用整管的对易子读取。具体地，在图上取足够小的投影开片与 $B_w$ 正离，按第二节的影子分离即得邻域。这里可在整图上取投影开片。$B_w$ 内且不在闭盘中的图点已经在右臂内。余下的边界是末端右半圆和两根横段 $0<x\le L,\ q=0,a$。

先看 $q=0,\ 0<x<L$。在[有帽几何](../pulserow/seam.md)中，上外部 $U_g$ 包含在整管的对易子内。设 $[l,L-l]$ 严格包住 $g$ 的非平部分，$l>0$ 在静肩内，换成稍宽的 $[l/2,L-l/2]$ 后仍离两端正距。对任意固定 $d<\inf g$，面板
$$
                 q=0,\quad l/2\le x\le L-l/2,\quad d\le v\le g(x)
$$
有一开邻域 $O$，使 $O\cap\Gamma_+(g)$ 全在右臂内。确实若相反，取趋于面板的反例，其极限因 $v>g(x)$ 只能在上轨本身。该轨点在图上同其它三条闭边界（起终半圆与下横段）有正的类空余量。趋近时 $q>0$ 且 $W(q)\to0$，横向严格在两半圆之间，和上轨自身的严格类空由 $\Gamma_+(g)$ 保证，矛盾。

于是用[一张图补出有限光边](../pulserow/seam.md#一张图补出有限光边)，将其证明中紧段取为 $[l,L-l]$，五个框的横向余量取在 $(l/2,L-l/2)$ 内。该证明只在这五个框使用图的因果影和 $\widetilde T$ 的局部可读性。两头额外的平直轨点由局部直缝补齐即可，没有在 $x=0,L$ 要求一个包含整块面板的邻域。具体地，对本段以外的 $0<x<L$，只要位于静肩内部，图在该点附近就是水平面，负侧在整管外，正侧在右臂中，故直缝可去。这样得到全部 $0<x<L$ 的上轨点，下轨按 $q\mapsto a-q,\ v\mapsto a-v$ 同理。

最后在末端右半圆的每个闭盘外点，图在其邻域已是水平面，因 $s$ 靠近 $L$ 时 $b,c$ 同时为零，且反函数连续。平面上只须依次删除两根水平线和末端圆周，剩余点全在右臂或整管外，故由[物理去缝](seam.md)也可读。图传播给 (6)。反向包含仅用对易。水平左臂可镜像同证，对逆序的水平字仍水平。

一般字 $w$ 可继续向外补成水平字。写 $\bar w$ 为交换两类脉冲并保持直段不动，$w\bar w\bar w w$ 水平，由运动的乘法直接相消。对左臂沿朝外的逆序字作同一补齐。于是 $A$ 是某个水平臂的首片，余下部分与 $A$ 对易。由 (4) 将补段与整份水平管的对易子一同放进 $(\mathcal D_R\vee A)'$ 即得 (6)。结合非空开片循环和[任意开片的内矩阵](../screening/matrix.md)，给出了 [Ising 的 DiskSeam](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/Pulse/Mount.lean#L41)，对同一半径的一切严格速度、肩部和有限字同时适用。

## 条件信息及原格直臂

用[物理内矩阵](../screening/matrix.md)和[同一读数的增量](balance.md#四个端点)，置
$$
         d(p,q)=c(\mathcal D_R,\mathcal D_R\vee L(p);R(q))
                         =\delta_{\mathcal D_R}(L(p):R(q)).
$$
其值先允许无穷。左右续臂及四点法则为
$$
 \begin{aligned}
    0&\le d(p,q)\le d(lp,qr),\\
    d(p,q)+d(pq,r)&=d(p,qr)+d(q,r).
 \end{aligned}                                                      \tag{7}
$$
第一式由 (4) 和测量端单调性，两侧均可用[条件对称](../fixed/matrix.md#定义与结论)。第二式在第一切口将 $R(qr)$ 分成 $R(q)$ 和 $M_q R(r)$，在第二切口将 $M_q L(pq)$ 分成 $M_q L(q)$ 和 $L(p)$。按链式展开后，余下的两项都在底代数 $\mathcal D_R\vee R(q)=M_q(\mathcal D_R\vee L(q))$ 下比较 $L(p)$ 与 $M_qR(r)$。两切口的物理真空相同。

记逆格距为 $N_j$，磁场极限为 $P$。取同一列的[有限臂函数](../selection/contact.md#同一磁聚点的有限臂)
$$
 \begin{aligned}
      e_R(u)&=\lim_j E_{N_jR}(N_j u)
                          =e_{S_{\log R}P}(u/R),\\
      c_R(u,v)&=e_R(u)+e_R(v)-e_R(u+v).
 \end{aligned}
$$
则
$$
          \boxed{\qquad d(D^m,D^n)\le c_R(4mh,4nh)
                                          \qquad(m,n\ge1).\qquad}   \tag{8}
$$
确实 $b=c=0$ 时图为水平面，左右开臂为两个平直新增片的发展，盘及臂代数可直接在水平面读取。原格上取一份使直臂条件信息不超过转角及格胞平均再加 $1/j$ 的放置，把其超滤极限角度由[物理旋转](boost.md#正确的群律)移回。任一固定右臂的有限读数 $\Phi$ 可在相应的真右臂中强实现。正项 $I(\Phi:\mathcal D_R\vee L(D^m))$ 只用各自紧内支撑在真左臂及真盘中强实现，负项 $I(\Phi:\mathcal D_R)$ 用真盘上的一切收缩列弱压缩都在 $\mathcal R(\overline B_R^{\,c})'=\mathcal D_R$。这里 $B_R$ 指初盘，闭边约定无影响。实现和上、下界均同[物理薄口的传递](../pulserow/physical.md#先选原格放置再在同一物理空间回转)，保留同一份 $\Phi$。因此两者的差不超过同列的 $c_R$，遍历 $\Phi$ 即得 (8)。本页没有用运动臂的有限性来证明任何几何拼接或直线比较。
