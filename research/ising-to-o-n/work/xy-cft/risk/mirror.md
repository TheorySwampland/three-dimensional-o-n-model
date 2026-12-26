# 同一格点场的镜像高次角谐波

三维自由 XY 取 $\beta_\chi$，假设非零全格距磁极限。由[严格指数](../endpoint/strict.md)有 $p_0=2\Delta\in(1,3/2)$，记 $a=1/L$、$c_a=b(a)^2L^3=L^{3-p_0+o(1)}$。本页把[逐点抽取](../entropy/order.md)移到同一份样本内的镜像位置。以下为研究推导，待复核。

## 估计

令 $\vartheta$ 为过整数格层的坐标反射，$I$ 在其一侧，包含于边长 $O(L)$ 的盒。每点 $x\in I$ 到反射面的距离至少 $L^{1-\delta}$。各点任选 Borel 函数 $f_x$，在两个角上满足
$$
      |f_x|\le1,\qquad \widehat f_x(m,n)=0\quad(|m|+|n|<3).
$$
则可选 $\delta,\epsilon>0$ 使对所有 $k\ge1$ 有
$$
      \boxed{\qquad
        \left\|c_a^{-1}\sum_{x\in I}
                f_x(\theta_x,\theta_{\vartheta x})\right\|_k
                          \le C L^{-\epsilon} k^{1-\epsilon} .
            \qquad}                                                \tag{1}
$$
允许函数依格距改变。特别地 $L^\epsilon$ 倍的绝对值在任一固定指数下有一致矩母函数。若总次数只有二，$\cos(\theta_x-\theta_{\vartheta x})$ 在固定正物理间隙的整盒上已有常数量级的归一均值。

## 指定一对频率

先设 $f_x(\theta,\omega)=d_x e^{\mathrm i(m\theta+n\omega)}$，$|d_x|\le1$，$M=|m|+|n|\ge3$，令 $F$ 为未除 $c_a$ 的和。记 $1<p<p_0$，后面令 $p$ 充分近 $p_0$。对偶数阶 $k$ 展开 $|F|^k$。把 $k$ 个位置 $x_i$ 独立均匀放在包含 $I$ 的边长与 $L$ 同阶的盒中，保留 $x_i\in I$ 的指示，写
$$
         R_i=\sum_{j\ne i}(1+|x_i-x_j|_\infty)^{-p}.
$$
[取出小行和的复荷标签](../entropy/order.md#只抽取小行和的标签)直接用于 $2k$ 个位置，每个位置的荷为 $\pm m$ 或 $\pm n$。同一槽的另一位置距离至少 $2L^{1-\delta}$，不同槽间的反射距离至少为原距离。因此每一项的相关函数绝对值至多
$$
       \prod_{i=1}^k
            \min\big(1,C_p M (R_i+L^{-(1-\delta)p})\big)^{M/2}.    \tag{2}
$$
抽取标签时把反射两处都列作位置，计算体积时仅有原来的 $k$ 个独立位置。这也允许 $m,n$ 中有一个为零。

固定 $1<\gamma<\min(3/2,3/(2p_0))$，将 (2) 中的 $M/2$ 降至 $\gamma$。由[早邻居估计](../entropy/order.md#早邻居的数目)及[行和的求和](../entropy/residual.md#三份以上的单腿)，有
$$
  \mathbb E_{\rm pos}\prod_{i\in J} R_i^\gamma
                   \le C^k (kL^{-p})^{\gamma|J|}
                  \qquad(J\subset\{1,\ldots,k\}) .
$$
确实在早邻居计数中只对 $J$ 中的槽指定邻居数，其余槽的所需成功权取零。按半径 $r$ 与占数 $j$ 作二进分档后，每个指定槽求和的上界为
$$
  C\sum_{r,j} r^{-p\gamma} j^\gamma
        \min\big(1,C k r^3/(j L^3)\big)^\tau
        (L/r)^\rho
                 \le C'(k L^{-p})^\gamma .
$$
取 $p\gamma<3\tau<3/2$、$0<\rho<3\tau-p\gamma$。附加因子 $(L/r)^\rho$ 用来按权 $(r/L)^{\rho/(\gamma-1)}$ 施 Jensen。故由 (2) 得到
$$
             \|F/L^3\|_k\le C M^\gamma
                    (kL^{-p}+L^{-(1-\delta)p})^\gamma .             \tag{3}
$$
实数阶向上取到最近的偶数阶。

## 中高阶及全部频率

由[弱一臂及高阶求和](../entropy/order.md#向较高阶接力)，有某 $b_0>0$ 使给定半径 $s$ 盒外后，中心的第 $j$ 次谐波预测模至多 $(Cs^{-b_0})^{|j|}$。取 $s=\lfloor L^{1/4}\rfloor$。把 $I$ 分为边长 $s$ 的小块，按块坐标模十着色。对每色同时取扩大邻域和它们的镜像。因 $\delta<1/2$，足够大 $L$ 时诸邻域两两隔开。给定共同外部后，各块和条件独立，单项的预测模至多 $(Cs^{-b_0})^M\le C's^{-3b_0}$。后一界对任意 $M\ge3$ 一致。每块和的模至多 $Cs^3$，有界变量的次高斯估计给
$$
                \|F/L^3\|_k\le C L^{-3b_0/4}
                                           +C\sqrt{k}\,L^{-9/8}.   \tag{4}
$$

先取充分小的 $\eta>0$，使在 $L^{p_0-\eta}\le k\le L^{p_0+\eta}$ 上 (4) 右侧至多 $CL^{-2\eta}$。更高阶用 $|F|\le CL^3$。再取 $p$ 充分接近 $p_0$，$\delta>0$ 充分小，使
$$
       \gamma(p_0-p)<\eta(\gamma-1)/2,\qquad
                   (1-\delta)p\gamma>p_0 .
$$
对 $k\le L^{p_0-\eta}$ 用 (3)，除以 $k c_a/L^3$。合并三段对某 $\epsilon_0>0$ 得
$$
                        \|F/c_a\|_k\le C M^\gamma k L^{-\epsilon_0}. \tag{5}
$$

对一般 $f_x$ 先按格点总奇偶性拆成两组。反射保持这个奇偶性，同组的不同对也无公共点。给定另一奇偶类的全部角后，组内各角条件独立。故各函数减去条件均值的和除以 $c_a$ 后，$k$ 范数至多 $C\sqrt k L^{p_0-3/2+o(1)}$。条件均值按二重 Fourier 级数绝对展开，因两处单点条件角密度均为场长至多 $6\beta_\chi$ 的 von Mises 密度。每对频率的条件和除以 $c_a$ 后，一方面由条件 Jensen 得到 (5)，另一方面有确定上界
$$
             C L^{p_0+o(1)} C^M/(|m|!\,|n|!) .
$$
取前者 $1-\epsilon$ 次幂、后者 $\epsilon$ 次幂，$\epsilon>0$ 充分小，对所有频率求和即得 (1)。未要求原函数有连续性。
