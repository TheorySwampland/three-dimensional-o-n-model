# 按作用范围分块的可和性传播

**研究推导，待复核。** 结合[有限程增键](compact.md)使用。任意有限 $N\ge2$。取 $\beta\notin\mathcal D_N$，以原最近邻模型为起点。在偶环面 $L$ 上，另取平移不变的非负对称表 $J(x)$，$x$ 表示模 $L$ 的位移，允许 $J(0)>0$。对某个 $R\ge1$，设 $r=\min(R,L)$，
$$
              J(x)\le C_0 r^{-3}e^{-c_0 d(x,0)/r},                   \tag{1}
$$
其中 $d$ 是环面无穷范数距离，$C_0,c_0>0$ 固定。将自旋分成 $s=(X,V)$，$X$ 为第一坐标。在指数中加
$$
 \frac{\lambda}{2}\sum_{x,y}
     \big[J(x-y)X_x X_y+V_x^{\mathsf T}T(x-y)V_y\big],
 \qquad \|T(z)\|_{\rm op}\le J(z),\qquad T(-z)=T(z)^{\mathsf T}.      \tag{2}
$$
有 $\epsilon>0,c>0,C<\infty$，**一致于 $R$ 及 $L$**，当 $0\le\lambda\le\epsilon$，
$$
          \boxed{\qquad
            \sum_x e^{c d(x,0)/r}\,\langle X_0 X_x\rangle_\lambda
                              \le C .
            \qquad}                                                 \tag{3}
$$
各项非负。固定 $R$，若表来自无限格满足同一指数包络的核的周期化，则体极限中没有平移不变纵向磁化。常数允许依赖 $C_0,c_0,N$ 及 $\beta$，也可在 $\mathcal D_N$ 外的紧子集上一致取。特别包括[立方块自卷积](compact.md)及[乘积核](range.md)，对角保留或去掉均可。周期化保持 (1)，因为当 $R\le L$ 时最近的有限个像以外是几何尾，当 $R>L$ 时总和至多 $C L^{-3}$。

## 四阶微分

记 $G(x-y)=\langle X_x X_y\rangle_\lambda\ge0$，$P=\sqrt G$ 按元素取平方根。第一坐标的符号给定 $V$ 后是铁磁 Ising。对角项可减去常数后写成负半定的横向二次项，故[锥稳定和四边圈界](../disorder/stable.md#实稳定多项式的两个局部界)均适用。那里关于有限图的锥稳定与四阶微分并未用最近邻假设。二点绝对值由第一轴二点控制，见[保留一根轴](../../../ising-to-o-n/work/continuity/last-axis.md)。于是
$$
       |\partial_\lambda G|
           \le C_N\big[ G*J*G+ P\,\big(P*(JP)*P\big)\big].          \tag{4}
$$
$*$ 表示环面卷积，其余为逐点积。确实，对外点 $x,y$ 和键端 $u,v$ 求协方差。两种跨组配对各由 $G(x-u)G(v-y)$ 或交换 $u,v$ 后的式子控制。四阶累积量的圈若含 $xy$，另一边必含 $uv$，给出第二项。余下的圈用
$$
      P(x-u)P(u-y)P(y-v)P(v-x)\le
         \tfrac12 \big[G(x-u)G(v-y)+G(x-v)G(u-y)\big].
$$
这也处理 $u=v$。

取 $\gamma>0$ 充分小，置
$$
       g(x)=G(x)e^{\gamma d(x,0)/r},\qquad p=\sqrt g,\qquad
       j(x)=J(x)e^{\gamma d(x,0)/r}.
$$
用三角不等式，(4) 对 $g,p$ 仍成立，只将第一项的 $J$ 换成 $j$。第二项的外部因子 $P$ 支付一半指数，另三条边所构成的路支付另一半，故中间仍用 $Jp$。

## 分块

将每轴周期分成长度介于 $r/3$ 和 $2r$ 的连续区间，做成直积块。任意三个块的模和至多碰到常数个块。写 $B_1+B_2+B_3\sim B$ 表示此和与 $B$ 相交。记
$$
       z_B(t)=\sup_{0\le\lambda\le t}\|p_\lambda\|_{\ell^2(B)},
       \qquad y_B=\|j\|_{\ell^1(B)}^{1/2},
       \qquad Z(t)=\sum_B z_B(t).
$$
由 (1) 得 $\sum_B y_B\le C$。初值 $Z(0)\le C_1$ 一致，因为[可和区的原模型指数界](../disorder/stable.md)给出单点平方根的带权可和性，取 $\gamma$ 也小于该衰减率。

对 (4) 的带权形式在 $B$ 内求和，再对 $\lambda$ 积分到任一 $\lambda'\le t$。写 $z_i=z_{B_i}(t)$，$y_i=y_{B_i}$。得到
$$
  z_B(t)^2\le z_B(0)^2+
          C t\sum_{B_1+B_2+B_3\sim B} z_1^2 y_2^2 z_3^2
        + C t z_B(t)\sum_{B_1+B_2+B_3\sim B}z_1 z_2 z_3 .           \tag{5}
$$
第一项卷积在每块用一范数。第二项先对外部因子用 Cauchy，再对卷积用 Young。具体地，在三个输入块上分别有
$$
   \|p\|_{\ell^1(B_1)}\le C r^{3/2}z_1,\qquad
   \|Jp\|_{\ell^1(B_2)}\le C r^{-3/2}z_2,\qquad
   \|p\|_{\ell^2(B_3)}\le z_3.
$$
两种范围代价正好抵消。解 (5) 的二次不等式，平方和的根用绝对和上界，再对输出块求和。得到
$$
                Z(t)\le C_1+C\sqrt t\, Z(t)^2+C t Z(t)^3 .
$$
在每个有限环面上 $Z$ 连续，故 $t\le\epsilon$ 时 $Z(t)\le2C_1$，$\epsilon$ 可一致选取。这就给出 (3)。

## 体磁化

第一轴齐次实场的 Lee–Yang 乘积给每点增压上界 $h^2\sum G/2$。固定 $R$ 时指数可和性保证体压强存在，送体积无穷后零点右导数为零。或直接把任意平移不变 Gibbs 态在大盒外条件化，按 Jensen 比较场增压，跨界项除体积后消失。证明只用有限体积零场的四阶导数和初值估计。若最初还带有[稳定定理](../disorder/stable.md)允许的平移不变最近邻及单点小扰动，取同一强轴即可沿用。

这里 (1) 保证新增强度按其作用范围铺开。仅有 $\sum J\le C_0$ 时，第二项的两种块范数一般不能如此配合，本文没有把 (3) 断言推广到任意稀疏远边。
