# 随机稀疏真角与同精度高斯的熵比较

三维零场自由 XY，$\beta_\chi$，假设[非零全格距极限](../normalization.md)及标准柱曲率一致有界。令 $a=L^{-1}$，$c_a=b(a)^2 L^3$，$b(a)$ 是磁场方差单位。取固定有界长方体或立方壳 $D$，$X$ 为与它隔正距离的任意真记录或其私有随机化。比较两种实验。

* $Y_t$ 在 $D$ 的每个格点读 $\sqrt{t/c_a}\,s_i+N_i$，$N_i$ 是标准二维独立高斯。
* $Z_t$ 在同一格点集各点独立按概率
$$
                  1-\exp\big(-t/(2c_a)\big)
$$
保留该处的**完整真角**，并给出保留位置。

存在 $\eta,\delta>0$，使得对全部 $0\le t\le L^\eta$，有

$$
 \boxed{\quad
       |I(X:Y_t)-I(X:Z_t)|
       +|S_{\sqrt{P(X,Y_t)}}-S_{\sqrt{P(X,Z_t)}}|
       +|q(X;Y_t)-q(X;Z_t)|
                     \le C L^{-\delta}.
           \quad}                                                   \tag{1}
$$

$q(X;Z)$ 在这里是 $\int\|dP(Z\mid X)/d\nu(z)\|_{L^2(P_X)}\,d\nu(z)$，即[混合范数](path.md)中把 $Z$ 放在左侧、$X$ 放在右侧的值。$S$ 是联合律本身开方的纯态熵，$Z_t$ 的整份报告包括随机位置。没有把它换成位置固定后的平均熵。

两种实验还可用**不读取 $X$** 的随机核互相模拟，保留 $X$ 的联合律误差按下述混合范数也是 $O(L^{-\delta})$。于是以 $X$ 为被预测量、 $Z_t$ 或 $Y_t$ 为资料时，任何模至多一的决策损失的最优风险相差至多相同量级。比较允许随格距变化的 $X$，不以 $X$ 的磁窗可观测性为前提。

## 比较准则

