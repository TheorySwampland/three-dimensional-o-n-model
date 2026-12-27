# 沿等磁化曲线比较任意远的有限点阵

研究推导，待复核。三维最近邻单位球面，固定 $N\ge3$，逆温度在给定正紧区间。$T$ 为指定方向，$\nu_\beta$ 指沿该方向从正齐次场撤下的纯态，$m_\beta=\nu_\beta T_0$。若 $m_\beta=0$，它是唯一平移不变态。给定有限点集 $W$，记 $f_\beta^W$ 为该态在 $W$ 上相对均匀球面乘积的连续密度。

## 结论

当 $m_b=0$，对任意 $0<\tau<7/104$，
$$
 \boxed{\qquad
    \sup_{s_W}\left|\frac{f_\beta^W(s_W)}{f_b^W(s_W)}-1\right|
             \le C_\tau^{|W|}|\beta-b|^\tau .
         \qquad}                                                     \tag{1}
$$
常数不依赖于 $W$ 的直径或点间距离，也不要求两温度之间的相同相。正磁化的 $\nu_\beta$ 可换为任一平移不变 Gibbs 态，见[选态分类](../../input/README.md)。特别地，可让观测点数取至 $c_\tau\log(1/|\beta-b|)$，$c_\tau>0$ 充分小。

一般的两温度均取同向撤场态时，(1) 对 $0<\tau<3/52$ 也成立，此时不作任意混合的替换。若 $b$ 处有更强的 $M_b(h)\lesssim h^s$，$0<s\le 1$，则 (1) 中可用任意
$$
                  \tau<\frac{3s}{2+6s}.                             \tag{2}
$$
$M_\beta(h)$ 是正齐次场磁化。在三、四分量上，(1) 结合边界态的严格幂界给出[通场路系数消失](speed.md)的温度幂次，见末节。

## 任意位置的单项式

先在有限偶周期图上的正齐次场中工作，体积 $V$。取
$$
 F=\prod_{\ell=1}^k (v_\ell\cdot s_{i_\ell}),\qquad
 |v_\ell|\le1,\quad k\ge1,\qquad
 \bar F=V^{-1}\sum_x F\circ\tau_x .
$$
实际位置允许重复，$\tau_x$ 是格平移。下标 $V$ 用于有限图。由[两窗比较 (1)](../../../ising-to-o-n/work/periodic-threshold/factor.md#有限图结论)与横向行和 $M_V/h$，直接有
$$
       V\operatorname{Var}(\bar F)\le C^{2k}M_V/h .                  \tag{3}
$$
双和中对每组标号对，平移后恰遍历一行，$k^2$ 吸收到常数。由热力学导数与 Cauchy，
$$
   |\partial_h\langle F\rangle|\le C^k\sqrt{(M_V/h)\partial_h M_V}.
                                                                    \tag{4}
$$
所以沿 $[h/2,h]$ 的代价至多 $C^k\sqrt{M_V(h)[M_V(h)-M_V(h/2)]}$。先送热力学极限，记 $\mu_{\beta,h}$ 为正场态。从 $h$ 撤到零的总费用有两项界
$$
 \begin{aligned}
    |\mu_{\beta,h}F-\nu_\beta F|
         &\le C^k h^{1/23},\\
    M_\beta(h)\le u\le1\quad\Longrightarrow\quad
    |\mu_{\beta,h}F-\nu_\beta F|
         &\le C^k u\sqrt{\log(2/u)} .
 \end{aligned}                                                       \tag{5}
$$
第一项用[撤场幂模 (1)](../anisotropy/oblique.md)给出的 $M_\beta(h)^2-m_\beta^2\lesssim h^{2/23}$，每档根号内不超过该平方差，二进求和。第二项先在场不低于 $u^{23}$ 的 $O(\log(2/u))$ 档上作求和 Cauchy，平方之和至多 $C^{2k}u^2$，低于此处用第一项。

## 只在磁化过小的区段提高场强

令 $\delta=|\beta-b|$ 充分小，先取固定 $0<t<1$，令
$$
     \omega=\delta\,t^{-2/3}\sqrt{\log(2/t)},\qquad u=\sqrt\omega .
$$
假定 $\omega$ 充分小。在温度段 $[\beta,b]^*$ 上取
$$
           h_V(\alpha)=\max\{t,\ M_{\alpha,V}^{-1}(u)\}.
$$
这里的逆指关于场强的反函数。有限周期的磁化关于场严格递增，由正纵向总方差可知。$M_{\alpha,V}(1)$ 有一致正下界，例如横向行和至少为自身对角，后者由单点条件律有下界。因此总可以取 $t\le h_V\le1$。该曲线 Lipschitz，允许随 $V,t$ 变化的 Lipschitz 常数。

以 $p_V$ 为每点压强。在 $h_V>t$ 处，沿曲线导数的得分方差除体积是
$$
        p_{V,\alpha\alpha}
       +2 h'_V p_{V,\alpha h}+(h'_V)^2p_{V,hh}
        =p_{V,\alpha\alpha}-p_{V,\alpha h}^2/p_{V,hh}
        \le p_{V,\alpha\alpha}.
$$
在 $h_V=t$ 处导数几乎处处为零，指的是 $h'_V$。于是由 (3) 和[带磁化因子的真键能量方差 (1)](../pressure/pilot.md#结论)，几乎处处有
$$
   \left|\frac d{d\alpha}
                \mu_{\alpha,V,h_V(\alpha)}F\right|
       \le C^k\sqrt{(M_V/h_V)p_{V,\alpha\alpha}}
       \le C^k\frac{t^{-2/3}\sqrt{\log(2/t)}}u+o_V(1).
                                                                    \tag{6}
