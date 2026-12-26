# 原格随机前缀的一段及所有时刻的局部行和

**条件原格定理，研究推导待复核。** 三维零场自由 XY 在 $\beta_\chi$ 的一份伸缩协变磁极限，采用[真场的伸缩展开](../separated/spectrum.md#直接插值行列式)的前提，特别是 $1/2<\Delta<1$、无接触及标准柱曲率界。这里不先要求全格距唯一、共形或单盒镜像恢复。将[由远到近的揭露](../witten/reveal.md)用于[同一张不交格表](common.md)的实际均匀前缀。可在一次随机次序中删去所有早期项，且每个时刻只须保留远处的协方差。

## 参数和结论

用[确定一位表 (3)](quadrature.md#确定的一位表)，位数 $n=(2L+1)^3$，点距一，磁窗半径 $r=L^{-s}/10$，$s>0$。实际振幅取 $a=L^{-\gamma}$。下列计算对给定磁场后独立、均值 $a B_i$ 的位都成立，$|B_i|\le1$，$E B_i=0$，只读位置 $i$ 的半径 $r$ 磁盒。取固定参数
$$
 \begin{gathered}
    1/2<\kappa<\min(\Delta,3/4),\qquad
    \gamma+s\kappa>\kappa,\qquad
    0<\delta<2\gamma,\qquad
    2\gamma+2(1+s)\kappa<3,\\
    R_m=\min\left(8L,\left(\frac{L^{3+2\gamma+2s\kappa-\delta}}{m}
                                  \right)^{1/(3-2\kappa)}\right),
            \qquad 1\le m\le n .
 \end{gathered}                                                     \tag{1}
$$
记 $S_m$ 为一次独立均匀次序的前 $m$ 位，$C_{S_m}$ 为[后验协方差](budget.md#随机次序)。距离用最大范数。有
$$
 \boxed{\qquad
    \Pr\left\{\max_{1\le m\le n}
        \max_{i\in S_m}\sum_{\substack{k\in S_m\\ |k-i|\le R_m}}
                         |(C_{S_m})_{ik}|>L^{-\delta/2}\right\}
                                      \le C_J L^{-J}
                  \qquad}                                          \tag{2}
$$
对任意固定 $J$。给定全部已读资料后计算行和，包含对角项。允许在 $S_m$ 中任意删去固定个数的位置后作为实际报告再作同一个检验，结论可同时成立。对固定有限光滑窗读数，包括所用的确定一位表，(2) 也给原格先固定 $L$ 再取实现该磁场的格距列上极限的结论。无需随机改变格点位置。

特别地当
$$
              m\le m_0=\left\lfloor
                  8^{-(3-2\kappa)}L^{2\gamma+2(1+s)\kappa-\delta}
                               \right\rfloor
$$
时 $R_m=8L$，(2) 对整个矩阵成立。在 (1) 和[振幅范围](common.md#表及参数)兼容时，$m_0$ 以 $L$ 的严格正幂趋于无穷。

## 每一段的点数

除去小于任意预定负幂的概率，所有前缀对每一枚格点及 $1\le d\le 32L$ 都有
$$
        |S_m\cap Q_d(i)|
               \le C\big((\log L)^2+m(d/L)^3\big).                 \tag{3}
$$
取二进半径后只须有限多项。若在 $n$ 位中指定 $b$ 个，前 $m$ 位落入其中的个数为 $Z$，则 $E\binom Zk=\binom bk(m)_k/(n)_k$，用下降阶乘，故 $E2^Z\le e^{bm/n}$。用 Markov 及并集即得 (3)。

## 固定好掩膜的两点

固定 $m$ 及满足 (3) 的 $S_m$。取一枚或两枚目标 $i$，给各目标互不交的开盒 $Q_{d_i}(i)$，$1/8\le d_i\le R_m$，各半径和不超过相应中心距。允许目标在 $S_m$ 外，目标本身的报告不读。给任意 $S_m$ 的子表和目标盒并集以外真磁场的任意附加资料 $\mathcal E$，后者允许私有的外部噪声。则
$$
        \left\|E\left[\prod_{i\in I}B_i\mid
                                  b_{\rm 子表},\mathcal E\right]\right\|_p
                \le C_p \prod_{i\in I}\alpha(d_i),\qquad
        \alpha(d)=(r/d)^\kappa .                                   \tag{4}
$$
只对固定有限 $p\ge2$ 取常数，支撑位于目标盒外的条件可以包括整份远报告。$\mathcal E$ 中的随机数与子表噪声独立。

给出所需的揭露估计。对固定的多重数 $l=|I|$，令 $\mathcal P_{l,p}$ 为 (4) 两侧去掉常数后的比的上确界。对固定 $L$ 它有限。先证一枚的各阶，再证两枚。固定一枚 $i$，其余称 $I'$，记 $B'=\prod_{k\in I'}B_k,\ A'=\prod_{k\in I'}\alpha(d_k)$。先读 $\mathcal E$ 和距 $i$ 至少 $d_i/4$ 的子表部分。由[有界中间读数](../witten/proxy.md#有限秩部分的有界原像)，将 $B_i$ 换为支在 $Q_{d_i/8}(i)$ 内、模至多 $C\alpha(d_i)$ 的 $V$，对当前条件平均的误差在 $p$ 阶中至多 $C_{p,J}(r/d_i)^J$。因为 $r\le L^{-s}$ 且所有所需半径只到 $8L$，可以任取高阶，使这类误差小于所需的所有固定负幂。
将 $V$ 作为 $I'$ 的附加资料，由低次结论，初始预测在 $p$ 阶至多 $C_p\alpha(d_i)A'$。

余下按距 $i$ 从远到近排列。当前位为 $k$，$d=|k-i|<d_i/4$，此前资料为 $\mathcal F$。对 $B_iB'$ 的条件均值，新增 $b_k$ 的鞅差恰为
$$
        \frac{a b_k\operatorname{Cov}(B_iB',B_k\mid\mathcal F)}
                         {1+a b_k E[B_k\mid\mathcal F]} .
$$
协方差在 $p$ 阶至多 $C_p(1+\mathcal P_{l,p})\alpha(d)^2 A'$。确实，按此次距离取中间替代 $V$，其支撑半径至多 $d/8$。乘积项 $E[V B' B_k\mid\mathcal F]$ 中，$V$ 可作为 $I'\cup\{k\}$ 的外部资料。给 $k$ 取半径 $d/4$，仍与 $I'$ 各盒不交，得 $C_p\mathcal P_{l,p}\alpha(d)^2 A'$。两个条件均值之积在 $l=1$ 时用 $V$ 的上确界和一枚的 $\mathcal P_{1,p}$。当 $l=2$，对 $B'$ 和 $B_k$ 分别用已证的一枚 $2p$ 阶，得到同样界。此前所有已读的近位之窗距 $i$ 至少 $d-r$，故替代时的空隙够用。

按[鞅差平方和](../witten/reveal.md#对空间档求平方和)，所有新增的 $p$ 阶费用除以 $\alpha(d_i) A'$ 后至多为 $C_p(1+\mathcal P_{l,p})$ 乘
$$
 \begin{aligned}
   \frac a{\alpha(d_i)}
          \left(\sum_{k\in S_m,\ 0<|k-i|<d_i/4}\alpha(|k-i|)^4\right)^{1/2}
     &\le C a r^\kappa d_i^\kappa
               \left(\log L+
                      \sqrt{m/L^3}\, d_i^{3/2-2\kappa}\right)\\
     &\le C\left(L^{\kappa-\gamma-s\kappa}\log L+
                                                       L^{-\delta/2}\right).
 \end{aligned}
$$
第一行按 (3) 对二进距离求和，$3-4\kappa>0$。第二行用 $d_i\le R_m$。两项都趋零，故对每个所需 $p$ 取 $L$ 充分大可吸收 $\mathcal P_{l,p}$，得到 (4)。子表在整个计算中固定，不在看到数据后挑选。

## 返回真实后验

对任意两位 $i,k\in S_m$，先给出 $S_m$ 中余下的位。令 $d=\min(|k-i|/4,R_m)$。两位条件协方差为
$$
             c_{ik}=a^2\operatorname{Cov}(B_i,B_k\mid b_{S_m\setminus\{i,k\}}).
$$
由 (4) 两枚的 $p$ 阶和一枚的 $2p$ 阶，$\|c_{ik}\|_p\le C_p a^2\alpha(d)^2$。两位每种符号的条件联合概率至少 $1/16$，故由[同一后验下的公式 (4)](erase.md#两枚方向和一行平方和)，$(C_{S_m})_{ik}$ 也有这个界。对角方差逐样本至多 $C a^2$。将每一项的高矩界乘以 $L^{\delta/4}$ 作阈值，对任意预定的 $J$ 先取足够高的固定矩，允许在全部 $m$、两位和规定的有限删位中求并。

除去这些例外，(3) 和 (1) 给每行
$$
      C a^2\left[1+L^{\delta/4} r^{2\kappa}
                \left((\log L)^2+\frac{m R_m^{3-2\kappa}}{L^3}\right)\right]
                                 \le L^{-\delta/2}
$$
在 $L$ 充分大时成立。这就证明了 (2)。传回原格时固定 $L$，所有符号串的条件概率分母均有正下界，联合磁窗按既定子列收敛。可先把右端阈值取原来的一半，以上严格幂仍足够，再用有限串概率收敛。所以原格上极限也有同一例外概率界。这里只对没有额外 $\mathcal E$ 的最后 (2) 主张原格结论，没有先假设任意原格外角同连续磁场完全等价。

### 尚余的部分

记 $C^{\rm far}_{S_m}$ 为只保留 $|i-k|>R_m$ 的矩阵，$m\le m_0$ 时直接置零。在 (2) 的好事件上，近端为实对称矩阵，算子范数由行绝对值和上盖，故
$$
          \mathcal T\le 2\sum_{m=1}^n \frac1m+
              \sum_{m>m_0} \frac{\|C^{\rm far}_{S_m}\|_{\rm op}}{m}.
                                                                    \tag{5}
$$
$\mathcal T$ 是[揭露次序上的和](budget.md#随机次序)。坏事件只有任意负幂，不能把 (5) 直接乘指数取期望。[带例外预算](exception.md)说明如何避免这一点。若 $1/2<\Delta<3/4$，可先选 $\kappa<\Delta$ 接近 $\Delta$，$s>0$ 充分小，再取 $\gamma$ 充分接近 $3/2-(1+s)\Delta$ 的下侧，$\delta$ 充分小。这样仍可用[确定格求积](quadrature.md#确定的一位表)，且 $\log(n/m_0)/\log n$ 的上极限可预先任意小。此处仍是固定的正比例，尚缺相应后段的远区估计。
