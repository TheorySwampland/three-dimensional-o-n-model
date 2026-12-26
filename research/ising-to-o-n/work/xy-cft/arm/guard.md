# 用局部二点测试跨过任意尺度间隙

**研究推导，待复核。** 沿用[大跳速率](jump.md)中的三维自由 XY、临界点 $\beta_\chi$、非零全格距极限及标准柱曲率界。把[保留整管](corridor.md#串接)换成保留一列二点读数。这允许在整座格块发出根闭迹，包括管内的点。

## 测试列

固定一条嵌套二进格块列
$$
       B_0\supset B_1\supset\cdots\supset B_n\ni i,
       \qquad s_j=\operatorname{side}(B_j),\qquad
                                s_j/s_{j-1}\le e^{-M},\qquad n\ge1 .
$$
$o_j$ 是 $B_j$ 中依该格块选定的一点，另置 $o_{n+1}=i$。给定任意小的 $\epsilon>0$，$M$ 和 $s_n$ 足够大时，可以为 $0\le j\le n$ 选择有限个[普通二点测试](jump.md#测试) $J\in\mathcal T_j$ 及其容差 $\eta_J\in(0,1]$。对 $j<n$，这些选择只用至 $B_{j+1}$ 的格块及预定的边长表。它们有下列性质。

1. 在任一削弱图 $q$ 上，若每个 $J_\infty-J(q)\le\eta_J$，则
   $$
        G_q(i,y_0)\ge e^{-C_* n}g_{s_0},
             \qquad y_0=o_1+s_0e_1 .                               \tag{1}
   $$
   $J_\infty$ 在全格自由极限计算。$C_*$ 可以依赖 $\epsilon$，与 $M$ 和实际间隙无关。全部测试的支撑离 $B_0$ 至多 $3s_0$。
2. 若起图 $q_1$ 在 $B_0$ 的 $L s_0$ 邻域完整，$L$ 充分大，则 $J_\infty-J(q_1)\le\eta_J/2$。
3. 令 $1\le k\le n$，$J\in\mathcal T_j$，
   $$
                a_{kJ}=2^{-|j-k|-5}\eta_J .
   $$
   对任意 $p\le q$，有
   $$
   \begin{aligned}
      &\sum_{J\in\mathcal T_j}
       \left[\mathcal R_{B_k,p}
           (\mathbf1_{D_J(q,U)>a_{kJ}})
          +a_{kJ}^{-1}\mathcal R_{B_k,q}(D_J(q,U))\right]
          \le \epsilon e^{-c_*M\,\operatorname{dist}(k,[j,j+1])} .
   \end{aligned}                                                     \tag{2}
   $$
   这里 $c_*>0$ 固定。相邻两次跳删都可能影响连接两级的读数，故只计离该区间的距离。

## 每级的一列体窗

取大常数 $A$ 和小常数 $\delta$，均与 $M$ 无关。第 $j\ge1$ 级在
$$
        o_{j+1}+\delta s_j e_1
                \quad\text{至}\quad o_j+A s_j e_1
$$
的线段上依次放置边长 $h_j=\lfloor\delta s_j/100\rfloor$ 的体窗。中心含两端，相邻中心距在 $[3h_j,5h_j]$，格点取整后适当放宽。窗数至多 $C A/\delta$。窗内所有点距 $i$ 至少 $\delta s_j/2$，因为 $s_{j+1}\ll\delta s_j$。以 $Y_j$ 和 $V_j$ 表首尾窗的均匀概率，另记 $Y_0=\delta_{y_0}$。以下在二点的任一端使用概率时指独立平均。

$\mathcal T_j$ 包含每个窗内的平均二点、相邻两窗之间的平均二点，都以 $g_{h_j}$ 为单位。此外 $\mathcal T_n$ 还含 $G_q(i,Y_n)/g_{h_n}$。容差统一为小常数 $\eta_0$。于是这些相邻及起点的平均核均有 $c g_{h_j}$ 下界。每窗按[两外端乘积 (3)](../amplitude/point.md#通过一枚窗连接两端)裁去至多 $C\sqrt{\eta_0}$ 比例的点后，对余下均匀概率 $f$ 有
$$
             G_q(x,y)\ge c'G_q(x,f)G_q(f,y)/g_{h_j}
$$
对任意两枚非负端权成立。各相邻下界在裁剪后仍有效，因各点对分离且有 $C g_{h_j}$ 上界。只要再有
$$
          G_q(Y_j,V_{j+1})\gtrsim g_{R_j},
         \qquad R_0=s_0,\qquad R_j=\delta s_j\ (1\le j<n),          \tag{3}
$$
且此处下界常数统一于 $A,\delta,\eta_0$，则同样可在取小 $\eta_0$ 后作裁剪。由 $g_{R_j}\asymp g_{h_j}$ 于 $j\ge1$，按[逐窗串接](corridor.md#串接)得到 (1)。

## 一道长间隙

以下 $0\le j<n$，取原点 $o_{j+1}$，简写 $R=R_j,Y=Y_j$。令
$$
    r_N=A s_{j+1},\qquad r_m=2^{N-m}r_N ,
    \qquad K_m=K 2^{\omega \min(m,N-m)} .
$$
其中 $0<\omega<1/4$ 足够小，$K$ 足够大，选 $N$ 使
$r_0\in[R/(100K),R/(50K)]$。$M$ 足够大时 $N\ge1$。对 $0\le m<N$，令 $Z_m,W_m$ 分别为 $r_m e_1,K_m r_m e_1$ 处单位点权，$Z_N=V_{j+1}$。记 $l_m=K_m r_m$。以下测试加入 $\mathcal T_j$，
$$
  \begin{array}{c|c}
             J(q)&\eta_J\\ \hline
     G_q(Y,Z_0)/g_R &\eta_0\\
     G_q(W_m,Z_{m+1})/g_{l_m}
                   &\eta_0 2^{-\omega\min(m,N-m)}\quad(0\le m<N).
  \end{array}
$$
这些都是分离端对的平均，所用倍率常数一致。特别 $Z_N$ 支撑距原点约 $r_N$，宽度只需小于 $r_N/100$。

首个测试给 $G_q(Y,Z_0)\ge c_0 g_R$，$c_0$ 固定。按[四端行列式 (2)](root.md#两个有限图不等式)以及[裂腿 (3)](../pole/history.md#结论)，
$$
   G_q(Y,Z_{m+1})G_\infty(W_m,Z_m)
       \ge G_q(Y,Z_m)G_q(W_m,Z_{m+1})
                    - C g_R g_{l_m} K_m^{-\alpha} ,                 \tag{4}
$$
其中 $0<\alpha<D_2-2\Delta$。确实四点误差放大全格后是两根同号外腿 $Y,W_m$ 和两根同号内腿 $Z_m,Z_{m+1}$，外腿距原点至少 $l_m$ 的固定倍，内腿在半径 $2r_m$ 内。所有位置独立平均。

由[相对梯度](../../large-charge/relativegradient.md)及正规变化，
$$
   |G_\infty(W_m,Z_{m+1})-G_\infty(W_m,Z_m)|
                           \le C g_{l_m}/K_m .
$$
用测试容差后，(4) 除以 $G_\infty(W_m,Z_m)\gtrsim g_{l_m}$，右侧相对 $G_q(Y,Z_m)$ 减少的量至多为
$$
               C g_R\left(K_m^{-\alpha}
                       +\eta_0 2^{-\omega\min(m,N-m)}\right).
$$
取 $\alpha<1$ 即可。固定 $\omega$ 后，先取 $K$ 大，再取 $\eta_0$ 小，使这些误差的和小于 $c_0g_R/2$，统一于 $N$。得到 (3)。这里 $G_\infty(W_m,Z_m)$ 只用来上界现图左侧的第二因子。

对所有尺度 $h$ 的测试，初图完整邻域给出的损失至多
$C g_{L s_0/4}/g_h\le C'(h/(L s_0))$。由[六面反射和留盒比较](transfer.md#真实外端)可逐对使用。只有长间隙的测试容差随 $m$ 减少，而 $l_m/s_0\lesssim2^{-(1-\omega)m}$，所以 $L$ 足够大时有性质 2。

## 速率总和

固定[大跳 (1)](jump.md#测试)中的 $\sigma>1,\nu>0$，几何常数统一，故该文的 $P$ 也可统一，取 $P\ge1$。以下逐项使用该式，另乘 $a_{kJ}^{-1}$ 的项也已包含在同一个 $a_{kJ}^{-P}$ 内，只需适当增大 $P$。取 $\omega>0$ 使
$$
           (4P+4)\omega<\min(\sigma,\nu,1).
$$
此后 $K,\eta_0$ 按上节固定。下文的常数允许依赖这些参数。

先计第 $j\ge1$ 级的一列体窗。若 $k\le j$，每项的尺度比为 $h_j/s_k\lesssim\delta e^{-M(j-k)}$。若 $k>j$，所有端点到 $B_k$ 至少 $c\delta s_j$，故可用大跳第二行，$F$ 有界。全部之和至多
$$
     C2^{P|j-k|}\frac A\delta
        \begin{cases}
          \delta^\sigma e^{-\sigma M(j-k)},& k\le j,\\
          \delta^{-\nu} e^{-\nu M(k-j)},& k>j .
        \end{cases}                                                  \tag{5}
$$

再计第 $j<n$ 级后的长间隙。$k\le j$ 时必有 $j\ge1$。首项的尺度比为 $R/s_k\le\delta e^{-M(j-k)}$，其余各项有
$$
             l_m/s_k\le C\delta e^{-M(j-k)}
                                          2^{-(1-\omega)m}.
$$
因此乘上各 $a_{kJ}^{-P}$ 求和仍由 (5) 首行控制。

当 $k\ge j+1$，$B_k\subset B_{j+1}$。各间隙测试的端点到 $B_k$ 至少是 $c r_m$，首项取 $m=0$，故可用 $F\le C K_m$，其中 $A$ 取大于固定常数。又有
$$
          s_k/l_m\le A^{-1}e^{-M(k-j-1)}2^{-(N-m)} .
$$
首项以 $R$ 替换 $l_0$ 也有此界。乘 $F^P a_{kJ}^{-P}$ 后仍有几何和，因此这部分至多
$$
              C2^{P|j-k|} A^{-\nu} e^{-\nu M(k-j-1)}.               \tag{6}
$$
先把 $A$ 取大压低 (6)，再把 $\delta$ 取小使 (5) 首行在 $k=j$ 足够小。最后取 $M$ 足够大就得到 (2)，例如可取 $c_*=\min(\sigma,\nu)/4$。这也说明 (1) 中串接的代价可在规定级间距前固定。
