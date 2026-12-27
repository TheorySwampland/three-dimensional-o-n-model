# 零频反射差检测局部重抽

**S61，固定共形聚点上的推导，待复核。** 接[平移伸缩零频](zero.md)和[真球的共同芽](../oddgain/fixed.md#有限带在真球上的矩)。若一个真实零频向量可从负半空间近似，同外重抽就不能显著改变它在正半空间的局部积分。以下给出误差界，不要求负侧测试就是它的反射。

## 紧集与动域

仍用半空间坐标和 $V(z,s),Q,\Theta$。设 $F$ 是支在正半空间某一紧集 $A$ 内的实居中偶读数，有二阶矩。取闭包严格在正半空间的开球 $D$，用 $\mathcal F_{D^c}$ 表球外磁场资料，包含共同球面芽。设 $Y$ 是任一二阶变量，只读正半空间内的某一紧集 $B$，满足
$$
                       E[Y\mid\mathcal F_{D^c}]=0 .
$$
以下允许任意有界紧集，费用可依赖测量区域。可在 $Y$ 上取偶部。定义
$$
 \begin{aligned}
  \mathcal V(A,D)&=\{(z,s):(z+sA)\cap\overline D\ne\varnothing\},\\
  I_D(F)&=\int_{\mathcal V(A,D)} V(z,s)F\,\frac{dz\,ds}{s^2}.
 \end{aligned}
$$
$(z+sA)$ 表 $A$ 先共同伸缩再作水平平移。因为两只集合到平面均有正距，$\mathcal V(A,D)$ 紧，$I_D(F)$ 按二阶取积分，只读正半空间中的紧集。则
$$
       Q(Y,F)=E[Y I_D(F)],\qquad
       Q(Y,Y)\le \mathfrak v(B,D)\|Y\|_2^2,\qquad
       \mathfrak v(B,D)=\int_{\mathcal V(B,D)}\frac{dz\,ds}{s^2}.
                                                                    \tag{1}
$$
两式均由与球无交的项取零得到。若 $G$ 为负侧紧支的居中偶二阶读数，每次平移伸缩仍在球外，故 $Q(Y,G)=0$。于是
$$
      |E[Y I_D(F)]|
        \le \sqrt{\mathfrak v(B,D)}\,\|Y\|_2
                                  \sqrt{Q(F-G,F-G)}.               \tag{2}
$$
这里只在各个成对的正侧或负侧紧集上使用[零频正平方](zero.md#正平方)，故没有要求跨过平面的一大块也有共同的距离余量。

## 一次真实重抽

取
$$
 \begin{aligned}
    B&=\overline D\ \cup\,
             \bigcup_{(z,s)\in\mathcal V(A,D)}(z+sA),\\
    Y&= I_D(F)-E[I_D(F)\mid\mathcal F_{D^c}].
 \end{aligned}
$$
由[球面芽分隔](../aperture/germ.md)，给定外部时，只需以球面芽预测球内读数，原测试使用的球外部分则保持不动。可先对球内外读数的有界乘积作此断言，再以二阶稠密逼近。球面本身的记录可从任意邻域读取。故这份 $Y$ 仍可从 $B$ 读取，严格说可以把 $B$ 换成其任意小的闭增厚，并在 (2) 中相应放大 $\mathfrak v$ 到极限。

给定球外后在内侧另抽独立样本，记两场为 $\Phi,\Phi'$。由 (2) 及条件方差公式，
$$
       \boxed{\quad
         E\left|\int_{\mathcal V(A,D)}
               \{(V(z,s)F)(\Phi)-(V(z,s)F)(\Phi')\}
                                    \frac{dz\,ds}{s^2}\right|^2
                   \le 2\mathfrak v(B,D) Q(F-G,F-G) .
       \quad}                                                       \tag{3}
$$
在左边也可对全部平移和正伸缩积分，因为域外两项相等。

若 $A$ 的直径、高度上界和最低高度倒数以及球 $D$ 的相同三个量都至多 $M\ge2$，则 $\mathfrak v(B,D)\le C M^{14}$。确实 $\mathcal V(A,D)$ 要求 $M^{-2}\le s\le M^2$。每个 $z+sA$ 因与球有交，水平上距球心至多 $C M^3$。$B$ 的高度在 $[M^{-3},M^3]$ 内，故在 $\mathcal V(B,D)$ 内有 $M^{-4}\le s\le M^4$。固定 $s$ 时，水平区域面积至多 $C(M+sM^3)^2$，乘 $s^{-2}$ 积分即得。因而两侧和测试球均有多项式几何余量时，任意负幂的零频近似给任意负幂的局部重抽误差。这里不需要两侧的单个二阶矩也有多项式界。