令 $\mu=P_X$。对在同一报告空间上、$X$ 边缘相同的两份联合律，用
$$
 d_X(P,P')=\int\|dP(Z\mid X)/d\nu-dP'(Z\mid X)/d\nu\|_{L^2(\mu)}d\nu ,
$$
参考取两输出边缘之和即可。此距离至少为联合总变差的两倍，且在相同输出通道下不增。若两报告各自可由对方用通道生成且保留与 $X$ 的真实联合律，称其等价。这时 $q,I$ 相同。下文所用等价还都是给定某个充分统计量后，独立于 $X$ 补其余资料。概率核的平方根作右侧等距提升，故开方熵也相同。

用 $S$ 表 $D$ 及附近一层的原始真角，足以生成以下所有实验。由[自由图乘积支配](../../ising-ii/compact.md#格点和磁场芽)，有 $P(X,S)\le K q_X\otimes q_S$，其中 $q_S$ 可取包含 $D$ 的固定正宽扩张上的自由图边缘。令 $p(s\mid X)$ 为相对 $q_S$ 的密度，则 $\int\|p(s\mid X)\|_{L^2(\mu)}^2dq_S\le K$。因此由 $S$ 生成的两种通道 $K_s,K'_s$ 有
$$
             d_X(P,P')\le 2\sqrt{K\,\mathbb E_{q_S}
                                   \|K_s-K'_s\|_{\rm TV}} .           \tag{2}
$$
这是先按 $s$ 积分再用 Cauchy。也可用一致的通道误差直接乘 $2\sqrt K$。

只要相邻两实验在等价提升后有幂次小的 $d_X$，$q$ 的比较便由三角不等式给出。各中间实验都是 $S$ 的通道，故由[侧内读取](read.md)都有相同的密度迹范数上界。开方后的 Hilbert 空间距离至多 $\sqrt{d_X}$，用[连续模](continuity.md)即得幂次小的熵差。互信息用[截断变分公式](face.md#一个不读原角的模拟)的 $3/2$ 阶矩连续性，取截断为足够小的 $\log L$ 倍数。最后把各步通道按顺序复合便得两向模拟。下文只需作固定步数的比较。

## 从原角到块内角和

取 $\lambda=t/(2c_a)$、$\kappa=1/20$、$l=\lfloor L^{1-\kappa}\rfloor$。先给 $Z_t$ 补相应的 Poisson 次数，给定保留掩膜后这些次数与 $X$ 及角度独立。将它换成[逐点独立刷新](location.md)的实验，$\gamma$ 参考下每次的密度为 $p_i(\theta)$。无相邻、无重复的次数表上联合律完全相同，坏表概率 $O(L^3\lambda^2)$。对每个坏表，两种实验的 $q$ 都至多 $\sqrt K$，故付 $O(L^3\lambda^2)$ 的 $d_X$ 误差。由[严格端点](../endpoint/strict.md)知 $L^3/c_a^2=L^{-3+4\Delta+o(1)}$，故 $\eta$ 充分小时误差按幂消失。

由[位置的代价 (1)](location.md)，现在只须在每个长宽与 $l$ 同阶的格块 $g$ 读取总次数 $K_g$ 及各次角度。给定 $S$ 后，$K_g$ 为均值 $\Lambda_g=\lambda n_g$ 的独立 Poisson 变量，$n_g$ 为该块格点数。各角密度为 $\bar p_g$。记 $m=\bar m_g$、$v=\bar v_g$，即 $\bar p_g=1+2m\cdot e+v$。把每次密度换成
$$
         r_m(\theta)=\exp(2m\cdot e(\theta))/I_0(2|m|).
$$
两者有一致正下界，Hellinger 距离平方至多 $C(|m|^4+\int |v|^2d\omega)$，用零点二阶 Taylor 余项即可。[高角谐波 (3)](harmonic.md)在自由参考 $q_S$ 上给出该量的均值至多 $C l^{-4b}$，其中 $1/2<b<\Delta$。奇偶两类分别估计后相加。取乘积律再平均次数，总 Hellinger 误差平方在 $q_S$ 下至多
$$
                 C \lambda L^3 l^{-4b}
                      =O\left(L^{\eta+2\Delta-4b(1-\kappa)+o(1)}\right).
$$
这是严格负幂。用总变差与 Hellinger 的比较及 (2) 即可。后一个实验给定 $K_g=k\ge1$ 后的充分统计量是
$$
                   T_g=\sqrt{2/k}\sum_{j=1}^k e(\theta_j) .
$$
$k=0$ 时取零。给定和后补齐角度可用与 $m$ 无关的 Haar 条件核。

## 圆周和的正态近似

对 $|m|\le1$，令 $\mu_m,\Sigma_m$ 为 $r_m$ 下 $\sqrt2\,e(\theta)$ 的均值与协方差。均匀地有
$$
       \mu_m=\sqrt2\,m+O(|m|^3),\qquad
       \Sigma_m=I_2+O(|m|^2),\qquad cI_2\le\Sigma_m\le CI_2 .
$$
前两项由 Taylor 展开和旋转对称性，后一项由密度的正上下界。于是
$$
 \left\|\mathcal L(T_g\mid k,m)-
              \mathcal N(\sqrt{2k}\,m,I_2)\right\|_{\rm TV}
       \le C\left(\frac{\log(2+k)}{\sqrt k}+\sqrt k\,|m|^3+|m|^2\right).
                                                                   \tag{3}
$$

给出首项的细节。将单枚读数减均值、按 $\Sigma_m$ 白化，记特征函数为 $\varphi_m$。小频率时 $\log\varphi_m(\zeta)=-|\zeta|^2/2+O(|\zeta|^3)$，在远离零的紧环上模严格小于一且一致，因为圆上的非零线性相位不恒定。另有 $|\varphi_m(\zeta)|\le C|\zeta|^{-1/2}$。确实相位经旋转为 $R\cos\theta$，$R\asymp|\zeta|$，在两个驻点的 $R^{-1/2}$ 邻域直接估计，其余分部积分一次，密度及其导数一致有界。故大 $k$ 时 $\varphi_m(\zeta/\sqrt k)^k$ 与 $e^{-|\zeta|^2/2}$ 的积分绝对差至多 $C/\sqrt k$。在 $|\zeta|<c\sqrt k$ 上用 $C k^{-1/2}|\zeta|^3 e^{-c'|\zeta|^2}$，紧环用几何衰减，外部留六次幂作积分。Fourier 反演给密度上确界误差，在半径 $C'\sqrt{\log k}$ 内积分。外部两种分布的尾概率按有界变量指数矩均至多 $k^{-1}$。小 $k$ 放大常数。最后对均值和协方差的改变用高斯密度导数的一范数，得 (3)。

## 逐块转回原高斯

先取 $L^{-1/10}\le t\le L^\eta$，则
$$
       \Lambda_g\asymp t L^{2\Delta-3\kappa+o(1)}.
$$
$K_g<\Lambda_g/2$ 的概率指数小。由 (3)，再将 $\sqrt{2K_g}$ 换成 $\sqrt{2\Lambda_g}$，各块总变差之和在 $q_S$ 下至多
$$
 C\sum_g\left(
   \frac{\log(2+\Lambda_g)}{\sqrt{\Lambda_g}}
    +\sqrt{\Lambda_g}\,l^{-3b}
    +l^{-2b}+l^{-b}\right).
$$
最后一项用 $\mathbb E|\sqrt{K_g}-\sqrt{\Lambda_g}|\le1$。格块数为 $O(L^{3\kappa})$，由 $\Delta\in(1/2,3/4)$、$b>1/2$，上式是严格负幂。替换后次数独立，可省去。

还需把每块均值 $\bar m_g$ 换成真自旋块均值 $\bar s_g$。在自由参考 $q_S$ 下，按奇偶类分别给定另一类自旋，$s_i-m_i$ 是独立有界中心化变量，故 $\mathbb E_{q_S}|\bar m_g-\bar s_g|^2\le C/n_g$。高斯均值替换的总变差费用至多 $C L^{3\kappa}\sqrt\lambda$，同样是负幂。经 (2)，可用独立的两分量正态，均值为
$$
             \sqrt{2\lambda n_g}\,\bar s_g=\sqrt{t n_g/c_a}\,\bar s_g .
$$
右侧恰是 $Y_t$ 的块平均坐标。再用[高斯块平均 (2)](block.md)撤销位置量化，得所需比较。

最后，$0\le t<L^{-1/10}$ 时两实验均可直接比无信息的纯参考。对高斯报告密度减一后的平方积分，是[条件双抽样](block.md)下 $\mathbb E_{\widehat P}e^{tO}-1$，至多 $Ct$，因重叠在固定精度有绝对指数矩。对逐点独立刷新的原角报告，平方积分同样是 $\mathbb E_{\widehat P}e^{\lambda c_a O}-1$，此处用[角重叠 (2)](location.md)和同一密度矩。坏次数表仍按前述方式处理。这完成 (1)。

在[格点同场精度尾](shared.md)中，若另加曲率假设，可以将 $R_a(t)$ 换成上述真角报告的 $q$，误差在整个幂增长区间一致为零极限。这一步还需保留精度超过该区间的尾，不把稀疏读取本身当成真角全恢复。
