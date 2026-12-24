# 秩一铁磁图的对角行列式在正正交域对数凹

**研究推导，待复核。** [磁极点检验](../arrival/puncture.md)所需的一项对数凹性，在允许任意非均权的秩一铁磁图上成立。这里的秩一是整个相互作用去掉对角以前的秩。最近邻图上再加秩一增边不在这一类内。

## 结论

取有限图，固定整数 $N\ge2$，$\kappa=N/2$。给定 $a_i\ge0$，边强度 $J_{ij}=a_i a_j$，$i\ne j$。令
$$
                 P(h)=\mathcal P_J(\operatorname{diag} h)
$$
用[加两维的真空行列式](../arrival/wedge.md#全阶的恒等式)。则 $P>0$ 且
$$
              \boxed{\qquad
                   \nabla_h^2\log P(h)\preceq0,\qquad h\ge0 .
                     \qquad}                                      \tag{1}
$$
特别可在任意固定非负方向取任意正剂量，没有小剂量条件。若图为若干此类图的不交并，按乘积有同一结论。下面只用一枚公共高斯向量。

## 单点的两个函数

令 $\sigma_m$ 为 $m$ 维单位球面概率，记
$$
      f_m(x)=\int e^{\sqrt{2x}\,\omega_1}\,d\sigma_m(\omega)
             =\sum_{j\ge0}\frac{(x/2)^j}{j!(m/2)_j},
            \qquad x\ge0,
$$
其中 $(m/2)_j$ 是上升阶乘。置
$$
       U_i(s)=f_{N+2}(a_i^2 s),\qquad
       r_i(s)=s U_i'(s)/U_i(s).
$$
$\log U_i$ 和 $r_i$ 在 $s\ge0$ 都凹，$r_i\ge0$。由[单点的负实根逼近](../../continuity/cone-source.md#单点逼近)，$U_i$ 为 $\prod_j(1+\lambda_j s)$ 在复紧集上一致的极限，$\lambda_j\ge0$。每个因子对两函数分别贡献 $\log(1+\lambda_j s)$ 和 $\lambda_j s/(1+\lambda_j s)$，故得所说性质。还会用到
$$
         (\kappa+r_i)U_i=\kappa f_N(a_i^2 s),\qquad
           [(\kappa+r_i)U_i]'=\tfrac12 a_i^2 U_i .                \tag{2}
$$
这由级数直接求得。

## 取出可能变号的因子

写 $d_i=h_i/2,\ D_i=\kappa+r_i+d_i$。有与 $h$ 无关的常数 $c>0$ 使
$$
   P(h)=c\int_0^\infty e^{-s}s^\kappa
           \prod_i(U_i D_i)
               \left(1-\sum_i\frac{a_i^2}{2D_i}\right)ds .        \tag{3}
$$
为证 (3)，在[径向配分](../arrival/wedge.md#全阶的恒等式)中保留耦合对角 $a_i^2$，则两份配分都多出同一个常数。确实在一般平方半径 $q_i$ 上多出 $\exp(\sum_i a_i^2 q_i/2)$，移过微分算子
$\operatorname{diag}(2\partial_{q_i})-aa^{\mathsf T}+\operatorname{diag}h$
恰抵掉 $aa^{\mathsf T}$ 的对角。给 $N+2$ 维球面图的边作用配一枚标准高斯向量 $G$，
$$
 \exp\!\left(\tfrac12\left|\sum_i a_i\sqrt{q_i}\,\omega_i\right|^2\right)
       =\mathbb E_G\exp\!\left(\sum_i a_i\sqrt{q_i}\,G\cdot\omega_i\right).
$$
取 $s=|G|^2/2$，则径向配分在积分内成为常数乘
$\prod_i q_i^\kappa U_i(q_i s)$，积分权为 $e^{-s}s^\kappa ds$。上述行列式对每个 $\partial_{q_i}$ 至多一次，故作用后取 $q_i=1$，等于把原乘积再乘
$$
            \det(2\operatorname{diag}D-aa^{\mathsf T})
                 =\prod_i(2D_i)\left(1-\sum_i a_i^2/(2D_i)\right).
$$
微分可移入积分，因为固定图上各函数及所用导数在 $\mathbf1$ 的邻域至多付多项式乘 $\exp(C\sqrt{s})$。即得 (3)。当 $\sum_i a_i^2>N$、$h=0$ 时括号在 $s$ 靠近零处为负，不能对它直接取对数。

## 分部积分与联合凹性

令 $V(s)=\prod_i U_iD_i$。由 (2)，
$$
              V'=V\sum_i\left(\frac{a_i^2}{2D_i}
                                 +\frac{d_i r_i}{sD_i}\right).
$$
因此 (3) 中的 $V-V'$ 部分可分部积分。两端的 $e^{-s}s^\kappa V$ 均趋零，得到
$$
 \boxed{\quad
       P(h)=c\int_0^\infty e^{-s}s^{\kappa-1}
              \prod_i U_iD_i\, A\,ds,\qquad
               A=\kappa+\sum_i\frac{d_i r_i}{D_i}.
               \quad}                                               \tag{4}
$$
在 $s>0,h\ge0$ 上有 $A\ge\kappa$。下面的点表示沿 $(s,h)$ 的任意直线取导。写 $z_i=\dot D_i/D_i$，则 $\ddot D_i=\ddot r_i\le0$。由
$$
       \frac{d_i r_i}{D_i}=d_i-\frac{\kappa d_i+d_i^2}{D_i}
$$
和 $\ddot d_i=0$，
$$
 \begin{aligned}
   \frac{d^2}{d\lambda^2}\frac{d_i r_i}{D_i}
     &=\frac{-2(\dot d_i-d_i z_i)^2
                 +2\kappa z_i(\dot d_i-d_i z_i)}{D_i}
               +\frac{(\kappa d_i+d_i^2)\ddot r_i}{D_i^2}\\
     &\le\frac{\kappa^2}{2D_i} z_i^2\le \frac{\kappa}{2} z_i^2 .
 \end{aligned}
$$
这里 $\lambda$ 是所取直线的参数。除以 $A$ 可知 $\frac{d^2}{d\lambda^2}\log A\le\frac12\sum_i z_i^2$。另一方面 $\frac{d^2}{d\lambda^2}\log D_i\le-z_i^2$，且 $s^{\kappa-1}e^{-s}$ 与各 $U_i$ 对数凹。因此 (4) 的被积式关于 $(s,h)$ 联合对数凹。对 $s$ 取边缘保留对数凹性，由 Prékopa 定理得到 (1)。也可直接用一维分位数变换，见下段。

取两端的 $h_0,h_1$ 及其在 (4) 中的被积式 $p_0,p_1$，各自积分 $Z_0,Z_1$。令 $T$ 为把 $p_0/Z_0$ 送到 $p_1/Z_1$ 的递增分位数变换，$T'=p_0 Z_1/(Z_0 p_1(T))$。对 $0<\theta<1$，在中间参数的积分里作变量代换 $s\mapsto(1-\theta)s+\theta T(s)$。由联合对数凹性及 $(1-\theta)+\theta T'\ge (T')^\theta$，所得积分至少
$$
             \int_0^\infty p_0^{1-\theta}p_1(T)^\theta
                               (T')^\theta ds
                       = Z_0^{1-\theta}Z_1^\theta .
$$
