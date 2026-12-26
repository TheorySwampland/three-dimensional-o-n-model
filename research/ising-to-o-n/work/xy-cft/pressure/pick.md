# 纵向预测的角变化与横向的一点响应

取[带号纵向记录](longitudinal.md)的同角铁磁 XY 图，允许已经给出若干带号纵向真值或逐点纵向高斯报告。固定这份记录，用 $\mathbb E_\alpha$ 表示两端同转 $\alpha$ 的后验。在任一点 $i$ 写
$$
 \begin{aligned}
     x_i(\alpha)&=\mathbb E_\alpha X_i,\qquad
     y_i(\alpha)=\mathbb E_\alpha Y_i,\qquad
     b_i=y_i'(0)=\mathbb E_0[Y_iY_h],\qquad h=u+v,\\
     D_i&=x_i''(0)=\operatorname{Cov}_0(X_i,Y_h^2-X_h).
 \end{aligned}
$$
本文中 $b_i$ 为响应，不表示单点振幅。以下为研究推导，待复核。

## 一个圆盘中的两项变化

记 $r_j$ 为[记录似然 (1)](longitudinal.md#角度似然的实零点)关于 $z=1-\cos\alpha$ 的实零点，$B=\sum_j r_j^{-2}$。有
$$
 \boxed{\begin{aligned}
  |x_i(\alpha)-x_i(0)|^2+y_i(\alpha)^2
     &\le 2\tan(\alpha/2)b_i y_i(\alpha),\quad 0<\alpha<\pi,\\
              |D_i|^2&\le b_i^2(1+2\sqrt B),\qquad b_i\ge0 .
 \end{aligned}}                                                       \tag{1}
$$
第一行是以 $(x_i(0),\tan(\alpha/2)b_i)$ 为圆心，$\tan(\alpha/2)b_i$ 为半径的圆盘。没有记录时 $b_i=\mathbb E X_i$，两行均取等。

**证明。** 置 $w=\tan(\alpha/2)$。在 $\Re w>0$ 中
$$
           1-\cos\alpha=\frac{2w^2}{1+w^2},\qquad
           \sin\alpha=\frac{2w}{1+w^2}.
$$
此时 $\sin\alpha\pm\mathrm i\cos\alpha$ 实部为正。由双荷稳定多项式逼近，
$$
               P(w)=y_i(\alpha)+\mathrm i x_i(\alpha)
$$
实部非负，因它是配分对一个荷变量的两倍对数导数。在右半平面内每个逼近多项式的对数导数实部非负，复紧集极限和零场处的极限保持此性。固定了 $X_i$ 的点用 $\partial_{k_i}$ 对数导数再加纯虚常数。若实部恒为零则为常数，两式显然成立。否则对右半平面到自身的映射 $P$ 用 Schwarz–Pick，两点取 $w>0$ 和 $\epsilon>0$。有
$$
  \frac{|P(w)-P(\epsilon)|^2}{\Re P(w)\Re P(\epsilon)}
       \le\frac{(w-\epsilon)^2}{w\epsilon}.
$$
因 $P(0)=\mathrm i x_i(0)$，$P'(0)=2b_i$，令 $\epsilon\downarrow0$ 即得第一行。

再证明一个给出第二行的精确表示。有非负测度 $\rho_i$，总质量 $b_i$，支撑在
$$
                  \{1,-1\}\cup\{\xi:\xi^2=1-2/r_j\text{ 对某个 }j\},
$$
使得
$$
       P(w)-P(0)=2\int\frac{w}{1-\mathrm i\xi w}\,d\rho_i(\xi).
                                                                    \tag{2}
$$
可直接在上述稳定多项式逼近中证明。先代入所有实纵场和转角，取足够大的截断阶，使零角分母非零。在虚 $w$ 轴上，除有限多个例外点外，横向输入纯虚、纵向输入实，故 $P$ 的有理逼近 $P_n$ 在该轴上为纯虚。这用到转角变号时横向期望变号、纵向不变，也可由实系数及同时交换两荷变量得到。若有固定纵向点，去掉它的非零指数因子再用同一论证。零场处稳定性由 Hurwitz 保持，若担心 $P_n$ 的对数导数在某个点未定义，则先对所有 $h_i$ 加小正数再令其趋零，零角分母非零排除恒零。

关于虚轴反射，$P_n$ 的所有有限极点都在该轴上，且由实部非负，每个极点都简单、留数非负。多项式部分至多一次，线性系数非负，同样只须沿右半平面的各射线趋于无穷。于是 $P_n(w)-P_n(0)$ 是 (2) 形式，极点 $\mathrm i s$ 对应 $\xi=-1/s$，线性项对应 $\xi=0$，总质量等于 $P_n'(0)/2$。零点附近分母一致非零使所有这些测度支撑一致有界。有限图实角 $\pi$ 的分母也非零，故充分高截断时在无穷远附近 $P_n$ 无极点，亦没有线性项。沿子列取测度弱极限即可。极点聚点只能是 $w=\pm\mathrm i$ 或满足 $2w^2/(1+w^2)=r_j$，因其余点有复邻域上的分母一致收敛。这证明所列支撑及 (2)。

在零处比较二次项，
$$
                  D_i=\int\xi\,d\rho_i(\xi).
$$
支撑上 $|\xi|^2\le1+2\sqrt B$，得到 (1) 第二行。还可由 (2) 在实轴取实部得到
$$
    \frac{2w b_i}{1+(1+2\sqrt B)w^2}\le y_i(\alpha)\le 2w b_i .
                                                                    \tag{3}
$$
特别取 $w=(1+2\sqrt B)^{-1/2}$，有 $b_i\le\sqrt{1+2\sqrt B}$。这一项在报告值中逐份成立。

## 揭示纵向坐标时的一阶充分条件

回到标准柱无界曲率纪录，在真中面 $J$ 上逐步读
$$
            U_i(t)=tX_i+W_i(t),\qquad i\in S\subset J,
                       \quad 0\le t\le l .
$$
$W_i$ 独立标准 Brownian，$l$ 允许随柱任意改变。记 $\mathcal A_t$ 为已读资料，上节的 $A_t,B_t,b_i(t),D_i(t)$ 都取这份记录，$A_t$ 是[角二阶得分](longitudinal.md#角度似然的实零点)。所有取样按零角。若
$$
   \boxed{\qquad
           \frac1T\int_0^l\sum_{i\in S} b_i(t)^2\,dt
                                   \longrightarrow0\quad\text{依概率},
        \qquad}                                                       \tag{4}
$$
则给定 $\mathcal A_l$，中面角似然路径的条件律依概率趋于[无条件的正态路径](longitudinal.md#一项检验决定整条局部似然)。反过来，如果该收敛失败，则有固定 $\epsilon>0$ 及子列，使以至少 $\epsilon$ 的概率，上式积分至少为 $\epsilon T$。$b_i(t)$ 本身是非负鞅，且 $\mathbb E b_i(t)=\mathbb E X_i$，不要求以它的无条件均值替代二阶量。

事实上零角下的创新 $\widehat W_i(t)$ 给
$$
   dA_t=\sum_{i\in S}D_i(t)\,d\widehat W_i(t),\qquad
                  B_t=A_t^2-L_t''(0) .
$$
这里 $L_t''$ 按变量 $z$ 求导。它是零角完整似然二阶导数给定 $\mathcal A_t$ 的预测，故为鞅。于是 $B_t$ 是非负次鞅，$\mathbb E B_l=\mathbb E A_l^2\le C T^2$ 由[(2)](longitudinal.md#一项检验决定整条局部似然)。次鞅极大不等式给 $\sup_{t\le l}\sqrt{B_t}/T$ 依概率有界。因此
$$
  \frac{\langle A\rangle_l}{T^2}
    \le\left(\frac1T+\frac2T\sup_{t\le l}\sqrt{B_t}\right)
                      \frac1T\int_0^l\sum_{i\in S}b_i(t)^2\,dt .
$$
由 (4)，在二次变差达到 $\eta T^2$ 时停下，再令 $\eta\downarrow0$，得 $A_l/T\to0$ 依概率。从[二阶得分逼近](longitudinal.md#一项检验决定整条局部似然)得到结论。$b_i$ 的非负性由 (1)，鞅性由条件期望，均值由共同旋转。

这里的充分条件没有将 $l$ 送到无穷的统一保证。对于固定格图，即使已知 $X_i$ 真值，横向响应仍可能非零，因而单用 (4) 并不适合处理最后的无限精度尾。
