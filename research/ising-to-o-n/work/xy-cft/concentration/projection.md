# 平面位置表的投影间隙与逆距离行和

**研究推导，待复核。** 这是[镜奇热隙算子](slot.md)用于多点矩时的几何估计。点在有界平面区域内独立取样，每点密度有共同上界，不必同分布。令 $x_1,\ldots,x_n$ 为点表，$0<r<1$，固定 $1<\sigma<2$，取任意 $\eta>0$。记
$$
   h_i=\min\left(1,\sum_{j\ne i}\frac r{|x_i-x_j|}\right).
$$
则
$$
 \boxed{\qquad
      \left(E\prod_{i=1}^n h_i^\sigma\right)^{1/n}
          \le C_{\sigma,\eta}\left(\sqrt n\,r+n^\eta(nr)^\sigma\right).
 \qquad}                                                            \tag{1}
$$
常数还依赖区域和密度界。特别地，$\sigma>3/2$ 时对所有 $n\le r^{-1/2}$，右侧可取 $C_\sigma\sqrt n\,r$。第一项保留成对贴近的费用，没有乘 $n^\eta$。

## 从热隙到逆距离和

记 $\omega$ 为平面上均匀的单位方向，
$$
                 d_i(\omega)=\min_{j\ne i}|\omega\cdot (x_i-x_j)|.
$$
对固定点表、$n\ge2$，若非负数 $Z$ 对每一方向均满足
$$
              Z\le C^n \prod_i\min(1,r/d_i(\omega))^\sigma,
