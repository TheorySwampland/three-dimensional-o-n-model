# 真实均匀场下根的二荷增速严格超过一荷

**研究推导，待复核。** 三维最近邻偶周期立方盒，固定有限 $N\ge2$，每条无向边强度 $\beta>0$，每点同向场 $h X$，$0<h\le H$。对固定根 $i$，以 $\delta_i$ 表示把该根的全部入射普通键及**本点场**同乘 $e^s$，在 $s=0$ 求导。令 $j$ 为任一邻点，$Y\perp X$，
$$
     M=\langle X_i\rangle,\qquad
     C=\langle X_i^2-Y_i^2\rangle,\qquad
     A=\langle X_i X_j-Y_i Y_j\rangle,\qquad
     g=\langle s_i\cdot s_j\rangle .
$$
在 $M,C$ 取导数时位置 $i$ 保持固定。以下常数可依赖 $N,H$ 和 $\beta$ 所在的正紧区间，独立于周期与 $h$。

## 结论

有 $c_0,c_1>0$ 使
$$
    \boxed{\qquad
       \delta_i\log C\ \ge\ \delta_i\log M+c_1
                       \ \ge\ c_0+c_1 .
          \qquad}                                                   \tag{1}
$$
此处 $C>0$ 由同号配对保留两枚本点场腿即可。更具体地，令 $T=\langle X_i Y_i^2\rangle$，则
$$
    \boxed{\qquad
         6\beta(A-C)\ \ge\ C-h T+c_1 C .
          \qquad}                                                   \tag{2}
