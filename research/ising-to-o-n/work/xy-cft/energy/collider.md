# 一磁腿上的精确方向读数

**条件推导，待复核。** 取[正角能量](profile.md)的共形磁网和时间片。固定一个磁分量，$\frac12<\Delta<1$。$\mathcal H_\phi$ 为该分量涂抹后在真空上的向量所张成的闭空间。采用 $e^{i(tH-x\cdot\mathbf P)}$ 的平移约定。使用[磁二点的联合谱](../surface/ballistic.md#结论)，
$$
        \mathcal H_\phi=L^2(d\mu),\qquad
        d\mu=c_\Delta (E^2-|p|^2)^{\Delta-3/2}
                             \mathbf1_{E>|p|}\,dE\,d^2p .
$$
以 $\Pi_\phi$ 表相应正交投影。下式只读取一枚角测量的压缩，不要求 $\mathcal H_\phi$ 本身约化它。

对任意连续 $f$，有
$$
 \boxed{\quad
     \Pi_\phi \mathcal E(f)|_{\mathcal H_\phi}
            = M_{d_f},\qquad
     d_f(E,p)=\int_{S^1}
         f(n)\,\frac{(E^2-|p|^2)^{3/2}}{(E-p\cdot n)^2}
                              \frac{d\theta}{2\pi}.
       \quad}                                                       \tag{1}
$$
等式在任意固定有限能量带上成立，也给出共同能量域上的形式。密度的两个最低角矩依次为 $E,p$。这里的 $\Delta$ 只在内积测度中出现。

## 光锥切口转动

给未来定向的正规 Lorentz 变换 $\Lambda$，置
$$
       \Lambda(1,n)=c_\Lambda(n)(1,\Lambda_* n),\qquad c_\Lambda(n)>0 .
$$
沿圆的弧长满足 $d\theta'=c_\Lambda(n)^{-1}d\theta$，可对上式微分并取 Minkowski 平方。

在[逆高度](horizon.md#逆高度)下，正剖面变为
$$
                   f^\Lambda(\Lambda_*n)=f(n)/c_\Lambda(n).
$$
仿射函数仍为仿射，故 $U_\Lambda\mathcal A_f U_\Lambda^*=\mathcal A_{f^\Lambda}$。对零剖面可直接用 $\mathcal A_0=\bigvee_{\epsilon>0}\mathcal A_\epsilon$ 及相同公式，后一个并与 $\bigvee_{\epsilon>0}\mathcal A_{\epsilon^\Lambda}$ 相同。于是[模群公式 (1)](profile.md#结论)给出 $U_\Lambda P_f U_\Lambda^*=P_{f^\Lambda}$，由线性包含任意实连续 $f$。球反演 $\mathcal I$ 与正规连通 Lorentz 群对易。其几何变换 $x\mapsto-x/x^2$ 与该群交换，生成元上也可由欧氏旋转再延拓得出，连通提升保持交换。故
$$
                      U_\Lambda\mathcal E(f)U_\Lambda^*
                                          =\mathcal E(f^\Lambda).
$$

## 静止方向

$\mathcal E(f)$ 与物理平移对易，而所用磁空间上的联合谱重数为一。因此压缩在各能带上是乘子。对 $k=(E,p)$，在可数稠密的实测试表上用[正性与总量](profile.md#物理能量与方向)，几乎处处得到总质量 $E$ 的正测度 $\nu_k$。再由连续性及 Lorentz 协变，对每个固定 $\Lambda$ 有
$$
              \nu_{\Lambda k}=(\Lambda_*)_*(c_\Lambda\nu_k)
                                        \quad\text{几乎处处}.
$$
这里 $\mathcal H_\phi$ 上的变换是 $v(k)\mapsto v(\Lambda^{-1}k)$，因为是标量场且 $d\mu$ 不变。

为避免把几乎处处的等式代到静止轴，写 $m=(k^2)^{1/2}$，$\rho(\Lambda)\nu=(\Lambda_*)_*(c_\Lambda\nu)$。在质量双曲面上用群的 Haar 类提升。因为稳定子是转动群，紧且保持静止方向的均匀测度，而 $d\mu$ 在锥内有严格正密度，可以对几乎所有 $m$ 考察群上可测函数
$$
          g\longmapsto \rho(g)^{-1}\nu_{g(m,0)} .
$$
对任一固定左乘，以上函数在 $dm\,dg$ 几乎处处不变。对左乘也作 Haar 积分，Fubini 以及 $(h,g)\mapsto(hg,g)$ 保持测度类给出对几乎所有 $m$ 它几乎处处为常数。右乘空间旋转可见该常数为转动不变测度，取稠密可数旋转即可。由原来的总量条件，其质量必为 $m$，因为 $\rho(g)$ 将单位均匀测度的质量变成 $g(1,0)$ 的时间分量。

故静止测度是 $m\,d\theta/(2\pi)$。变回 $k=g(m,0)$ 时，若 $n'=g_* n$，则
$$
             k\cdot(1,n')=m/c_g(n).
$$
乘方向权再变弧长，一共是 $m c_g(n)^2$，即 (1) 的密度。

## 任意多次测量的约束

用[共同谱测度](profile.md#物理能量与方向)还可在几乎每个 $k$ 上取圆周正测度的概率律 $\mathfrak p_k$，使
$$
 \begin{gathered}
      \mu_*(1)=E,\qquad \mu_*(n)=p
                          \quad \mathfrak p_k\text{ 几乎处处},\\
       \left.\Pi_\phi\prod_{j=1}^l\mathcal E(f_j)\right|_{\mathcal H_\phi}
                =M_{\displaystyle
                    \int\prod_{j=1}^l\mu_*(f_j)\,d\mathfrak p_k(\mu_*)}.
 \end{gathered}                                                       \tag{2}
$$
只需在有限能带上使用，并要求同一套 $\mathfrak p_k$ 兼容各能带。具体作法是取单磁谱上一个严格正的平方可积函数 $w$，以向量 $w$ 读取 $k$ 和共同谱中的正测度，再按 $k$ 分解这份有限测度。因为单磁空间由 $w$ 在所有有界动量乘子下循环，故可用极化读出 (2)，$w$ 只决定 $k$ 边缘的权。换到静止系后，这一律对转动不变，能量归一后也不依赖 $m$。与上面完全相同，只需再用一次伸缩协变。确实普通伸缩把逆高度等比缩放，由模群公式知相应 $P_f$ 也按同一比例变化，经 $\mathcal I$ 共轭后按物理能量变化。

第一矩为 (1)。若 $f$ 实且 $\psi\in\mathcal H_\phi\cap\operatorname{Dom}H$，则
$$
     \|(1-\Pi_\phi)\mathcal E(f)\psi\|^2
        =\int |\psi(k)|^2\operatorname{Var}_{\mathfrak p_k}
                                      (\mu_*(f))\,d\mu(k).
$$

有一个靠近光锥的三次幂界。取 $p\ne0$，$n_0=p/|p|$。对实 $C^2$ 测试 $f$，用圆的切向梯度取仿射函数
$$
             l(n)=f(n_0)+\nabla_{S^1} f(n_0)\cdot n .
$$
由 (2)，$\mu_*(l)=E f(n_0)$ 在每一份测度上精确成立。因此
$$
 \begin{aligned}
       \int |\mu_*(f)-E f(n_0)|^2\,d\mathfrak p_k
          &\le E\,d_{(f-l)^2}(E,p)\\
          &\le C\|f\|_{C^2}^2\,m^3/E .
 \end{aligned}                                                       \tag{3}
$$
第一行是每份正测度内的 Cauchy 不等式。第二行只用
$|f-l|\le C\|f\|_{C^2}|n-n_0|^2$ 和 $E-p\cdot n\ge E|n-n_0|^2/4$。故在 $E\asymp L$ 且 $E-|p|\le d$ 的单磁带上，$E^{-1}\mathcal E(f)$ 对真方向乘子的全输出误差至多 $C\|f\|_{C^2}(d/L)^{3/4}$。这里 $E^{-1}$ 表 $H^{-1}$ 在该带的作用。该估计允许任意辅助空间，因为是算子范数界。

(1) 本身没有定出高于第一矩的静止律。在非高斯磁场上，[逐槽转移的局域性](leak.md)另给非仿射方向的严格方差及[无穷多个非零圆谐波](harmonic.md)。尚未证明该角能量来自非零局部应力。
