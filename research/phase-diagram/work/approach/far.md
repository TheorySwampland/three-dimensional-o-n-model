# 不假设活动磁化率有界时，控制原位虚拟横轴

研究推导，待复核。取[熵费用](cost.md)的三、四分量真实图，$h>0,\ q\ge0$。写 $K(x)=E_q X_0X_x$，$z=\kappa/\gamma$，
$$
    W(x)=\Pi_{0x} z^D,\qquad F=K(0)-W(0),\qquad
      b_0=E_0(Z_0^2-X_0^2)\asymp b .
$$
三分量的 $W$ 仍只在标记路上换色。取任意偶周期聚点，$\lambda$ 为 $K$ 的零频原子，故 $2\lambda\le\mathcal M(\gamma,\kappa,0,h)^2$。以下对局部量沿同一子列，$F,d$ 可取上极限。令
$$
          D_4=h^{-2},\qquad
          D_3=h^{-2}\big(1+q^2/h^2\big).
$$
假定 $0<h\le1$，普通键在固定正紧段。对 $0<\epsilon<1$，有
$$
 \boxed{\begin{aligned}
       F&\le\epsilon b_0+
               C_\epsilon q\big[D_N^{1/3}+D_N^{3/5}\lambda^{4/5}\big],\\
       d&\le C q b_0+
               C q^2\big[D_N^{1/3}+D_N^{3/5}\lambda^{4/5}\big].
 \end{aligned}}                                                    \tag{1}
$$
四分量可去掉 $\epsilon b_0$ 并取固定常数。特别在整个无活动磁化相乃至边界处，只要 $\lambda=0$，就不需要知道 $\chi_q$ 是否有限。

## 一条衰减段以两种方式支付

在有限周期将 $1-z^D$ 写成各步之后的 $z$ 幂之和乘 $1-z$，在该步切开。得
$$
            F=q\sum_{i\sim j\ \text{有向}} C_{ij},
      \qquad
          0\le C_{ij}\le \min\{C p_i,\ W(j)\}.                     \tag{2}
$$
这里 $C_{ij}$ 为 $X_0X_iY_0Y_j$ 的实配对，给唯一 $Y$ 标记段乘 $z^{D_Y}$。去掉乘子再按[实标签移动](triangle.md#沿路长度的二阶矩)给第一上界，这一移动不作用于带衰减的图。为取第二上界，给定两块半径，先读条件活动圆周的 $Y$ 开路。按[指定链的实际时间](../../../ising-to-o-n/work/non-gaussianity/traceaxis/active.md#普通链的绝对时间)，剩下的 $X_0 X_i$ 在余图上的均值至多一。路径的因子 $z^{D_Y}$ 始终保留，再积分半径，正给 $W(j)$。同点、相邻或重访时使用相同的端停留时间。

对给定的 $R\ge1$，先保留 $|j|\le R$。在体积极限中，由 $p_i\le K(i)^2$ 及[去掉常数项的反射估计 (2)](../stream/slide.md#先去掉可能存在的常数项)有
$$
        \limsup_L F\le C q\left[
               R+\lambda^2 R^3+\limsup_L\sum_{|j|>R} W(j)\right] .
                                                                    \tag{3}
$$
这里 $R$ 可随参数选，取体积极限时固定。

## 实际横轴与虚拟横轴的远处

四分量时 $W(x)=E_q W_0 W_x$ 为另一被动轴的真实二点。只在被动平面内变换真实场的方向，普通键在这个平面内同强。由[沿格轴的转角等式 (5)](../disorder/stiff.md#单个频率)的首式，舍去非负的角流方差，取最小非零周期频率得
$$
               h^2 \sum_x |x|^2 W(x)\le C .
$$
故尾项至多为 $C D_4/R^2$。式 (3) 对 $R$ 优化即得四分量结论。

三分量不引入虚构自旋。取 $1\le A\le R$，在[场路的虚角熵 (3)–(5)](entropy.md#一份未加活动标签的图)中把频率测试放大到振幅 $A$，频率仍只到 $C/R$。邻点差一致有界，所以同一复转动的右端为 $C V A^2/R^2$。在左端用
$$
        \log\cosh(A y)\ge c A y^2,\qquad |y|\le2 .
$$
确实 $A|y|\le1$ 时用二次下界，其余用一次下界。对相位、方向和频率平均，仍由真实场路给
$$
                \sum_{|x|>R} W(x)
                     \le C h^{-2}(d/A+A/R^2).                      \tag{4}
$$
此式在周期上直接成立，$R\ge L/2$ 时平凡。

由[熵费用的证明](cost.md#把单点变化送到键能)在未放大 $F$ 前有
$$
                      d\le C q(b_0+F+q).
$$
在 (3)–(4) 取 $A=C_\epsilon(1+q^2/h^2)$，常数充分大，于是右侧出现的 $F$ 项可吸收，另一个 $b_0$ 项至多 $\epsilon b_0$，$q$ 项由 $q R$ 支付。得到
$$
         F\le\epsilon b_0+
                 C_\epsilon q(R+\lambda^2 R^3+D_3/R^2),
                  \qquad R\ge A .
$$
若 $A$ 太大而限制了最优 $R$，可在 $qD_3^{1/3}$ 有固定正底时直接用 $F\le1$。其余情况下 $A\le C_\epsilon D_3^{1/3}$。若 $q D_3^{3/5}\lambda^{4/5}$ 也有固定正底，仍直接用一。否则取
$$
              R\asymp_\epsilon
                      \min\{D_3^{1/3}, (D_3/\lambda^2)^{1/5}\}.
$$
下面核对第二项的门槛。写 $a=1+q^2/h^2$。在 $q\ge h$ 时，$D_3\asymp a^2/q^2$。由 $qD_3^{1/3}\le1$ 得 $a\lesssim q^{-1/2}$，故 $a\lesssim D_3^{1/3}$。由 $qD_3^{3/5}\lambda^{4/5}\le1$ 又有 $(D_3/\lambda^2)^{1/5}\ge\sqrt{q D_3}\gtrsim a$。在 $q<h$ 时 $a\le2$，两项本来均不小于一。因而增大常数即可使 $R\ge A$。这就得到 (1) 首式，代回熵式即为第二式。

## 在可能的窄相界两侧

沿 $h\downarrow0,\ q L_*\to0$ 的任意序列，若 $\lambda\le C D_N^{-1/3}$ 且
$$
         m\ge c h^{1/21}\quad(N=4),\qquad
         m\ge c h^{1/27}\quad(N=3),
$$
则在不假定活动磁化率上界的情况下，
$$
              F=o(b_0),\qquad d=o(hm).
$$
确实 $L_*\asymp b_0/(hm)$，$b_0\ge m^4$，所以 $q=o(h/m^3)$。四分量 $qD_4^{1/3}/b_0=o(h^{1/3}m^{-7})$。三分量 $D_3^{1/3}\le C h^{-2/3} m^{-2}$，多付 $m^{-2}$。先按参数取极限再送 $\epsilon$ 到零。若在活动无序一侧，$\lambda=0$ 自动满足。对已经有序的图，需要额外的小原子条件，(1) 本身则始终适用。
