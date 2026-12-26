# 给定长侧壁后的旋转余项

**研究推导，待复核。** 用[真实长侧壁](wall.md)的 $W,p,\ell,r,u^\pm$，以及[中间一段流](double.md#乘积公式)和[薄方柱](slim.md)的 $\sigma,\mathcal I,B(L,d)$。下文 $d\le k<2d$，一切期望包括壁在真实态的分布。记
$$
     \tau^-=a(J z)\cdot\mathbb E[S_k\mid z,W],
       \qquad
     \tau^+=b(J z)\cdot\mathbb E[S_{k+1}\mid z,W].
$$
这里不固定任一张端面。则逐割、逐 $t$ 有
$$
       \mathbb E[(\tau^-)^2+(\tau^+)^2]\le C L\log(2L).
                                                                   \tag{1}
$$
因此只给壁后记录密度 $p$ 的角得分 $(J z)\cdot\nabla\log p=\tau^-+\tau^+$ 也有此界。保留分开的两项使得后面可只向其中一边作分部。

## 单侧几何延拓

把 $\tau^-$ 的自旋积分写在给定 $z,W$ 的柱上。此时割的纵边已经去掉，代之以两个端点上分别与 $az,bz$ 点乘的项。取 $m(x)$ 为点到横截面外的最近步数。在左边 $j\le k$ 各层给转速
$$
       \phi(x,j)=\left(1-\frac{k-j}{m(x)}\right)_+
                   \quad(x\in D),
$$
其它处给零。在柱内旋转自旋而不动记录，所得一阶恒等式恰把 $\tau^-$ 写作除本道割外、以 $\nabla\phi$ 为系数的真边流总和的条件均值，符号取决于边方向约定。因 $\phi$ 在柱的第 $k$ 层为一，唯独左端点乘项有导数 $-a(J z)\cdot S_k$。其余导数为真实边流，含与墙相连的边。

每根竖柱除去割边的竖差及所连横差的平方和至多 $C/m(x)$，因为相邻的 $m$ 至多相差一，差分只在 $k-j\le m(x)+1$ 非零。所有点合计至多 $C L\log(2L)$。还原 $W,z$ 的真实平均，由条件收缩和[真流协方差的算子上界](../../continuity/pressure-stiffness.md#二局部方差恢复及频率上界)得到 (1) 的左项，右边反读相同。这里也可对照[条件角得分的两侧估计](../nullcone/speed.md#角度得分)。

## 只在两端的 Fisher 矩阵上计价

在每个 $W,k,t$ 取任意实反对称矩阵场 $H(z)$，对 $z$ 光滑，对参数可测，逐表至一阶导数至多多项式增长。置
$$
     R=J z-\delta_p H,\qquad
     (\delta_p H)_i=-p^{-1}\sum_j\partial_j(pH_{ij}),\qquad
     Q^\pm=\mathbb E[u^\pm(u^\pm)^{\mathsf T}\mid z,W].
$$
令 $\overline{\mathbb E}$ 包括在 $d$ 道割和 $-1\le t\le1$ 上均匀平均。则
$$
  \boxed{\begin{aligned}
      B(L,d)&\lesssim\sqrt{\frac{d\log(2L)}{L}}
              +\frac{\sqrt d}L\left(
                 \sqrt{\overline{\mathbb E}\,R^{\mathsf T} Q^- R}
                 +\sqrt{\overline{\mathbb E}
                            \operatorname{Tr}(Q^- H Q^+ H^{\mathsf T})}
                               \right),\\
      \overline{\mathbb E}\operatorname{Tr}(Q^-+Q^+)
                &\lesssim
              \left(\frac{L^2}{d^2}+\frac{L\log(2d)}d\right)\log^2(2d).
  \end{aligned}}                                                     \tag{2}
$$
允许将第一行 $Q^-$ 单独出现的一处改成 $Q^+$，还可逐表选两者中较小的**条件积分**。第二行就是[端面熵 (1)](wall.md)。

事实上按[整面流的计算](double.md#乘积公式)，
$$
   -\mathbb E[\mathcal I_k\mid\sigma]
       =\mathbb E[\tau^-+(J z)\cdot u^-\mid W,S_0,S_{3d}]
       =\mathbb E[\tau^-+R\cdot u^-+
                       (u^-)^{\mathsf T}H u^+\mid W,S_0,S_{3d}].
$$
第一步在左侧半积分中把无端面与固定端面的对数梯度补回，第二步对 $r\nabla\ell$ 分部，Hessian 项消去。条件 $W,z$ 下两条创新独立，故两项的平方均值即为 (2) 中两个被开方量。用 (1)、Cauchy 和三角不等式即得。反读可改成 $Q^+$。选取方向只需在固定 $W,k,t$ 后决定，不可随 $z$ 逐点切换分部方向。

也可把第一行括号改为两个被开方量之和的平方根，因为 $u^+,u^-$ 在给定 $z,W$ 后各自均值为零，两项正交。若用一致 $\|H\|_{\rm op}\le K$，还可先用一次绝对矩，得到直接的标量版本
$$
       B(L,d)\lesssim
        \sqrt{\frac{d\log(2L)}L}
        +\frac{\sqrt d}L\sqrt{\overline{\mathbb E}\,R^{\mathsf T}Q^-R}
        +K\left(\frac L{d^{3/2}}+\frac{\log(2d)}{\sqrt d}\right)
                        \log^2(2d).
$$
因此在 $L\asymp d^{1+\epsilon}$、$0<\epsilon<1/2$，若同时做到 $K\le d^{1/2-\epsilon-\delta}$ 和 $\overline{\mathbb E}\,R^{\mathsf T}Q^-R\le L^2d^{-1-\delta}$，$\delta>0$，则[体化学势增压](slim.md)有严格超过二次的幂界。这里并未建立这种矩阵场。特别 (1) 只控制 $\delta_p(Jz)$ 这份标量，不能代替对 $R$ 在 $Q^-$ 上的估计。
