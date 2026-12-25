# 两端各走若干步的正平方与相交位置的修正

**研究推导，待复核。** 三维最近邻 XY，$0<\beta\le\beta_c$。在[径向输运](escape.md)中让两端各走 $m$ 步。若各臂单独付停留积分中的阶乘，合成的量一定非负。真实的积分在两臂多次到达同一点时要合并次数，不保证符号。以下把两者之差精确展开成一批正权乘以较短的真实余项。结果给出任意异态的一个必要条件，涉及的删弱只来自两臂上作了记号的前段。尚没有估计这批正权的总量。

## 共用的停留积分

固定根 $x$ 和任意 Gibbs 态 $\eta$，$\pi$ 是平移不变自由态。写 $J_{ij}=\beta/2$ 于格邻边，非邻为零。令 $t_i\in[0,1]$，仅有限多处异于一。沿用[平方半径](escape.md#图和变化的半径)，对 $\mu=\pi,\eta$ 记
$$
  Z_\mu(t)=\mu\exp\left[2\sum_{i\sim j}J_{ij}
                 (\sqrt{t_i t_j}-1)s_i\cdot s_j\right],
  \qquad H^\mu_{ij}(t)=Z_\mu(t)\sqrt{t_i t_j}
                                       \,\mu_t(s_i\cdot s_j).
$$
边和每边计一次，$\mu_t$ 是所示重权后的概率。置 $L(t)=Z_\eta(t)/Z_\pi(t)$。有 $L(\mathbf1)=1$，减小任意半径时 $L$ 只增不减，且 $H^\eta_{ij}(t)\le L(t) H^\pi_{ij}(t)$，见[任意外角的逐荷比较](../../../ising-to-o-n/work/lee/phase/exterior.md#对-gibbs-态的推论)。

记 $I_i f(t)=\int_0^{t_i}f(t^{i=s})\,ds$，其中只改第 $i$ 项。由单点积分，
$$
      H^\mu_{ij}= \mathbf1_{i=j} I_i Z_\mu
                           +\sum_a J_{ia} I_i H^\mu_{aj}.             \tag{1}
$$
异点是[径向等式](escape.md#图和变化的半径)的单份未归一版本，同点用 $H^\mu_{ii}=t_i Z_\mu$ 及 $t_i\partial_i Z_\mu=\sum_a J_{ia} H^\mu_{ai}$。对任意有限步格路 $\gamma$ 写
$$
      J_\gamma=\prod_{e\in\gamma}J_e,\qquad
      I_\gamma=\prod_i I_i^{k_i(\gamma)}
$$
其中 $k_i$ 是从 $i$ 出发的步数。积分可交换，空路及零次幂均允许。

给定 $i,j$，从 $i,j$ 分别出发的两条路 $\gamma,\zeta$，终点记作 $a,b$。对整数 $u,v\ge0$ 定义
$$
       R^\mu_{u+v}(i,j;t)
        =\sum_{|\gamma|=u,\ |\zeta|=v}
                        J_\gamma J_\zeta
                           (I_\gamma I_\zeta H^\mu_{ab})(t).
$$
它只依赖步数和。事实上从任一臂延伸一步，由 (1) 扣去原来两臂同终点的项所给的 $I_a Z_\mu$。两臂同终点时，倒读第二臂拼合，连同 $I_a$ 正好使整条路每一处停留含最后的终点各计一次。因此
$$
    R^\mu_l(i,j;t)=H^\mu_{ij}(t)
           -\sum_{h<l}\ \sum_{\substack{\xi:i\to j\\|\xi|=h}}
                        J_\xi (I_\xi I_j Z_\mu)(t).                  \tag{2}
$$
其中 $h$ 从零开始。特别
$$
        R^\pi_l\ge0,\qquad R^\eta_l(i,j;t)\le L(t)R^\pi_l(i,j;t).
                                                                        \tag{3}
$$
第一式直接用 $H^\pi$ 逐项非负。第二式在被扣掉的项中用 $L(s)\ge L(t)$ 于 $s\le t$。

## 分开两臂得到正平方

固定 $m\ge1$。只变动距 $x$ 至多 $m$ 步的点集 $U$ 上的 $t$。若 $a,b$ 处在同一格子奇偶类，则
$$
      H^\mu_{ab}(t)=\sum_{n\in\mathbb N_0^U} C^\mu_{ab}(n)t^n
$$
且每个 $n$ 的矩阵 $C^\mu(n)$ 在该奇偶类上实对称半正定。为此，在更大一盒给定外角。在偶点用 $w_i=z_i$，奇点用 $w_i=\bar z_i$，其中 $z_i$ 为物理自旋的复记法。未归一权为
$$
         |A(w)|^2,\qquad A(w)=
            \exp\left(\sum_{i\sim j}J_{ij}w_iw_j+\sum_i h_i w_i\right)
$$
将 $w_i$ 换成 $\sqrt{t_i}w_i$ 后的值，外角只给复场 $h_i$。对 $w_a A(w)$ 与 $w_b A(w)$ 同样代换，对 $U$ 上各单项式次数分别取内积，在其余点积分再取实部。除以原盒在 $t=\mathbf1$ 时的配分，按真实外角取平均，即得所需系数。因为矩阵对角的系数和有限，非对角级数在所用范围绝对收敛。这一构造与[单侧正交向量](score.md#直接构造)使用同一个 Hardy 空间。

对多指标写
$$
      w(n,k)=\prod_i\frac{n_i!}{(n_i+k_i)!}.
$$
它是 $I_\gamma$ 作用于 $t^n$ 后在 $\mathbf1$ 处的值。现在令两臂从 $x$ 出发，各走 $m$ 步，写 $k=k(\gamma),l=k(\zeta)$，定义
$$
       B^\mu_m=\sum_{\gamma,\zeta}J_\gamma J_\zeta
                      \sum_n C^\mu_{ab}(n)\,w(n,k)w(n,l).
$$
同奇偶类的半正定给出
$$
                             B^\mu_m\ge0 .                            \tag{4}
$$
而 $R^\mu_{2m}(x,x;\mathbf1)$ 用的正是 $w(n,k+l)$。不能在 (4) 中直接替换。

## 只在相交位置作记号

以下构造一份有限正测度 $\Lambda_m$，点为 $(a_0,b_0,s,h)$，分别表示两臂截断位置、当时半径表和剩余总步数。它与 $\mu$ 无关。所需等式是
$$
       B^\mu_m=R^\mu_{2m}(x,x;\mathbf1)
                  +\int R^\mu_h(a_0,b_0;s)\,d\Lambda_m .             \tag{5}
$$

用单坐标的 Vandermonde 等式
$$
  \frac{(n+k+l)!\,n!}{(n+k)!(n+l)!}
        =\sum_{d\le\min(k,l)}
                   \binom{k}{d}\binom{l}{d}\frac{d!n!}{(n+d)!}.
$$
可将右边乘 $\binom{n+l}{l}$ 后作普通二项卷积。逐点在每臂出发中各选 $d_i$ 次作红记号。引入独立的 $r_i$ 服从 $\operatorname{Beta}(1,d_i)$，$d_i=0$ 时取 $r_i=1$。其 $n_i$ 次矩恰为末项的阶乘比。因此在每对路上，$B_m^\mu$ 的贡献可以先用 $I_\gamma I_\zeta$ 作用于 $H^\mu_{ab}(rt)$ 再在 $t=\mathbf1$ 求值，并对所有红色方案及相应的 $r$ 求和积分。全部 $d_i=0$ 的项给 (5) 的首项。

对任意其余方案，变量代换给
$$
   \big[I_\gamma I_\zeta (H^\mu_{ab}(r\,\cdot))\big]\!(\mathbf1)
       =\prod_i r_i^{-k_i-l_i}
                          (I_\gamma I_\zeta H^\mu_{ab})(r).
$$
每次出发把 $r_i^{-1}$ 展开为 $1+(r_i^{-1}-1)$，选后一项时添蓝记号。可和红记号重合。因为 $d_i=0$ 时蓝记号付零，只在两臂共同到过并选了红记号的位置才能有蓝记号。

把两臂各自截在最后一处有记号的出发走完之后。若 $\gamma_0,\zeta_0$ 是两条前段，终点 $a_0,b_0$，则所有记号和 $r$ 的取法都已由前段及记号决定，余下各步不作任何选择。付前段权 $J_{\gamma_0}J_{\zeta_0}$、全部蓝记号的因子及相应 $r$ 的概率律，再按 $(I_{\gamma_0}I_{\zeta_0})(r)$ 的积分核读 $s$。将 $h=2m-|\gamma_0|-|\zeta_0|$ 连同 $a_0,b_0,s$ 记录，所有方案求和便是 $\Lambda_m$。对后段求和，得到 (5)。这里每条前段的最后一步必须有记号，两条前段的红记号次数逐点相等，至少有一处正数。没有要求后段避开前段。蓝记号的负幂无积分发散，因为前段积分在对应点带有 $r_i$ 的幂，指数恰是两条前段在该点的总出发数，不小于蓝记号数。固定 $m$ 时各种有限加法和积分都合法。

## 异态要付的代价

若 $\eta\ne\pi$，选一条有严格亏损的邻边并取其一端 $x$。则
$$
     c_x=\int_0^1\big[ Z_\eta(t^{x=u})-Z_\pi(t^{x=u})\big]\,du>0 ,
                   \qquad t=\mathbf1 ,
$$
因为括号内非负且在 $u=1$ 处导数严格负。用 (2) 中 $h=0$ 的项即有
$R^\eta_{2m}(x,x;\mathbf1)\le R^\pi_{2m}(x,x;\mathbf1)-c_x$。合并 (3) 至 (5) 得
$$
 \boxed{\qquad
      c_x\le R^\pi_{2m}(x,x;\mathbf1)
             +\int L(s)\, R^\pi_h(a_0,b_0;s)\,d\Lambda_m
       = B^\pi_m+
             \int (L(s)-1) R^\pi_h(a_0,b_0;s)\,d\Lambda_m .
       \qquad}                                                       \tag{6}
$$
可以再把 $L(s)$ 放大到删去两臂所作前段的所有出发点的配分比。因为红、蓝记号只在相交处，而 $s$ 的其它变化也只来自前段的积分。

由[自由开迹](../radial/potential.md#一份普通链上累积的测试)，(6) 第一项 $R^\pi_{2m}(x,x;\mathbf1)$ 随 $m$ 趋零。仍需估计相交后留下的积分。特别地，当前并未证明连参考量 $B^\pi_m$ 自己也趋零。相遇很多次时，分开两臂的阶乘权会比真实两臂的权大很多。这是 (4) 的正性不能直接用于任意边界唯一性的原因。