$$
则
$$
                          Z\le (C')^n\prod_i h_i^\sigma.             \tag{2}
$$
确实，$b_i=\sum_{j\ne i}|x_i-x_j|^{-1}$，则 $\Pr(d_i<u/b_i)\le C u$。对上界取对数，平均正部 $(-\log(b_i d_i))_+$ 即得。只对几乎处处方向有界也足够。这个几何平均防止不同投影方向各自形成不同的小间隙配对。

## 一棵方块树

取边长固定且足够大的正方形为根，随机平移它，使平移均匀于边长为根边长四分之一的方块内，且根始终包含整个区域。取固定整数 $B\ge2$，各层每边分成 $B$ 等分，子块数 $Q=B^2$。对点对 $i,j$，令 $\ell_{ij}$ 为最小共同方块的边长。固定点表时
$$
                  E_{\rm grid}\log(\sqrt2\,\ell_{ij}/|x_i-x_j|)
                              \le C_B .
$$
确实在边长 $t$ 层不在一起的概率至多 $C\min(1,|x_i-x_j|/t)$，因平移的一维密度有界，可能的切口数至多 $C/t$。沿层求和。于是令
$$
      H_i=\min\left(1,\sum_{P\ni x_i}\frac r{\ell(P)}(m_P-1)\right)
$$
其中 $m_P$ 为该块内点数，有
$$
                 \prod_i h_i^\sigma
                       \le C_B^n E_{\rm grid}\prod_i H_i^\sigma.    \tag{3}
$$
事实上 $H_i$ 至少为 $\sum_{j\ne i}r/\ell_{ij}$ 截到一；$H_i/h_i$ 至少为 $|x_i-x_j|/(\sqrt2\,\ell_{ij})$ 按逆距离加权的平均。用对数凹性和上一式，再对指数用 Jensen。此后固定方块树，将各点的密度都用根内均匀密度的常数倍控制，只付 $C^n$。由此只须证明均匀位置的 (1)，左端改为 $H_i$。

## 带指定下标的归纳

在任意一块中用自身边长为单位，令 $\rho$ 为 $r$ 与该边长的比，$m$ 个点独立均匀，只取从该块起的树计算 $H_i$。给定一个指定下标集 $I$，$k=|I|$，取
$$
    \gamma=\min(\eta/2,1/4),\qquad
    R(m,\rho)=e^{-m^{-\gamma}}\sqrt m\,\rho
                        + m^\eta(m\rho)^\sigma .
$$
证明存在常数 $C$ 使
$$
                 E\prod_{i\in I} H_i^\sigma
                           \le [C R(m,\rho)]^k .                     \tag{4}
$$
对空集约定为一。先取 $B$ 足够大使 $B^{\sigma-2}\le1/4$，再取足够大的固定 $m_0$。以下常数允许依赖它们。

$m\le m_0$ 时，沿每对点的共同祖先求和得
$H_i\le C_B\sum_{j\ne i}\min(1,\rho/|x_i-x_j|)$。若 $\rho\ge1$ 直接用一。否则取 $\sigma$ 次幂后，每个指定下标向另一个下标画一支箭头，至多付 $C_{m_0}^k$。每个入度为零且有出边的叶积分至多 $C\rho^\sigma$；余下的圈长 $l\ge2$，以核的平方积分 $O(\rho^2)$ 和算子范数 $O(\rho^\sigma)$ 得圈的代价至多 $C^l \rho^{2+\sigma(l-2)}$。未指定下标没有出边。故合计至多 $C^k\rho^k$。

## 一层的占位费用

令 $L_i$ 为含第 $i$ 点的子块内总点数，$Z_i=Q L_i/m$。对子集 $I$，
$$
                   E\prod_{i\in I} Z_i
      =\sum_{l=0}^k\binom kl (Q-1)^{\overline l}m^{-l}
      \le\exp\big(C_Q k\log(2m)/m\big),                             \tag{5}
$$
其中 $a^{\overline l}=a(a+1)\cdots(a+l-1)$。展开 $L_i$ 时每个指定点任选一个下标，包括自己，要求二者同块。每个有向圈使独立的相等条件数少一，故该表的归一权为 $m^{-k}Q^{\#\text{圈}}$。把每个圈的 $Q$ 写成 $1+(Q-1)$，被标圈在 $l$ 个指定点上给一个置换，其带权计数为 $(Q-1)^{\overline l}$，其余箭头自由。这证明等号。$k\le m/2$ 时右侧和至多 $(1-k/m)^{1-Q}$；更大时用 $\binom kl\le m^l/l!$，所得和至多 $C_Q(1+m)^{Q-1}$，故得最后界。若各 $Z_i$ 的幂为一或一半，同一上界由 Cauchy 在全部下标及幂为一的子集上得到。

对此层还有
$$
   E\prod_{i\in I} R(L_i,B\rho)
                   \le e^{-c k m^{-\gamma}} R(m,\rho)^k
                                     \qquad(m>m_0).                 \tag{6}
$$
证明时把 $R$ 分为第一项和第二项。第一项进入子块的比为
$$
          \sqrt{Z_i}\, \exp(m^{-\gamma}-L_i^{-\gamma}),
$$
第二项的比至多 $B^{\sigma-2} Z_i$，因 $L_i\le m$。在所有子块点数不超过 $m/2$ 时，前一指数因子至多 $\exp(-(2^\gamma-1)m^{-\gamma})$。结合 (5)，每种选择的期望比在这个事件上至多 $\exp(-2c k m^{-\gamma})$，$c>0$ 取足够小且 $m_0$ 足够大。

在例外事件上需保留占位的权重。$k=m$ 时若只用 $\prod_i Z_i$，这项恰抵消多项分布中的相对熵主项。下面利用平方根或第二项的系数余量。

设某个选择中有 $k_2$ 个第二项。若 $k_2\ge k/2$，仅用 $B^{\sigma-2}\le1/4$ 和 (5) 就有 (6)，无须排除例外。当 $k_2<k/2$ 时，对这项的比，去掉至多一的指数及 $B^{\sigma-2}$ 因子，余下为
$(\prod_{i\in I} Z_i)^{1/2}(\prod_{i\in I_2} Z_i)^{1/2}$。例外上的期望由 Cauchy 受控于 (5) 的平方根乘
$$
          \left(E\left[\mathbf1_{\rm bad}\prod_{i\in I_2} Z_i\right]\right)^{1/2}.
$$
后一式中 $k_2\le m/2$。为估计它，给定各子块点数后，用不放回抽样的初等对称和。对任意 $s>0$，其条件期望至多
$$
         \binom m{k_2}^{-1}s^{-k_2}
                 \prod_{b=1}^Q (1+s\,Q l_b/m)^{l_b}.
$$
取 $p=k_2/m\le1/2$，$s=p/(1-p)$，$p=0$ 用极限。由于参数为 $p$ 的二项分布在 $k_2$ 上的质量至少 $1/(m+1)$，上界为
$$
                  (m+1)\prod_{b=1}^Q (1-p+p Q l_b/m)^{l_b}.
$$
写 $u_b=l_b/m$，占位概率至多 $\exp(-m\sum_b u_b\log(Q u_b))$，与上式相乘至多
$$
      (m+1)\exp[-m D_{\rm KL}(u\Vert p u+(1-p)\mathbf1/Q)].
$$
若某个 $u_b>1/2$，且 $Q\ge4$，则该相对熵有一致正下界，因两概率表相差至少 $1/8$。占位表只有 $(m+1)^Q$ 种。故例外期望确为 $O(e^{-c'_Qm})$，这可并入前面指数界的余量，得到 (6)。

## 归纳闭合

可先将树截到任意深度并按深度归纳。底层只含根贡献，直接用第二项或下式。对 $m>m_0$，
$$
     H_i\le m\rho+H_i^{\rm child},\qquad
     H_i^\sigma\le e^{c m^{-\gamma}/2}(H_i^{\rm child})^\sigma
                         + C_1 m^{\gamma(\sigma-1)}(m\rho)^\sigma .
$$
后式是幂的凸性。对第一项所取的任意子集，给定全部子块编号后，子块内的位置彼此独立，使用归纳假设和 (6)。若 $C$ 足够大，全部选择的合计至多
$$
   [C e^{-c m^{-\gamma}/2} R(m,\rho)
                           + C_1 m^{\gamma(\sigma-1)}(m\rho)^\sigma]^k
                   \le [C R(m,\rho)]^k ,
$$
因为 $\gamma\sigma\le\eta$。增加深度，单调收敛得 (4)。结合 (3) 及根边长固定，证明 (1)。
