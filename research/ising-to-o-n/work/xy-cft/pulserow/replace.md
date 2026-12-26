# 水平词中任意等末端替换的局部性

**研究推导，待复核。** 在三维自由 XY 的 $\beta_\chi$，对每个方差单位磁聚点、同一自由超滤的物理网，取任一半径 $R>0$、步长 $h>0$、静肩及严格速度。用[运动切口 (7)](../armmotion/tube.md#条件信息及原格直臂)、[全部切口有限](../armmotion/finite.md)、[有帽增量相加](../screening/rail.md#不读两端和有帽时的相加)、[中段对偶](segment.md)及[平台共同开口](matched.md)。不要求数值对超滤无关。以下给出 [Ising 替换表](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/CompletedRows.lean#L22)所需的局部差。

## 两张有限实值表

运动词字母是 $X,Y,D$，$D$ 为四步直段。对全部有限词，由空词和单字母的 $C$ 为零，及
$$
                    C(uv)=C(u)+C(v)+d(u,v)
$$
定义 $C$。因为 $d\ge0$ 有限且有四点法则，结合次序无关，$C$ 有限、非负、超可加。

固定总长 $L$，在[有肩轨道](seam.md#几何与三个等式)上采用 $i\le j$ 表上外部和下外部各自扩大。沿用[两轨费用 $N(i,j)$](../screening/rail.md#剖面和结论)，由[交叉增量 (2)](../armmotion/balance.md#四个端点)及单侧相加，$N$ 对有序链相加，且全部有限。取 $i_0=(0,2R)$。对任一允许的轨道对 $i$ 置
$$
          I(i)=N(u,i)-N(u,i_0),\qquad u\le i,i_0 .
$$
公共下界只须对上轨取最小、下轨取最大，严格间隙和静肩保留。任意两份公共下界仍有共同下界，故选择无关。若只改上侧 $i\le j$，则
$$
            I(j)-I(i)=c(U_i,U_j;V_i\vee Z).
                                                                    \tag{1}
$$
下侧同理。对水平词 $w$ 用其实际两轨 $i(w)$ 置 $I(w)=I(i(w))$，$J(w)=C(w)-I(w)$。

## 两个端盘的平衡

在[标记中段](segment.md#固定两只圆盘)中取允许形状 $m\le n$，只动一侧。简记两份运动外部为 $U_m,U_n$，另一侧与尾部合为 $B$，两臂合为 $Z_0=L_0\vee R_0$。中段代数 $A_m\supset A_n$ 由[两道精确等式 (3)–(4)](segment.md#从两盘分别传递)满足
$$
        A_u=(U_u\vee B\vee Z_0)',\qquad
         (A_u\vee Z_0)'=U_u\vee B\qquad(u=m,n).
$$
用[补部不等式 (2)](complement.md#从辅助槽返回原测试代数)正反各一次，得
$$
      c(A_n,A_m;Z_0)=c(U_m\vee B,U_n\vee B;Z_0).
$$
记 $F(A)$ 为两端盘留下的合并费用，见[中段定义](segment.md#从两盘分别传递)。由链式及[分开测量端 (3)](../armmotion/balance.md#增加一片对易代数时的恒等式)，
$$
 \begin{aligned}
      F(A_m)-F(A_n)
         &= c(A_n,A_m;Z_0)\\
         &= c(U_m,U_n;B\vee Z_0)-c(U_m,U_n;B).
 \end{aligned}
$$
全式有限。第二项是 (1) 给出的 $I(i(n))-I(i(m))$，所以
$$
        \boxed{\quad
          [F(A_m)-I(i(m))]-[F(A_n)-I(i(n))]
                          =c(U_m,U_n;B\vee Z_0).
                \quad}                                              \tag{2}
$$
这也核对了[外部补偿的符号](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/WordExterior.lean#L104)。由[两种放置的总增量 (1)](matched.md)，右侧与放置无关，左侧遂与放置无关。

## 同步替换

对 $M_p=M_{p'}$ 取两份实际形状 $j(p),j(p')$，逐侧取下包络 $k=j(p)\wedge j(p')$。从 $k$ 到每个端点各只需先改一侧再改另一侧。端点邻域不变，途中形状都不超过相应实际形状，均属于[允许的中段族](segment.md#中段形状)。在这四次同步改动上对 (2) 相加、相减即可。实际中段处
$$
         C(lpr)=C(l)+C(p)+C(r)+F(A_{j(p)}),
$$
因为剩下的两个切口正是 $d(l,p)$ 和 $d(lp,r)$。故
$$
 \boxed{\quad
       J(lpr)-J(lp'r)=J(\tilde l p\tilde r)-J(\tilde l p'\tilde r)
             \qquad
             \text{若 } lpr,\tilde l p\tilde r\text{ 水平}.
       \quad}                                                       \tag{3}
$$
两份全词的总长可不同，各自的基准平直轨道也可不同。若标记片段为空，等末端使另一片段也空，(3) 平凡。

特别 $XYYX$ 与 $D$，以及 $XYwYX$ 与 $YXwXY$ 的末端一致。前者脉冲净高度和一阶位置矩都相消，后者两只净高度零的双脉冲互换位置不改总高度积分。静肩对称使每一脉冲的高度积分仍为步长乘两端高度的均值。因此[两类局部差 (3)](../fixed/pulse.md#两种替换)同时成立。再由[直臂上界 (8)](../armmotion/tube.md#条件信息及原格直臂)和 $I(D^m)=0$，得
$$
            0\le J(D^m)=C(D^m)\le m f_R(4h)-f_R(4mh)
$$
其中 $f_R$ 为同半径的[半无限臂](../fixed/pulse.md#同一移动半径上的所有直臂)。这是把 $d(D^j,D)\le c_R(4jh,4h)$ 逐项相加的望远镜公式。故可将这些真实物理表直接送入[固定宽度的八段消去](../armmotion/growth.md)。平带下界以及由运动取等识别磁场的部分另需相应论证。
