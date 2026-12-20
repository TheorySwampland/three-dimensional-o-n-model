# 有任意多实场的单点方差

取 $N$ 分量单位球面铁磁模型，有限图度数及 $\max J_{ij}/N$ 有固定上界。所有实场 $h_i$ 落在同一个子空间 $E$ 内，$\dim E=k\le N/2$，$\max |h_i|\le C N$。取 $N$ 充分大。常数允许依赖这些上界，均不依赖图和 $k$。记 $P$ 为到 $E$ 的正交投影。

## 结论

任一单点的弦长 Lipschitz 函数 $F(s_i)$ 都有
$$
      \operatorname{Var}(F(s_i))\le C\,\operatorname{Lip}(F)^2/N .
 \tag{1}
$$
同样的结论在该点补充单点因子 $\exp(-\alpha |P s_i|^2)$ 后对所有 $0\le\alpha\le N$ 一致成立。因此在原律下有
$$
 \begin{aligned}
   \Pr\{|P s_i|^2\le \mathbb E|P s_i|^2-t\}
                    &\le e^{-cNt^2} \quad(0\le t\le1),\\
   \operatorname{Var}(s_i\cdot s_j)&\le C/N
                              \qquad\text{对任意 }i,j .
 \end{aligned}                                                       \tag{2}
$$
这里需要的是带场的点积方差，而非仅零场时的[钉点比较](../dimer-hit/pin.md)。

## 一　线性场和加噪观测

若场落在维数 $k'$ 的空间，$N-k'\ge2$，还允许各点有该空间内的负半定二次项，由[实场支配](real-wick.md#被标记的一条路)及剩余方向的不变性，有
$$
       \|\operatorname{Cov}(s_i,s_j)\|_{\rm op}\le 1/(N-k') .
 \tag{3}
$$
确实任取剩余的一根轴，右侧可以先用这个轴的二点读数，再对两个点用 Cauchy。因而在 $i$ 加任意一个额外线性场后，单点协方差的算子范数仍至多 $C/N$，二次项不变。

写 $X=s_i$，$Z$ 为独立标准高斯，$Y_t=tX+\sqrt t Z$。令
$V(t)=\mathbb E\operatorname{Var}(F(X)\mid Y_t)$。给定 $Y_t=y$，后验只是在该点加场 $y$，因为 $|X|=1$。故
$$
    -V'(t)=\mathbb E\left|\operatorname{Cov}(F(X),X\mid Y_t)\right|^2
                                  \le C V(t)/N .
 \tag{4}
$$
为核对第一式，令 $\phi_t$ 为协方差 $tI$ 的高斯密度，$p=\mathbb E e^{y\cdot X-t/2}$，$q=\mathbb E F(X)e^{y\cdot X-t/2}$。$p,q$ 满足反向热方程，$Y_t$ 密度为 $\phi_t p$。对 $\int\phi_t q^2/p$ 求导并作两次分部积分，得到 $\int\phi_t p|\nabla(q/p)|^2$。$q/p$ 的梯度就是条件协方差向量。有界球面上这些计算可在任一正的紧时间区间用高斯尾支配，$t\downarrow0$ 时条件均值在均方中趋向无条件均值。由此
$$
                  V(0)\le e^{Ct/N}V(t).
$$
只需在某个固定足够大的 $B$ 下估计 $t=BN$。

## 二　大场的球冠

把 $i$ 的自旋固定为 $x$，其余自旋积分后，在闭单位球上得到光滑的对数权 $W(x)$，包括该点原有线性和二次项，不含 $Y_t$。由对邻点场 $J_{ij}x$ 求导，
$$
          |\nabla W|\le C N,\qquad \|\nabla^2W\|_{\rm op}\le C N .
$$
二阶式用了 (3)，此时余图的全部场落在 $E+\mathbb R x$ 中。给定额外场 $y$，若 $|y|\ge BN/2$，取 $e=y/|y|$，则在密度正比于 $e^{W(x)+y\cdot x}$ 的球面律下，球冠 $e\cdot x\ge\sqrt3/2$ 以外的概率至多 $e^{-cN}$。这可直接比较 $e\cdot x\ge0.95$ 的小球冠，其均匀概率至少 $e^{-C N}$，$W$ 振幅至多 $C N$。选 $B$ 充分大即可。

在球冠上写 $x=z+e\sqrt{1-|z|^2}$，$z\perp e,\ |z|\le1/2$。相对 Lebesgue 体积的对数密度是
$$
       W(x(z))+|y|\sqrt{1-|z|^2}-\tfrac12\log(1-|z|^2)+\mathrm{const}.
$$
第一项的 Hessian 算子范数至多 $C N$，第二项的 Hessian 至多 $-|y| I$，第三项的 Hessian 有界。因此在该球上负对数密度的 Hessian 至少为 $N I$。由凸域的 Poincaré 估计，条件于球冠的方差至多 $C\operatorname{Lip}(F)^2/N$，因为坐标图的导数有界。

这里的 Poincaré 估计可用标准 Neumann 计算得到。对光滑势 $U$ 和测度 $e^{-U}dz$ 取 $\mathcal L=\Delta-\nabla U\cdot\nabla$ 的首个非常数 Neumann 本征函数 $f$。有界光滑球上由变分极小、紧嵌入和椭圆正则性存在光滑本征函数。将 $\mathcal L|\nabla f|^2/2$ 积分，边界外法向导数非正，因为 $f$ 的法向导数为零且球面凸。展开得
$\int(\mathcal L f)^2\ge\int\nabla^2U(\nabla f,\nabla f)$，故首个非零特征值至少为 $N$。Lipschitz 测试可先延拓再平滑。

恢复球冠外只多付常数乘振幅平方和 $e^{-cN}$ 的积。最后 $|Y_{BN}|<BN/2$ 的概率至多为 $e^{-cN}$，这从 $X\cdot Z$ 的一维高斯尾可见。代回 (4) 即得 (1)。

## 三　两个应用

令 $U=|P s_i|^2$。对 $\log\mathbb E e^{-\alpha U}$ 求两次导数是补充二次项后的方差，故不超过 $C/N$。积分并用 $\alpha=cNt$ 作指数估计即得 (2) 第一行。

若 $j\ne i$，令 $m_j(x)$ 是固定 $s_i=x$ 时第 $j$ 点的均值，仍通过向所有邻点加场的方式延拓至闭单位球。由 (3)，
$$
        \|\nabla m_j(x)\|_{\rm op}
              \le\sum_{l\sim i} J_{il}
                           \|\operatorname{Cov}_x(s_j,s_l)\|_{\rm op}
              \le C .
$$
故 $x\mapsto x\cdot m_j(x)$ 有一致 Lipschitz 界。用 (1) 控制该条件均值的方差，另用 (3) 控制给定 $s_i$ 后的条件方差，就得到 (2) 第二行。同点时方差为零。
