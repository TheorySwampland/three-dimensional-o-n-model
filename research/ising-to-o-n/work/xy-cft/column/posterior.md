# 给定真纵色时横色逐点报告的全强度熵

**原格推导，待复核。** 本页给定 XY 图的**全部**真纵坐标。对横色逐点报告，相对纯噪声的两向熵和全部负阶密度矩只付条件二点的平方和，不要求平方和很小。正阶矩另有一个算子范数门槛。将来若只给一部分纵色记录，仍须对未读的幅度取平均；[横色实稳定估计](stable.md)适用于后者，但有小量门槛。

## 逐点模型

取有限铁磁 XY 图，允许任意实纵场，给定每点第一坐标 $X_i=x_i$。于是
$$
          Y_i=r_i\sigma_i,\qquad r_i=\sqrt{1-x_i^2}
$$
且 $\sigma$ 为零场 Ising，耦合 $J_{ij}r_i r_j$。可从此零场 Ising 模型直接起步，$r_i$ 非负任意。取 $\lambda_i\ge0$，令
$$
       U_i=\lambda_i Y_i,\qquad Z_t=\sqrt t\,U+G,\quad
           K=E[UU^{\mathsf T}],\quad S=\|K\|_{\rm HS},
               \quad M=\|K\|_{\rm op},
$$
$0\le t\le1$，$G$ 为独立标准高斯，律为 $\gamma$。记 $p_t=d\mathcal L(Z_t)/d\gamma$，$P=\mathcal L(Z_1)$。所有期望、密度均在给定 $x$ 后读取。则
$$
 \boxed{\begin{aligned}
      D(P\Vert\gamma),\ D(\gamma\Vert P)
             &\le S^2/4,\\
      \log\int p_1^s\,d\gamma
             &\le s(s-1) S^2/4 \qquad(s<0),\\
      \log\int p_1^s\,d\gamma
             &\le \frac{s(s-1) S^2}{4(1-sM)}
                               \qquad(s>1,\ sM<1).
 \end{aligned}}                                                     \tag{1}
$$
$M$ 可以比 $S$ 小得多。若逐点读后再用任何私有通道，纯噪声作相同处理，所有上盖都由数据处理保留。

## Hessian 及两种参考

置 $F_t=\log p_t$，则
$$
 \nabla F_t(z)=\sqrt t\,E[U\mid Z_t=z],\qquad
            \nabla^2 F_t(z)=t\operatorname{Cov}(U\mid Z_t=z).
$$
由于 $\sum_i U_i^2$ 是确定数，给定 $Z_t=z$ 的符号仍为同一张 Ising 图，只多出逐点实场。故由[任意实场下的有场协方差上界](../../walsh/finite/separator.md#带删除增量的加强式)及符号 FKG，逐项
$$
               0\le(\nabla^2 F_t(z))_{ij}\le t K_{ij} .
$$
这一比较使用 [Ding、Song、Sun 的实场定理](https://arxiv.org/abs/2107.09243)。因而 Hessian 的 Hilbert–Schmidt 范数至多 $tS$，算子范数至多 $tM$；后者在二次型中先逐坐标取绝对值。未由逐项上界推出矩阵序。

对 $s<0$ 或 $s>1,\ sM<1$，用 $p_t^s$ 倾斜 $\gamma$ 再归一，记新律为 $\nu_{s,t}$。其负对数 Hessian 至少是 $(1-s_+ t M)I$，故 Poincaré 常数至多为该系数的倒数。可直接用标准凸势的扩散验证：同一 Brownian 驱动、漂移为负势梯度的两起点距离在时间 $u$ 后至多为原距离乘 $e^{-(1-s_+tM)u}$。相应半群的梯度由同一衰减乘半群作用于原梯度模控制，对平稳方差沿时间求导并积分至无穷即得。这里漂移全局 Lipschitz，势强凸，平稳律的二阶矩和所用导数均有限。由对称性 $E_{\nu_{s,t}}\nabla F_t=0$，所以
$$
           E_{\nu_{s,t}}|\nabla F_t|^2
                     \le \frac{t^2 S^2}{1-s_+ t M}.                \tag{2}
$$

对密度直接求导，或对较高精度应用高斯降级，得
$$
       \partial_t p_t=-\frac1{2t}(\Delta-z\cdot\nabla)p_t,\qquad
       \partial_t\log\int p_t^s d\gamma
                   =\frac{s(s-1)}{2t}E_{\nu_{s,t}}|\nabla F_t|^2 .
$$
有限图各信号有界，且 $p_t$ 是有限正高斯平移的密度，分部积分、固定幂次及 $t\downarrow0$ 的极限均可用高斯尾控制。将 (2) 积分得 (1) 的两份幂矩，负阶除以 $-s$ 后令 $s\uparrow0$ 得反向熵。

## 真报告的熵

在真实输出下不需要 $M<1$。用相同方差参数把报告耦合成 $R_t=t U+B_t$，$B_t$ 为标准 Brownian。$R_t/\sqrt t$ 与 $Z_t$ 同律，$R_t$ 是到时间 $t$ 全路径的充分统计量。$m_t=E[U\mid R_t]$ 为鞅，由高斯似然求导得到
$$
       dm_t=\operatorname{Cov}(U\mid R_t)
                             (dR_t-m_t\,dt) .
$$
具体用权 $\exp(R_t\cdot U-t|U|^2/2)$ 写分子和分母再用 Itô 商法则即可。括号内的创新为二次变差矩阵为单位阵乘 $dt$ 的鞅微分。因此
$$
         E|m_t|^2=\int_0^t
                     E\|\operatorname{Cov}(U\mid R_a)\|_{\rm HS}^2\,da
                                     \le t S^2 .
$$
在上一节的幂矩导数中对 $s$ 在一处求导，得到
$\partial_t D(p_t\gamma\Vert\gamma)=\frac12 E|m_t|^2$。积分即为正向熵界。

若另给的资料 $\mathcal L$ 只包含真纵坐标的私有记录，仍能先用 (1) 后平均。两份熵由凸性至多为 $E[S^2\mid\mathcal L]/4$。负阶若直接平均密度幂，则右端变为 $E[\exp(s(s-1)S^2/4)\mid\mathcal L]$。这里 $K$ 仍是以整张真纵色为条件的横向矩阵，尚不能换成先给 $\mathcal L$ 的横向矩阵再平方。
