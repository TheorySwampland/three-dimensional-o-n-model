# 两端改图与四点逐项比较

**研究推导，待复核。** 零场有限铁磁 XY，允许平行边。[两端网络的首根比较](../../non-gaussianity/zeroedge/terminal.md)已有同类几何下的首根结论。以下给出逐标签的四点亏损比较，允许串联其它不变网络。

## 两个角矩

有限无场网络的两个端点为 $u,v$，记
$$
 c=\cos(\theta_u-\theta_v),\qquad
 t=\mathbb E c,\qquad s=\mathbb E(2c^2-1),\qquad
 B=2t^2-s=1-2\operatorname{Var}(c).
$$
有 $0\le s\le t^2$，见[角谐波对数凹性](../../longitudinal-zero/terminal.md)。下列任何改动都使 $t,s,B$ 同时不减。

1. 在端点之间增大直边强度，或并联一张独立的任意两端网络。
2. 把作上述改动的网络与其它不变两端网络串联。也允许串联任意多个分别已有 $t,s,B$ 比较的网络。

证明第一条时，$t,s$ 的比较是 Ginibre 不等式。对 $B$，角余弦的密度是
$$
  p(c)=\mathrm{const}\,\frac{W(c)}{\sqrt{1-c^2}},\qquad -1<c<1,
$$
其中角权 $W$ 非负递增，见[相对角的零点](../../lee/phase/angle.md#相对转角的零点)。对任意这种密度，均值 $t\ge0$，为方便在区间外记密度为零。当 $0<h<1-t$ 时 $p(t+h)\ge p(t-h)$，当 $1-t<h<1+t$ 时不等式反向。于是
$$
   \mathbb E(c-t)^3
   =\int_0^{1+t} h\big(h^2-(1-t)^2\big)
                          [p(t+h)-p(t-h)]\,dh\le0 ,
$$
减去的一次项用到了中心化。故增大直边强度时 $\operatorname{Var}(c)$ 的导数非正。再把 $W$ 乘 $1+\rho c$，$0\le\rho\le1$。新方差减去旧方差为
$$
 \frac{\rho\,\mathbb E(c-t)^3}{1+\rho t}
       -\left(\frac{\rho\operatorname{Var}(c)}{1+\rho t}\right)^2\le0.
$$
新的角权仍非负递增。待并联网络的权可由正数倍的此类因子之积一致逼近，直接用上述相对角零点的有限截断，直边指数也可另外处理。取极限得第一条。

两网串联的角增量独立且对称，故 $t=t_1t_2$，$s=s_1s_2$。固定第二张时
$$
  B=t_2^2 B_1+(t_2^2-s_2)s_1 .
$$
系数非负，逐网比较即得第二条。

## 四个标号

设两张不相交的外图分别在 $u,v$ 与上述网络相接，只有这两个接点。四个标号均在外图中，允许取在接点。只改中间网络，假定 $t,s,B$ 同时不减。那么[标边记号](marker.md)中的三个 $L_i$、负四阶累积量，以及三种
$$
    D_1=\langle X_a X_b\rangle\langle Y_cY_d\rangle
                          -\langle X_a X_bY_cY_d\rangle,\qquad
            X=\cos\theta,\quad Y=\sin\theta
$$
均不减。这里 $8D_1=2K_1+F_1-F_2-F_3$，其余依次置换，$L_1=4(D_2+D_3)$。

事实上将两端给定后，各外图独立且只作共同转角。四个标号若都在同一侧，各量不变。若一侧仅有一个标号，则 $K_i,F_i$ 均是把 $u,v$ 合并时的相应量乘 $t$。故结论由合并图上 [各亏损非负](../../switch/identity.md#四个外腿) 得到。

最后设 $a,b$ 在 $u$ 侧，$c,d$ 在 $v$ 侧。记 $H_{ab}(u)=C(a+b-2u)$，并在各自的外图取
$$
    U=G_{au}G_{bu}G_{cv}G_{dv},\qquad
    V=H_{ab}(u)H_{cd}(v).
$$
[两外腿在一点分开](../../switch/identity.md#拆点与一次访问)给 $0\le V\le U$，也可对每侧用 $[b_x^2]\le[n b_x]$。直接按净电荷得
$$
  F_1=sV,\quad F_2=F_3=K_1=G_{ab}G_{cd},\quad K_2=K_3=t^2U.
$$
所以
$$
     8D_1=sV,\qquad 8D_2=8D_3=B U+s(U-V).
$$
这就证明了全部比较。取 $a=b=u,c=d=v$ 时 $L_1=B$，故在该几何中要求所有 $L_i$ 递增已经包含 $B$ 的比较。特别地，在树上可逐边使用本页结论。若端点之间已有网络而只加强它内部的任意一条边，以上并联论证一般不适用。
