# 四个环上接点的实分量亏损与对边

**有限图定理，研究推导待复核。** 沿用[四张两端网络](cycle.md)的循环次序 $a,b,c,d$，依次连接 $A,B,C,D$。只要求 $B$ 是一条强度为 $h$ 的普通边，$A,C,D$ 可以是任意零场铁磁 XY 网络。在 $D$ 的两个端点 $a,d$ 之间增加普通直边强度 $J$。令
$$
 \begin{aligned}
 \mathcal D&=-\kappa(X_a,X_b,X_c,X_d),\\
 \mathcal D_3&=\langle X_aX_d\rangle\langle Y_bY_c\rangle
                   -\langle X_aX_dY_bY_c\rangle,\\
 K_1&=G_{ab}G_{cd},\qquad K_2=G_{ac}G_{bd}.
 \end{aligned}
$$
则撇号表示对 $J$ 求导时，有
$$
       \boxed{\qquad 8\mathcal D'\ge K_1'+2K_2',\qquad
                                    \mathcal D_3'\ge0 .\qquad}         \tag{1}
$$
允许 $h=0$，也允许 $D$ 本来就含有旁路。特别地，四点环上四个点各有一个磁标号时，所有边都可在任意强度逐条改变。这是实际边强的比较，不限制贡献的编号边表。

## 混合导数

记 $U=\cos(\theta_b-\theta_c)$，$V=\cos(\theta_a-\theta_d)$，
$H=\operatorname{Cov}(U,V)$。有精确式
$$
             H'=\partial_h\operatorname{Var}(V)\le0.                 \tag{2}
$$
事实上两边都是 $\partial_h\partial_J^2\log Z$。以 $a,d$ 为两端，$D$ 和新加的直边合在一起作固定旁路，另一支为 $A,B,C$ 的串联，$B$ 在其中是分开两端的内桥。故 (2) 正是[内桥比较](bridge.md#相对角方差)。有限图上导数连续，零耦合不例外。

令 $F_3=\langle z_a z_d\bar z_b\bar z_c\rangle$，其余两个 $F_i$ 与 $K_3=G_{ad}G_{bc}$ 同[三段闭合](close.md)的记号。余弦积展开给 $2H=F_1+F_2-2K_3$，所以
$$
  8\mathcal D=2K_1+2K_2-F_3-2H,\qquad
  8\mathcal D_3=F_3-2H .
$$
$F_3'\ge0$ 是 Ginibre 不等式，$F_3'\le K_1'$ 是[同号弧增量 (1)](cycle.md)。合入 (2) 得到 (1)。

若 $B$ 有内部结构，仍可在 $b,c$ 间另加一条探测直边，以其强度 $h$ 求导，保留上面所有等式和 $0\le F_3'\le K_1'$。此时探测边未必是分开两端的内桥，还缺 (2) 的符号。若 $B$ 是任意固定的圆周热核，直接并联一条探测边也会破坏内桥结构，不能用热时间的单调性替换普通直边的导数。
