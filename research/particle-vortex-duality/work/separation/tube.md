# 有限截面的横向质量增量保住单磁的原格首态

**研究推导，待复核。** 取时间无限、任一有限连通横截面 $\Lambda$ 上的最近邻铁磁 XY，可用自由或周期横边。各时间层相同，正向时间边有共同正耦合。$X=\cos\theta$，$Y=\sin\theta$，记
$$
       H_n=\frac1{|\Lambda|}\sum_{i,j\in\Lambda}
                   E_0[s_{0,i}\cdot s_{n,j}],\qquad
       \chi=\sum_{n\in\mathbb Z}H_n,\qquad
       m=-\lim n^{-1}\log H_n,\qquad
       a=\lim e^{mn}H_n .
$$
这里 $0$ 是零场，纵场 $h\ge0$ 乘 $\sum X$。$m_T$ 是纵场中的横向整层质量。有限截面的 $m$ 正且等于一荷最低能量，$a>0$ 是**同一个格距**上一荷首态的普通单磁平方投影，见[正系数的首向量](../../../ising-to-o-n/work/lee/spectrum.md#传递算子)，普通磁和作用在真空后与一荷 Fourier 正向量内积严格正。

令整数 $R\ge1$，$c_0\le Rm\le C_0$，$h>0$。置 $B=h^2|\Lambda| R\chi$。若某个 $\eta>0$ 满足 $R(m_T-m)\ge\eta$，则只用 $c_0,C_0,\eta$ 的常数有
$$
       \boxed{\qquad h^2|\Lambda| R^2 a
                           \ge c (1+B)^{-C} .\qquad}                \tag{1}
$$
此处无柱曲率输入。不用假设一荷首值与余谱之间有统一间隙，亦无需全格极限有磁场。

例如自由截面 $|\Lambda|\le K^2 R^2$，$b_R<\beta_\chi$，临界磁单位 $v_R^2=X_R/R^3$，$h=H/(R^3v_R)$。先用本柱正层谱和 $Rm\ge c_0$ 将时间尾截到 $O(R)$，只损常数倍。对固定 $K$，直接用全格增边及固定倍率盒和，有 $\chi\le C_K X_R$。若另有 $R m_{\rm ax}(b_R)\ge c_1>0$，由[真实全格磁化率上界](../mass/limit.md#同一格距和磁单位)得 $\chi\le C_{c_1} X_R$ 与 $K$ 无关。于是固定 $H,K$ 时
$$
                  a\asymp R^2v_R^2,\qquad \chi\asymp X_R .
$$
在后一种有正全格质量的条件下，即使 $K$ 增大，下界也只损失 $(1+K)^{-C'}$。同[自由柱正场检验](../thermal/gate.md)相比，(1) 只处理一荷，但直接控制原格首态的归一投影。类似地周期截面若给定 $\chi\lesssim X_R$，(1) 可直接代入。

## 两条很长的去场区间

用[去场盒比较 (4)](cavity.md#两座去场盒)，把两个去场盒换成时间长 $2n+1$ 的两条全截面区间，中心时间相距 $2n+d$，$d\ge2$。$K^\circ(d)$ 改读
$$
           |\Lambda|^{-1}\sum_{i,j}
                    E^\circ[Y_{0,i}Y_{2n+d,j}] .
$$
$D(d)$ 同样是两份撤场的联合增压除各自因子。对任一 $\ell\ge0$ 仍有
$$
       D(d+\ell) K^\circ(d+\ell)
                   \le e^{-\ell m_T}D(d)K^\circ(d).
$$
第一色纵场下反号奇部的确切隙就是 $m_T$，见[奇谱 (2)](../thermal/gate.md#横向二点确实控制整个反号奇谱)，其符号证明不要求截面形状。两次去场增压的相互作用，用每一时间差 $j\ge d$ 至多 $j$ 对时间层，
$$
      0\le\log D(d)
          \le \tfrac12 h^2|\Lambda|
                        \sum_{j\ge d}j H_j
          \le C B e^{-md/2}.
$$
末式用层谱 $H_j\le e^{-m\lfloor j/2\rfloor} H_{\lceil j/2\rceil}$，再由 $m\asymp1/R$ 控制因子 $j$。两中心层的纵磁化**平均**均至多
$$
                           h\sum_{k>n}H_k\le C h R H_n.
$$
故同[横向核比较](../../../ising-to-o-n/work/xy-cft/arm/vacuum.md#记号与抽路)，有
$$
    H_{2n+d+\ell}
     \le \exp\{C B e^{-md/2}-\ell m_T\}\,H_{2n+d}
                                  +C h^2|\Lambda|R^2 H_n^2 .
$$
因为是整层读数，最后一项没有 $n$ 的多项式损失。

先固定截面和 $R,d,\ell$，除以 $H_{2n}$ 后送 $n\to\infty$，
$$
       e^{-m(d+\ell)}
         \le e^{C B e^{-md/2}-md-\ell m_T}
                                +C h^2|\Lambda|R^2 a .
$$
取 $d=\lceil C_1 R\log(2+B)\rceil$ 使正指数项至多一，再取 $\ell=\lceil 2R/\eta\rceil$，首项不超过左边的 $e^{-1}$ 倍。其余项给 (1)。上界用 $a\coth(m/2)\le\chi$。
