# 条件符号的 FK 簇能留下多少方差

**研究推导，待复核。** 假设 W 及[可积二荷纪录](README.md#模型与假设)。给定第一轴绝对值 $l_i=|s_i^1|$，第一轴符号是零场 Ising，耦合为 $\beta_* l_i l_j$。在同号边上独立以概率 $1-\exp(-2\beta_* l_i l_j)$ 开边，异号边不开。给定绝对值及边后，连通簇 $B$ 的符号 $\sigma_B$ 是独立公平符号。两步可由边权
$e^{-J}[1+(e^{2J}-1)\mathbf1_{\{\sigma_i=\sigma_j\}}]$
直接验证。用[磁窗单位](recover.md)，记
$$
        m_B(u)=\sqrt2\sum_{i\in B}l_i u_i,\qquad
        M(u)=\sum_B \sigma_B m_B(u).
$$
本页重现窗使用 $k=1$，不需要在 Ising 图上用向量稳定性。

## 小质量部分的统一幂界

固定非负光滑紧支体窗 $v$。令 $b=2-\rho$。按先送偶周期体积、再沿共同子列送 $R$ 的上极限，对 $0<\epsilon<1$ 有
$$
 \boxed{\quad
 \limsup\mathbb E\sum_{B:\ m_B(v_R)\le\epsilon}m_B(v_R)^2
                         \ \lesssim_v\epsilon^\gamma,\qquad
           \gamma=\frac{4b}{3+2b}.
 \quad}                                                             \tag{1}
$$
门槛看的是整簇在磁窗内的加权质量，不用直径大小或边数。若 $v$ 非零，则 $\liminf\mathbb E\sum_B m_B(v_R)^4>0$，因为可取固定小门槛，使大簇部分仍占正方差。对原场四点这不是直接的下界。准确地，写 $S=\sum_Bm_B(v_R)^2$，由独立符号
$$
        C_0(v_R)^2-\mathbb E M(v_R)^4/3
             =\tfrac23\mathbb E\sum_Bm_B(v_R)^4-\operatorname{Var} S .
$$
所以 W 迫使 $S$ 的方差也有正底。

## 独立偏置代替实场

写 $m_B=m_B(v_R)$，$I=\{B:m_B\le\epsilon\}$，$P=\sum_{B\in I}m_B^2$。取 $t=1/\epsilon$，在 $P\le n$ 时使用密度
$$
               L=\prod_{B\in I}(1+t m_B\sigma_B),
$$
其余情形取 $L=1$。保持所有簇与绝对值的分布，$\mathbb E L^2\le e^{t^2 n}$，相对熵至多 $t^2\mathbb E[P\mathbf1_{P\le n}]$，因为给定簇后可用二次密度矩的对数上控条件熵。对[重现窗](recover.md#有限维随机窗) $A$ 有精确式
$$
              t^{-1}\mathbb E L M(A)
               =\mathbb E\mathbf1_{P\le n}\sum_{B\in I}m_B m_B(A).
$$
记 $p_n=\limsup\mathbb E[P\mathbf1_{P\le n}]$。把 $A$ 换成 $v_R$ 的误差由 Cauchy 上控，上极限至多 $C\sqrt{p_n}r^b$，因为
$\mathbb E\sum_B m_B(v_R-A)^2=\mathbb E C_a(v_R-A)$。保留 $A$ 的部分用[有限维费用 (3)](window.md#有限维观察的费用)，得
$$
        p_n\lesssim r^b(\sqrt{p_n}+\epsilon r^{-3/2}).
$$
$\mathbb E P^2\le\mathbb E M(v_R)^4$ 一致有界，故送 $n\to\infty$ 得同式于 $p=\limsup\mathbb E P$。吸收得 $p\lesssim r^{2b}+\epsilon r^{b-3/2}$，取 $r\asymp\epsilon^{2/(3+2b)}$ 即证 (1)。

## 任一固定体窗内的簇测度

沿进一步子列，在 $\operatorname{supp}v$ 上按质量递减排列有限测度
$$
               \mu_B=\sqrt2\sum_{i\in B}l_i v_R(i)\delta_{i/R}.
$$
平局使用不读符号的规则，末端填零。可取得逐坐标弱测度的联合分布极限 $(\mu_j)_{j\ge1}$，其质量 $p_j$ 递减且 $\mathbb E\sum_jp_j^2=G(v,v)$。事实上每一坐标由 $\mathbb E S\lesssim1$ 紧。排在 $J$ 之后而质量大于 $\epsilon$ 时必有 $S\ge J\epsilon^2$，所以尾平方和期望的上极限至多
$C(\epsilon^\gamma+1/(J\epsilon^2))$。固定坐标的二次矩由 $S$ 的二次矩界传递，可令尾项消失。于是对一切连续测试 $h$，有同时成立的分布表示
$$
                 X(vh)=\sum_{j\ge1}\sigma_j\mu_j(h)                  \tag{2}
$$
即两边的所有有限维律相同。右方符号独立公平且独立于整列测度，级数逐测试均方收敛。对光滑测试直接由尾平方和得出，再用一致逼近。也可把两边实现于同一联合极限。特别
$$
       \mathbb E\sum_j \mu_j(dy)\mu_j(dz)
                           =v(y)G(y-z)v(z)\,dy\,dz .                \tag{3}
$$
这给出所有 $\mu_j$ 同时无原子，且对每个 $0<s<3-\rho$ 都有有限 $s$ 能量，因为 (3) 对 $|y-z|^{-s}$ 可积。

## 质量幂和的两端

若 $v\not\equiv0$，则几乎必然
$$
   \boxed{\quad \sum_j p_j^{6/5}=\infty,\qquad
              \mathbb E\sum_j p_j^q<\infty\quad(2-\gamma<q\le2).
          \quad}                                                    \tag{4}
$$
后一式先在有限图按 $(2^{-l-1},2^{-l}]$ 分组用 (1)，过极限时可先固定有限组，用稍宽的开区间和非负下半连续性，再求和。大于一的部分由二阶和控制。

为证前一式，取 $v$ 有正下界的小立方体，将它等分为边长 $r$ 的小格 $D$，用 $Z_D=X(v\mathbf1_D)$。格边界由 (3) 知几乎必然不带质量，(2) 可用光滑逼近传到这组测试。记 $q=6/5$。若在正概率事件上 $\sum p_j^q<\infty$，则给定这种测度列有
$$
 \mathbb E_\sigma\sum_D |Z_D|^q
    \le \sum_D(\sum_j\mu_j(D)^2)^{q/2}
    \le\sum_j\sum_D\mu_j(D)^q\longrightarrow0 .
$$
末步对每个 $j$ 用无原子和网格收细，再用 $p_j^q$ 作支配。另一方面在物理高斯律下，每格标准差至少 $c r^{5/2}$，由 $G(u)\gtrsim1/|u|$。对任意 $\tau>0$，期望有至多 $C\tau$ 比例的格满足 $|Z_D|\le\tau r^{5/2}$。故以至少 $1-2C\tau$ 的概率，$\sum_D|Z_D|^q\ge c'\tau^q$，用的是格数 $\asymp r^{-3}$。先送 $r$ 至零再送 $\tau$ 至零即矛盾。此处没有假定不同格独立。

因此在这个分支，即使极限磁场高斯，每个体窗内也必须有无穷多个非零簇测度，且小质量尾不再额外贡献高斯方差。式 (2) 并不使给定簇后的场成为高斯，仍需排除随机簇混合后产生高斯律的可能。
