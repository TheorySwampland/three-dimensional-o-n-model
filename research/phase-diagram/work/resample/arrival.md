# 第一阶首函数在一层上的首达表示

研究推导，待复核。任意固定有限 $N\ge2$。沿用[单步转移](transfer.md)、[第一阶向量](score.md)的记号，层内指数记为 $H$，故 $M=e^{H/2}$，层间边强为 $a_i>0$。用 $x=(x_i)_{i\in B}$ 表示一层，底测度为 $\sigma$。单层真空律 $\pi=\psi_0^2\,d\sigma$。取协变向量 $F$，$PF=\ell F$，$\pi |F|^2=1$，按 $\pi(F\cdot x_o)>0$ 定向，$o$ 为截面的一点。

## 结论

有平滑非负的整体转动不变函数 $w_i(x)$，使
$$
 \boxed{\quad
       F(x)=\sum_i w_i(x)x_i,\qquad
             \|\nabla_{x_i}F(x)\|_{\rm op}\le w_i(x),\qquad
                    \pi\sum_i w_i^2\le1 .
           \quad}                                                    \tag{1}
$$
梯度在各点的单位球面切空间上。置 $W_i=\psi_0 w_i$。每个 $W_i$ 都是关于 Gram 元 $x_j\cdot x_k$ 的非负系数多项式的一致极限。特别有
$$
  \boxed{\begin{aligned}
         \pi w_i&\le \pi(F\cdot x_i),\\
      \pi w_i^2&\le \pi[w_i(F\cdot x_i)],\\
      p_{ij}&=\pi[w_iw_j(x_i\cdot x_j)]\ge0,\qquad
                       \sum_{ij}p_{ij}=1 .
 \end{aligned}}                                                      \tag{2}
$$
故球面梯度的 Hilbert–Schmidt 范数平方和的期望至多为 $N-1$，不依赖截面大小、温度或一阶能量。若有传递的截面平移对称，可将 $w$ 选得协变，此时 $p$ 的两侧边缘都是均匀律。

## 在固定层停止

取柱 $\{0,\ldots,m\}\times B$，时间零层固定为 $x$，首末层内边各计半权。时间从一到 $m$ 的自由端图有外场 $a_i x_i$ 加在 $(1,i)$ 上。记这张图的期望为 $\langle\cdot\rangle_x$。记 $K^\circ_{uv}(x)$ 为[实向量场配对估计 (1)](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)的两腿相连量。对 $1\le n\le m$，取 $u=(n,o)$，则
$$
 \begin{aligned}
      \langle s_u\rangle_x&=\sum_i a_i K^\circ_{u,(1,i)}(x)x_i,\\
   \|\nabla_{x_i}\langle s_u\rangle_x\|_{\rm op}
                            &\le a_i K^\circ_{u,(1,i)}(x).
 \end{aligned}                                                       \tag{3}
$$
确实第一式将 $s_u$ 插入的一枚标签跟到第一枚场腿，按该腿所在点分组，去掉所用的场因子即得相应两腿相连量。该场腿也是这条路第一次到达零层的最后一条边。第二式为真实协方差沿场求导后用实向量估计。

写 $D_m(x)=T^m1(x)$，它等于上述外场图配分乘 $M(x)$。则
$$
                    D_m(x)K^\circ_{u,(1,i)}(x)
$$
是关于 $x$ 的 Gram 元的非负系数多项式的一致极限。先读出标记路及其[沿途停留时间](../../../ising-to-o-n/work/continuity/noisy-path.md#一条带削弱参数的路)。剩余图的各处真实长度均在 $[0,1]$，零层不动。给定路后，剩余配分把所有场腿及普通边按幂展开，任一闭圈收缩给 $N$，成对场腿只给非负常数乘 $x_j\cdot x_k$。整个展开绝对收敛，取全部 $x_i$ 同向即给绝对上界。$M$ 自身的展开也有此性质。$D_m$ 同理。

## 取极限并保留梯度

记 $b_o=\pi(F\cdot x_o)$。用
$$
        F_{n,m}=\ell^{-n} b_o^{-1}\langle s_u\rangle_x,\qquad
        \psi_m=D_m/\|D_m\|_2
$$
以及相同尺度放大的 (3) 右侧系数 $w_{i,n,m}$。当 $m\to\infty$ 而 $n$ 固定时，$\psi_m\to\psi_0$，$F_{n,m}\to\ell^{-n}b_o^{-1}P^n x_o$。再送 $n\to\infty$，后者趋于 $F$，因为[奇空间的首副本](walsh.md#结论)是单份向量，且由旋转对称 $x_o$ 在此副本上的向量投影恰为 $b_o F$。这些收敛在固定截面上都可取任意有限阶连续导数，只需在二阶范数谱极限后多用一次光滑积分核。沿一个对角列同时取这些极限。

每个 $W_{i,n,m}=\psi_m w_{i,n,m}$ 为上述 Gram 多项式的一致极限。任何关于 Gram 元的非负系数多项式对 $\sigma$ 的积分非负，按各实轴展开即得。因此
$$
   \sum_i\int W_{i,n,m}^2\,d\sigma
      \le\sum_{ij}\int W_{i,n,m}W_{j,n,m}(x_i\cdot x_j)\,d\sigma
      =\|\psi_m F_{n,m}\|_2^2\longrightarrow1 .
$$
在任意固定截面上，这个二阶界还给 $W_{i,n,m}$ 的各阶一致界。确实给定标记路后，$x$ 只读 $M(x)$ 与剩余图零层外场，最小值与最大值之比有只依赖截面和强度的正下界。每一阶导数的绝对值也至多为同一正函数乘固定常数，因为只有零层及其跨边需要微分。正加权求和后仍保留这些比较。再取子列，得到平滑极限 $W_i$ 与 $w_i=W_i/\psi_0$，于是有 (1)。Gram 正展开在一致极限下保持。展开 $\pi(F\cdot x_i)$、$\pi[w_i(F\cdot x_i)]$，只留第 $i$ 项即得 (2)。若需平移协变，可对 $o$ 的全部平移同时取极限再平均，Gram 正性及梯度比较都保持。

## 中心层的真实热响应

只改变每一层内部一条指定边 $a b$ 的强度 $t$，其余键不变。则对数一阶比值的真实导数为
$$
       \partial_t\log\ell
         =\sum_{ij}\int W_i W_j
                   (x_i\cdot x_j)
                   \big(x_a\cdot x_b-\pi(x_a\cdot x_b)\big)\,d\sigma .
                                                                    \tag{4}
$$
这是[热响应 (2)](score.md#热响应的鞅增量)中只动两侧层内半边的情形。上式每个未中心化矩和其权 $p_{ij}$ 都非负。两份 $W_i,W_j$ 可以用从左右两边各自停在零层的路来读，零层水平作用均完整保留，路的削弱只在各自的半柱。该取样给出了逐处的正权，仍未给出减掉真空均值后的方向。
