# 两条有肩轨道和两只端帽的重接

**研究推导，待复核。** 用[物理网](../armmotion/boost.md)、[图面传播](../armmotion/graph.md)、[直缝和圆缝](../armmotion/seam.md)、[开集环带分裂](annular.md)及[光面切口对偶](profile.md)。以下给 [Ising 的 CapSeams](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/Pulse/CappedNet.lean#L20)。紧光边的处理中只取一张形如帐篷的类空图。

## 几何与三个等式

取[两轨及间隙](../screening/rail.md#剖面和结论) $i=(g,k)$，$a>0,L\ge0$，两函数有界 Lipschitz，$g=0,k=a$ 于 $[0,L]$ 外和两头的固定正宽肩部。假定有 $\delta>0$ 满足
$$
                 k(y)-g(x)+(x-y)^2/a\ge\delta
                          \qquad(\forall x,y).
$$
上、下两轨为 $(0,x,g(x)),(a,x,k(x))$。上外部记 $U=\mathcal F(\Gamma_-(g))$，上内侧为 $\Gamma_+(g)$。下外部记 $V=\mathcal F((a,0,0)+\Gamma_+(k))$，下内侧为 $(a,0,0)+\Gamma_-(k)$。通道 $\mathcal C$ 是两内侧开集的交。时间零面取
$$
            E=\{(x,z):0<z<a,\quad
                      x<-\sqrt{z(a-z)}
                       \text{ 或 }x>L+\sqrt{z(a-z)}\}.
$$
尾部 $Z=\mathcal R(E)=\mathcal F(\operatorname{dev} E)$，带帽的开区域 $\mathcal D$ 是 $\mathcal C$ 中同 $\operatorname{dev} E$ 类空的部分的内部，$D=\mathcal F(\mathcal D)$。则
$$
             \boxed{\quad
            D\vee Z=\mathcal F(\mathcal C),\qquad
            \mathcal F(\mathcal C)\vee U=V',\qquad
            \mathcal F(\mathcal C)\vee V=U'.
                     \quad}                                         \tag{1}
$$
$D,U,V,Z$ 两两对易。尤其当固定 $Y=V\vee Z$ 时，$D\vee Y=U'$。这还没有给出 $D'=U\vee Y$。

两外部和通道之间的类空性可直接验证。对 $q<0$ 上外部的点和 $q'>a$ 下外部的点，按长度 $-q,a,q'-a$ 在横坐标间作线性分点，两外部的定义与中间的严格间隙相加，平方项恰好合为 $(x-x')^2/(q'-q)$。对单轨两侧用[两段配方](notch.md#推到光面)。另外 $E$ 的发展在 $\mathcal C$ 中，参见 [Ising 的尾部几何](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Geometry/Pulse/RailDiskTail.lean)。具体地，对左尾点 $(x,z)$ 及 $y\in[0,L]$，
$$
                   z+(x-y)^2/z\ge a+y^2/a\ge g(y)+\delta .
$$
末步取间隙中的下轨点 $0$，右尾则取 $L$。若 $y\notin[0,L]$ 用 $g(y)=0$。下轨按 $(q,x,v)\mapsto(a-q,x,a-v)$ 交换两侧。故每一尾点同两轨严格类空，$E$ 的发展中任一点仍同两轨类空，否则其时间零影子中有一点同相应轨点因果相连。发展中 $0<q<a$，即得上述包含。

## 一张通过轨和尾的图

在两轨和 $\overline E$ 的时间零嵌入上，把 $t=(v-q)/2$ 写成空间变量 $(x,z)$，$z=(q+v)/2$ 的函数。两点即使在不同轨上也严格类空，间隙提供平方间隔下界 $a\delta$。同一条轨的斜率由轨函数的 Lipschitz 常数控制在一以下。两轨同尾之间，若相应轨点处于肩部或外部，时间都为零。否则由上一段的不等式与轨的非平部分离开端点的正余量，时间斜率也有小于一的共同上界。确实可先排除水平距离充分大的点对，余下在紧集上比较；当 $z=0$ 或 $a$ 时非平轨点仍与尾端严格类空。故可用同一个小于一的 Lipschitz 常数作全平面延拓，得类空图 $\Sigma$。对给定的一轨，图上除轨本身外的每一点与整轨严格类空。按 $q$ 的正负，它落在对应一侧的开楔内；严格内部性由剖面有界以及无穷远的平方项保证。下轨同理。

因此通道中任一点的图上因果影必满足 $0<q<a$，仍在通道内。若该影点不在时间零的 $\overline E$ 上，则与它严格类空，有正余量。实则影点在 $\mathcal D$ 中，因为若 $(t,x)$ 同 $(s,y)\in\operatorname{dev}E$ 因果相连，则 $|x-y|\le|t|+|s|$，闭盘 $\overline B(y,|s|)\subset E$ 中必有一点与 $(t,x)$ 因果相连。若影点在时间零的 $\overline E$ 上，$0<q<a$ 已去掉两道水平边。取它的一个小平面邻域在通道内，除两条圆周外，各点都在 $E$ 或在 $\mathcal D$。用[两道圆缝逐条删除](../armmotion/seam.md)及水平投影，影点的某个时空邻域也可由 $D\vee Z$ 读取。由图传播即得 (1) 第一式。

对下内侧的任一点，图上因果影仍有 $q<a$。$q\ne0$ 时，位于上外部或通道内。$q=0$ 时正落在上轨本身，须补出其局部邻域。以下证明这一点，就有 $\mathcal F((a,0,0)+\Gamma_-(k))\subset\mathcal F(\mathcal C)\vee U$。反包含由上外部在下内侧及通道定义给出，故由[光面对偶](profile.md)得第二式。反射换边同理得第三式。

## 一张图补出有限光边

设开集 $O$ 含有面板
$$
                 \{(0,x,v):0\le x\le L,\ d\le v\le g(x)\},
                         \qquad d<\inf g ,
$$
且含整根上轨。若 $T$ 含 $\mathcal F(O\cap\Gamma_+(g))$ 和 $\mathcal F(O\cap\Gamma_-(g))$，则每个上轨点有时空邻域可由 $T$ 读取。应用时取 $O$ 为下内侧，$T=\mathcal F(\mathcal C)\vee U$。由间隙，$q=0,v\le g(x)$ 的点均在下内侧，所以符合条件。

在 $x\notin[0,L]$ 处 $g$ 局部为零。时间零小盘内除 $z=0$ 外的点落在两开侧之一，因为非平部分横向有正距，$q$ 充分小时平方项支配它。故由直缝删除，这部分轨点已经局部可读。若 $g=0$ 全部成立。以下补出紧段。

用 $F_\rho(q,x,v)=(\rho q,x,d+v/\rho)$，$0<\rho\ll1$，把几何送回该变换的原坐标。在此坐标中记 $h(x)=\rho(g(x)-d)>0$，上轨和两侧分别为 $(0,x,h(x))$ 和 $\Gamma_\pm(h)$。将 $O,T$ 也拉回，下文写 $\widetilde O,\widetilde T$。取充分小的固定 $b>0$，考虑平面片
$$
            P_j=\{(x,z):-jb<x<L+jb,\,
                                 -jb\rho<z<h(x)+jb\rho\},
                        \qquad j=1,\ldots,5 .
$$
有 $\operatorname{dev} P_5\subset\widetilde O$。确实闭影盘给 $q,v$ 同时在 $(-5b\rho,h(x)+5b\rho)$ 内，送到原坐标后 $q=O(\rho^2)$，$d-5b<v<g(x)+5b$，按面板紧性先取小 $b$ 再取小 $\rho$ 即可。上轨紧段在 $\operatorname{dev}P_1$ 中，因为它的影盘横向半径至多 $\rho\sup(g-d)/2$，纵坐标在 $[0,h(x)]$，且 $h$ 的斜率为 $O(\rho)$。

选小常数 $\epsilon>0$，使 $\epsilon\sup(g-d)<b/8$，$\epsilon<1/2$。取全空间图
$$
         t=H(x,z)=
            \max\{0,\ h(x)/2-(1-\epsilon)|z-h(x)/2|\}.
                                                                    \tag{2}
$$
它通过整根轨，沿 $z$ 的 Lipschitz 常数至多 $1-\epsilon$，沿 $x$ 的至多 $\operatorname{Lip}(h)$。取 $\rho$ 足够小，则欧氏 Lipschitz 常数严格小于一。若 $H>0$，则
$$
       -b\rho/4<z-H\le z+H<h(x)+b\rho/4,\qquad
                           H\le\rho\sup(g-d)/2 .
$$
这从两条线性边的端点 $-h\epsilon/(2-2\epsilon)$ 和 $h+h\epsilon/(2-2\epsilon)$ 得到。因此对 $1\le j\le4$，图上同 $\{0\}\times\overline P_j$ 中一点因果相连的点都在 $\operatorname{dev}P_{j+1}$。横向影盘及原点同该盘中心的距离均为 $O(\rho)$，$h$ 在此范围的变化为 $O(\rho^2)$，由相邻两层的 $b\rho$ 余量即可。$H=0$ 时该点本身在原闭片上。

现在对 $K=P_1,D_0=P_2,W=P_3,A=P_4$ 用[环带回收 (4)](annular.md#环带对易子与局部回收)。

* $\mathcal R(A\setminus\overline K)\subset\widetilde T$。对这份平面开集上的每点，其在 (2) 上的全部因果影都在 $\widetilde O$。影点若落在轨上，横坐标一定在 $[0,L]$ 外，否则其闭影盘在 $K$ 内，不能与本点因果相连。因此影点是上文已可读的平直轨点，或在两开侧中。由图传播、平面局部可加性得所需包含。
* 取 $C\in\mathcal R(D_0)$ 与 $\mathcal R(W)\cap\widetilde T$ 对易。对图 (2) 上任一非轨点，若它同 $\{0\}\times\overline D_0$ 的某点因果相连，它就在 $\operatorname{dev}W$ 内，且属于 $\widetilde O$ 的一侧，因此 $C$ 同其某邻域的代数对易。若无因果接触，按紧性和局域性同样对易。两侧各自开集中的任何点在图上的因果影都避开轨，故用图传播知 $C$ 与 $\mathcal F(\Gamma_\pm(h))$ 两者均对易。两者由[光面对偶与有界平移 (10)](profile.md#任意背景上的平移)是一对互补因子。因此 $C$ 是标量，特别同 $\mathcal R(W)$ 对易。

这里楔是因子也可直接由半面和反半面生成整个平面、[直线可去及整网不可约](annular.md#从平面紧集对偶取得中间因子)得出。用环带回收得到 $\mathcal R(W)\subset\widetilde T$，故紧轨段全部局部可读。送回 $F_\rho$，即完成 (1)。这一步没有把一般光边当作时间零面上的一条直线。与 [Ising 的两张局部图](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/Pulse/TiltWindow.lean#L26)相比，(2) 同时控制了环带上的因果影和内部测试的因果影。
