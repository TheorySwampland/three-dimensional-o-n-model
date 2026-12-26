# 两枚近标之间的远标保留完整的二荷费用

**研究推导，待复核。** 取[外场净荷](net.md)的三维临界自由 XY、非零全格距磁极限、内区或平移不变层，沿用 $C,G,g_s,b_s,d_s,w$。$U_*=w^2d_s$。位置 $x,y,z$ 在该文标签区域，整层情形全部同层。令
$$
       r=1\vee|x-y|_\infty,\qquad
                B=|x-z|_\infty,\qquad 1\le r\le B/10,\quad B\le s .
$$
有
$$
        \boxed{\qquad C(2x+2y-2z)\lesssim U_* b_B^2 .\qquad}         \tag{1}
$$
近标可以重合。若 $r\asymp B$ 且三点两两分离在同一尺度，(1) 已由净荷二给出。这里允许 $r/B$ 任意小。用[有序切口](visit.md#用奇数枚切口)，左边上盖全场路在 $x,z,y$ 依次打三个时间标记的质量，略去固定因子。

## 首先把远端降一阶

内区先按 Ginibre 补满普通图。小固定 $\delta>0$ 下，取 $x',y',z'$ 分别距本点 $\delta r,\delta r,\delta B$ 量级，选在同层或局部邻域中。先假设 $r\ge 8/\delta$。取
$$
       Q=x-x'+y-y'+z'-z,\qquad
                       P=2x+2y-2z-2\star ,
$$
$\star$ 为共同自由场端。在差方向 $P-Q$ 从 $z$ 的一枚负腿开始交换，得
$$
     C(P)\le\sum_{v\in\{x,y,x',y'\}} C(P+z-v)\,L_v,\qquad
                L_v=\frac{C(Q+v-z)}{C(Q)}.                         \tag{2}
$$
所需系数为
$$
                L_x,L_y\lesssim b_B d_r,\qquad
                L_{x'},L_{y'}\lesssim b_B/g_r .                    \tag{3}
$$

按[短偶极积下界](../amplitude/match.md#每次另选辅助位置)，$Q$ 的任一子组的矩与其各偶极的二点乘积可比。该证明只需本区域跨中心普通二点的上界与内部短二点下界，两者由[净荷输入 (2)](net.md#同一尺度的输入)在带场图上保持。$\delta$ 足够小，以后固定，$B,r$ 的固定倍数差放在常数内。

记 $L^I(a,b)=C(Q_I+a-b)/C(Q_I)$，$Q_I$ 由 $I\subset\{x,y,z\}$ 内各偶极组成。若 $x,z$ 同时是背景中心，
$$
          L^{\{x,z\}}(x,z)\lesssim b_B d_r .
$$
确实[反号两双荷的交换 (2)](../amplitude/match.md#两枚带辅助腿的二荷)给
$$
 \begin{aligned}
 C(2x-x'-2z+z')G(x,z)
 \le{}& C(2z-x-z')\,C(2x-z-x')\\
      &+ C(x-x'-z+z')\, C(2x-2z).
 \end{aligned}
$$
第一项至多 $C g_B^2 b_r b_B$，由[外场一近一远 (3)](ghost.md#增广图内的输入)。第二项至多 $C g_r g_B b_B^2$，由 $d_B\lesssim d_r$ 仍足够。除去 $G(x,z)$ 和两短偶极的分母即得。

说明整层的一近一远。对 $x'$ 与 $z$ 仍在层内，将 $C(2x-z-x')$ 按[实色配偶分类](../amplitude/external.md#当地的三点)。两根直配可撤场用[一远端](../../large-charge/onefar.md#结论)。仅直配一根时，先抽两条从 $x$ 出发的实际臂，再付未配伙伴的磁化，至多 $C w^2 b_r$，用[层内场腿](../amplitude/planar.md)。无直配项至多 $C U_* w^2$。都不超过 $C g_B b_r$。

对任一不在 $I$ 的偶极 $i-j$，用[背景四腿换位](../row.md#不同长度的辅助偶极)
$$
   |L^{I\cup\{i-j\}}(a,b)-L^I(a,b)|
            \le L^I(a,j)L^I(i,b)/L^I(i,j),
$$
这里 $I\cup\{i-j\}$ 指增添相应中心。先有
$$
     L^{\{x,z\}}(y,z)\lesssim b_B,\qquad
     L^{\{x,z\}}(x,y')\lesssim b_r .
$$
首式从 $\{z\}$ 开始，未增添 $x-x'$ 的值至多 $C b_B$，因三点的两腿都在距离 $B$。增量至多 $C g_r b_B/g_r$，用普通 Wick 得 $L^{\{z\}}(y,x')\lesssim g_r$。次式从 $\{x\}$ 开始，原值至多 $C b_r$，增量至多 $C(g_B d_r)g_B/g_B$，用一近一远及普通 Wick。故给 $\{x,z\}$ 添加 $y-y'$ 时，$L^{\{x,z\}}(x,z)$ 的增加至多 $C b_r b_B/g_r$，证明 $L_x$ 的上界。另 $L_{y'}=L^{\{x,z\}}(y,z)/L^{\{x,z\}}(y,y')$，也有 (3)。交换 $x,y$ 得余下两项。

## 剩余表的共同负源

若 $w=0$ 结论直接。沿用[净荷证明](net.md#在同号比较中同时使用全部负腿)的 $c(S)$，置
$$
    Z_\omega=\frac{z_\star}w+
       \mathbf1_{\rm 内区}\frac{z_f}{g_s}
       +\frac{d_s}{d_B}\frac{z_z}{g_B}
       +\frac{d_s}{d_r}\frac{z_{y'}}{g_r} .
$$
$f$ 距 $x,y$ 为 $s$ 的固定倍数。对 $x,y$ 有
$$
     c(x),c(y)\gtrsim1,\quad c(x,x),c(y,y)\lesssim d_s,
                    \quad c(x,y)\lesssim d_s/d_r .
$$

只保留 $\star,f,z$ 时就是[两种距离的同号上界 (5)](visit.md#在小窗保留原半径的荷比)。含 $y'$ 者，在除去距离单位但未乘荷比前，异点用普通 Wick 付常数，同点用一近一远或单腿上界付 $d_r$。再乘 $d_s/d_r$ 即可。

故按同号比，$c(x,y,y)\lesssim d_s^2/d_r$，$c(x,x,y,y)\lesssim d_s^3/d_r$。分别只取负源中 $2\star+z$ 及 $2\star+z+y'$ 的系数，有
$$
         C(x+2y-z)\lesssim U_* b_B/d_r,\qquad
         C(2x+2y-z-y')\lesssim U_* b_B g_r .
$$
交换 $x,y$ 后合用 (3) 即得 (1)。若 $r<8/\delta$，则 (2) 的背景仅取 $Q=z'-z$；系数至多 $C b_B$。剩余表可用上述共同源去掉 $y'$，所有在 $r$ 处的常数均可放大为固定常数，故重合亦成立。

## 时间切口之间的真正远游

令 $D_F(v,v')$ 为同一条全场路在两时刻 $v<v'$ 之间留在集合 $F$ 内的真实时间。$F$ 的各点 $z$ 均在上述允许位置，距 $x$ 为 $B$ 的固定倍数，$B\ge 20r$，并且 $|F|\le C B^k$。$k=2,3$ 分别适用于格面、体积。若 $F$ 位于同层，$k=2$，此处也可用该层真实 $w$。由 (1) 及切口，
$$
 \begin{aligned}
   &\int\!\!\int_{v<v'}
     \mathbf1_{\{x_v=x,\ x_{v'}=y\}}\,
                   D_F(v,v')\,dv\,dv'\,d\mu_{hh,h}
                         \lesssim U_* B^k b_B^2 .
 \end{aligned}
$$
因而两标之间在该远壳至少花了 $tB^k b_B$ 的成对时间标记，质量至多 $C U_* b_B/t$。相对于 $U_* b_r$，在任一固定 $t>0$ 时有 $(r/B)^{D_2-o(1)}$ 的严格增益。尚未控制在远壳实际时间极小的快速穿行。