$$
用的是 $M_V^3p_{V,\alpha\alpha}\lesssim h_V^{-1/3}\log(2/h_V)+o_V(1)$，且 $M_V\ge u$。固定 $t,\delta$ 时有限体积余项在整个参数段一致，沿曲线积分的费用至多 $C^k u+o_V(1)$。

两端的选场取收敛子列。正场紧区间内可将场换成极限值，(4) 和 $\partial_h M_V\le M_V/h$ 给出所需的一致连续性。若极限场大于 $t$，磁化恰为 $u$，用 (5) 第二项撤场。若等于 $t$，先用第一项。这证明
$$
      |\nu_\beta F-\nu_b F|
            \le C^k(t^{1/23}+u\sqrt{\log(2/u)}).
                                                                    \tag{7}
$$
一般两温度取 $t=\delta^{69/52}$。若 $M_b(t)\le C t^s$，则由[磁化平方的比较 (1)](../pressure/quarter.md#真实磁化)知 $M_\beta(t)\lesssim t^s+u$。这时 (7) 中第一项也可用 (5) 第二项以 $C(t^s+u)$ 代入。取 $t=\delta^{3/(2+6s)}$ 得 (2) 的各个严格幂次，带 $C_\tau^k$。由[终点磁化 (2)](../anisotropy/combine.md)可用任意 $s<7/135$，得到 $7/104$。在选择这条曲线时只提升了磁化小于 $u$ 的段，避免在原本磁化可观的内点承担从更高场撤下的代价。

## 从单项式到密度

写 $n=|W|$。两态的条件规格在 $W$ 内均有作用的绝对值至多 $C n$，归一化分母与无关 $s_W$ 的外界固定后作条件积分。因此 $e^{-C n}\le f^W\le e^{C n}$。把域内作用改写为总次数不超过二的 $Nn$ 个坐标的多项式，系数绝对值之和至多 $C n$。取指数的级数并在条件规格上积分，得 $f^W$ 可由总次数至多 $L$ 的多项式一致逼近，误差至多
$$
                        e^{C_A n} A^{-L}
$$
对每个预定 $A>1$ 成立。事实上将每一项按总次数再乘 $A$ 的相应幂，绝对和至多 $e^{C_A n}$。

在各球面取正交归一实球谐基，常数取一。固定 $N$ 下，每个 $j\ge1$ 次球谐是齐次多项式，系数绝对和至多 $C^j$。可由加法公式界球面上确界，再用齐次形式的极化恒等式，付 $j^j/j!$ 及 $N^j$ 即得。连同基数，张量积中总阶为 $j$ 的项在一致范数下投影算子范数至多 $C^{j+n}$，这里用 $\binom{j+n-1}{n-1}\le 2^{j+n}$。对差 $f_\beta^W-f_b^W$ 的 $j$ 次投影，单项式结果给一致范数至多 $C_\sigma^{j+n}\delta^\sigma$，其中 $\sigma$ 是略大于所求 $\tau$ 的可用幂次。另一方面减掉次数 $j-1$ 的逼近再投影，得至多 $C_A^n(C/A)^j$，取 $A$ 充分大保证一致可和。这两界取权重 $\tau/\sigma,1-\tau/\sigma$ 的几何平均，再放大 $A$ 保证几何级数可和，故总和至多 $C_\tau^n\delta^\tau$。用密度下界即证 (1)。

## 严格衰减点的扩散常数

设 $N=3,4$，$b$ 是有序集任一正有限边界点。由[偶周期阈值接口](../../input/README.md)及发散集闭性，$m_b=0,\ b\in\mathcal D_N$。因此可用 Lean 稿 [Threshold.boundary_state](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/0ab588f7/ONModel3D/StatisticalMechanics/PhaseDiagram/Threshold/Result.lean) 和 [Result.power_of_boundary](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/0ab588f7/ONModel3D/StatisticalMechanics/PhaseDiagram/Decay/Result.lean) 取某 $\epsilon_b>0$ 使 $G_b(r\mathbf e_1)\lesssim_b r^{-1-\epsilon_b}$，该处的点积换为单色只需除以 $N$。原数学证明的[快纪录亏损](../../../ising-to-o-n/work/non-gaussianity/summable/strict.md)在开头只列第一端点，故这里指明所用的任意边界态接口。

由 (1) 或两点单项式及[扩散的任意尺度上界 (1)](speed.md#任意尺度的上界)，有序 $\beta$ 满足
$$
  D_\beta^{-1}+m_\beta^2/\rho_\beta
       \lesssim r G_b(r\mathbf e_1)+r\,|\beta-b|^\tau .
$$
取 $r\asymp|\beta-b|^{-\tau/(1+\epsilon_b)}$ 得
$$
 \boxed{\quad D_\beta^{-1}+m_\beta^2/\rho_\beta\lesssim_{b,\lambda}
                   |\beta-b|^\lambda,\qquad
       0<\lambda<\frac{7\epsilon_b}{104(1+\epsilon_b)} .\quad}        \tag{8}
$$
若要求 $N\ge5$ 的同一推论，需要该 $b$ 的严格幂界，仅从红外消失尚不能取得 (8)。