$$
例如对[实际开路的步数与时间之比](../doubling/charge.md#实场中的同号荷)，在正场稀薄而 $M/h$ 趋于无穷时，
$$
           \lambda_h=3\beta A/C\ge 3\beta+1/2+c_1/2-o(1).
$$
确实 $0\le T\le M/N$，而[平均步数 (1)](../disorder/duration.md)给 $hM/C\to0$。这里没有指定 $N$ 的上限，也未要求在给定半径后不同方向图的有序性。与[根处交错](interlace.md)相比，此页只在真实均匀参数处作局部微分，不控制任意阶过根路数。$i$ 以外的键同时改变时另有导数项，(1) 未给它们定号。

## 固定一条边的两端

把场接至自由鬼点 $o$，自旋记为 $W$，普通点各以强度 $h$ 接至此点。按整体旋转不变性，按 $W=e_X$ 条件化给回实际有场图。固定 $s_i,s_j$，写
$$
    x=s_i\cdot s_j,\qquad U=\frac{s_i+s_j}{|s_i+s_j|},
             \qquad V=\frac{s_i-s_j}{|s_i-s_j|}.
$$
省去零测集上的两种退化。记条件二阶矩为
$$
      a=\mathbb E[(W\cdot U)^2\mid s_i,s_j],\quad
      b=\mathbb E[(W\cdot V)^2\mid s_i,s_j],\quad
      d=\mathbb E[(W\cdot Z)^2\mid s_i,s_j]
$$
其中 $Z$ 是垂直于 $U,V$ 的任一轴。$N=2$ 时省略 $d$ 及所有乘 $N-2$ 的项。对换两端的格点反演固定鬼点，与内部 $V$ 轴反号合用，得 $W\cdot V$ 均值为零，同 $W\cdot U$ 的混合矩也为零。以下用
$$
          \boxed{\qquad b\le d,\qquad
                   a-b=(1+x)Q(x),\quad Q\ge0\ \text{且不增} .\qquad}  \tag{3}
$$

第一项仅在 $N\ge3$ 使用。选 $V,Z$ 平面，复坐标取沿 $V$ 加 $\mathrm i$ 倍沿 $Z$，平面外的 $U$ 方向场是任意实背景，沿 $V$ 是可带号实场。把[两荷源稳定近似](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)中的正荷源取在上半平面、反荷源取在下半平面，因平衡性可分别乘 $-\mathrm i,\mathrm i$ 转到右半平面。故把各源特化成实际的实数后，再沿鬼点**一枚正荷方向**添加变量 $w$，近似配分是实根多项式或零。确实开域内无零点传到边界用 Hurwitz，且系数实；近似阶充分大时常数项严格正。在 $w=0$ 的对数二阶导数至多零。传到实际期望，该导数正是 $b-d$，这里用了鬼点沿 $V,Z$ 都无均值、关于 $Z$ 反号对称。只需一根空轴。

第二项把[对称共端点](../inequality/triangle.md#角核的证明)的正极点分解用两次。固定端点平面内的复坐标，使两端分别为 $1,z$，$|z|=1,\ x=(z+z^{-1})/2$。把 $W$ 的此复坐标记作 $w_o$，$F_l(z)$ 为条件图中 $w_o^l$ 的未归一积分，$l=0,1,2$。不计两固定点之间的直边。在两荷源多项式逼近中用相同规则，$l$ 次插入是鬼点正荷方向的 $l$ 次微分。逼近保留点交换与平面反射对称，用各点相同截断和各边相同的作用规则即可。由两荷平衡及点交换，
$$
                F_l(z)=z^l F_l(1/z).
$$
对 $l=1,2$，$f_l=F_l/F_{l-1}$ 的逼近是上半平面虚部非负、正轴上非负的实有理函数。事实上从端点来的源为 $p=(u+v/z)/2,q=(u+vz)/2$，$u,v$ 为两组非负边强。$z$ 在上半平面时 $p$ 在闭下半平面而 $q$ 在闭上半平面。在鬼点已作 $l-1$ 次非负荷方向的导数后仍有无零点性质，所以对 $p_o$ 取对数导数有非负虚部。可能的零场点仍用特化，非恒零可用 $z=1$ 的取值检查。正轴上的符号由非负系数得到。

每个这样的比为 $1,z,z/(z+t)$ 的非负线性组合，$t>0$，见[两组的分式](orthogonal.md#两组的分式)。又 $f_l(z)=z f_l(1/z)$，故可将每一项换成它与相应反转式的平均。例如
$$
      \tfrac12\left(\frac z{z+t}+\frac z{1+tz}\right)
               =\frac{(1+z)(1+t)}{2(1+t^2+2t x)} .
$$
所以 $f_l(z)/(1+z)$ 为 $x\in(-1,1)$ 上非负不增的函数。于是
$$
     a-b=z^{-1}F_2(z)/F_0(z)
           =2(1+x)\,\frac{f_1(z)}{1+z}\,\frac{f_2(z)}{1+z}.
$$
首式因 $U$ 的复坐标是 $z^{1/2}$，且 $U,V$ 的混合矩为零。乘积的上述性质在每个 $-1<x<1$ 上通过极限，只需实际 $F_0$ 严格正。这里不要求 $x=-1$ 时除以 $1+x$ 后仍有界。这证明 (3)。

## 相邻二荷与单点二荷

令
$$
        P_i=\frac{N(W\cdot s_i)^2-1}{N-1},\qquad
        P_{ij}=\frac{N(W\cdot s_i)(W\cdot s_j)-x}{N-1}.
$$
则 $\mathbb E P_i=C,\ \mathbb E P_{ij}=A$，且 $x$ 与这些量同乘时仍是有场图上相应的二荷读数。记 $p,q$ 为 $P_i,P_{ij}$ 在固定两端后的条件均值，$P_j$ 的条件均值亦为 $p$。直接展开得
$$
   \begin{aligned}
      q-xp &= \frac{N}{2(N-1)}(1-x^2)(a-b),\\
      q-p  &= \frac{1-x}{N-1}\,[a-b+(N-2)(d-b)],\\
      p &\le\frac{N}{2(N-1)}(1+x)(a-b).
   \end{aligned}                                                     \tag{4}
$$
第二、三行用 $1=a+b+(N-2)d$，末行还用 (3)。于是
$$
         N(q-p)-(q-xp)
                    \ge \frac{N}{2(N-1)}(1-x)^2(a-b).
$$
对右侧取均值，至少为 $c C$。确实由 (3)、(4)，只须将 $(1-x)^2(1+x)Q$ 的均值与 $(1+x)^2 Q$ 的均值比较。前者相对后者的权 $(1-x)^2/(1+x)$ 不增，和 $Q$ 同向，故可把 $Q$ 同时略去作比值下界。$x$ 边缘相对两独立均匀球面内积的密度有统一正上下界，只用两端全部入射强度和有界。因此比值下界为严格正常数。

在有场图根处用 $z_i=X_i+\mathrm iY_i$ 作球面分部，切向量场取 $z_i(e_X+\mathrm i e_Y-z_i s_i)$，散度为 $-N z_i^2$。得
$$
       6\beta\,\mathbb E(q-xp)=N C-h\big(M-\langle X_i z_i^2\rangle\big)
                                     =N(C-hT).
$$
末项因所有横轴等价。与上段的不等式合并即为 (2)，把 $6\beta c/N$ 吸收到 $c_1$。

## 两阶读数的局部温导

按定义直接微分，以上式及相同的一阶球面分部消去三点项，得
$$
 \begin{aligned}
    \delta_i C&=6\beta(A-g C)-N C+h M(1-C),\\
    \delta_i M&=6\beta(1-g)M-(N-1)M+h(1-M^2).
 \end{aligned}
$$
因此
$$
       \delta_i\log C-\delta_i\log M
          \ge c_1+\frac h{MC}\big(M^2-C-MT\big).
$$
记 $K=\langle Y_i^2\rangle$。由[实际磁化的单端比 (1)](../inequality/ratio.md#有限图)，$\operatorname{Var}(X_i)\le(1-M^2)K$，故 $M^2-C\ge M^2 K$。还有 $0\le T\le M K$。确实给定 $|X_i|=u$ 时，$X_i$ 的均值非负且随 $u$ 不减，由[根的线性因子](orthogonal.md#两组的分式)即得；$Y_i^2$ 的条件均值为 $(1-u^2)/(N-1)$。因此最后括号非负。

最后，在加鬼点的无场图中对各普通边 $ij$ 使用[对称共端点 (2)](../inequality/triangle.md#有限图)，取第三点为鬼点、测试为 $x$。因交换两端保持鬼点，两个响应相等而和至少为 $c M$。这里原式中的 $B$ 由入射强度和控制，$x$ 的方差有统一正下界。另有 $h\operatorname{Var} X_i\ge0$，故 $\delta_i M\ge c_0 M$，完成 (1)。

## 全部分量的正交钉点减项

$N\ge3$ 时取[根处系数 (1)](coefficient.md#根处系数)在原星上的 $B_0,B_2,b_*$。写 $D_0=b_*-B_0$，$P$ 为原图每点增压，$T_i$ 为经过根的不同开路数。$M\le1/2$ 时有
$$
 \boxed{\begin{aligned}
    2\beta\partial_\beta P+hM+D_0
            &= (N/2+1)\delta_i C+O(M^2 C),\\
    2+B_2-B_0 &=\delta_i\log C+O(M^2).
       \end{aligned}}                                               \tag{5}
$$
特别 **每个固定有限 $N\ge3$**，$M$ 充分小时都有
$$
             \beta\partial_\beta P+hM/2\ge c C-D_0/2.
$$
这给[真实变温的两个条件](thermal.md#两个温度条件)所需的正项。尚缺对 $D_0$ 的相应上界。

确实取 $\alpha=N/2$，$f(t)=t/(\alpha+t)$，$H(t)=2t+B_{2t}$。由[边界密度](thermal.md#边界密度)和[各阶星导数](coefficient.md#根处系数)，
$$
     \mathbb E f(T_i)=C,\quad \delta_i C=\operatorname{Cov}(f(T_i),H(T_i)),
       \quad 2\beta\partial_\beta P+hM+D_0=\mathbb E H(T_i)-B_0.
$$
[同号比单调](../doubling/charge.md#实场中的同号荷)给 $C_{2l}\le M^{2l-2} C$。由[不同路计数 (1)](thermal.md#一个固定平面的余项)，
$$
 0\le \mathbb E[T_i-(\alpha+1)f(T_i)]
    =\sum_{l\ge2}(\alpha-1+2l)C_{2l}\lesssim M^2 C .
$$
方括号在 $t\ge2$ 时至少为 $t/(\alpha+2)$，故 $\mathbb E[T_i\mathbf1_{T_i\ge2}]\lesssim M^2 C$。又 $0\le B_{2t}\le B_0\le6\beta$，$C\le M^2$。因此上面的协方差只保留 $t=1$，得到
$$
   \delta_i C
     = \frac{\Pr(T_i=1)}{\alpha+1}(2+B_2-B_0)+O(M^2 C)
     = C(2+B_2-B_0)+O(M^2 C).
$$
对 $\mathbb EH-B_0$ 同样展开即得 (5)。
