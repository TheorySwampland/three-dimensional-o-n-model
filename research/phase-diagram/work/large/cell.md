# 小盒方程的远点误差

研究推导，待复核。固定 $|\beta-NG_0|\le C_0$。沿用[局部能量](interior.md)的 $G=U/G_0$，$b=\beta/N$，$C_{ij}=s_i\cdot s_j$，且写 $\langle z\rangle=1+|z|_\infty$。令 $\ell=\lfloor cN^{1/3}\rfloor$，$c>0$ 充分小。以下小区域可以是两个半径 $10\ell$ 盒的并，不必连通。任取确定性外自旋。深点指距区域外至少 $\ell$ 的点，推导时可用任意固定正比例的 $\ell$ 代替，常数随之调整。以括号表示该区域的条件期望。记
$$
 \begin{aligned}
   h_i&=\langle s_i\rangle,\quad g_{ij}=\langle C_{ij}\rangle,\qquad
   e_i=\sum_{k\sim i} C_{ik},\quad D_i=1-N^{-1}+b\langle e_i\rangle-6b,\\
   E_{ij}&=G_0\mathcal L_i g_{ij}-\mathbf1_{i=j}+D_i g_{ij}.
 \end{aligned}
$$

## 结论

对深点 $i,j$，有
$$
 \boxed{\begin{aligned}
 |D_i|&\le C/\ell^2,\qquad
 |h_i|\le C/\sqrt\ell,\qquad |h_{i+e}-h_i|\le C/\ell^{3/2}\quad (|e|=1),\\
 |g_{ij}-G(i-j)|&\le C\min\{\ell^{-1},\,|i-j|\ell^{-2}\},\\
 |E_{ij}|&\le (C/N)\left[\langle i-j\rangle^{-1}
                                     +|g_{ij}|+\ell^{-3/2}\right].
 \end{aligned}}                                                       \tag{1}
$$
最后一式中 $|i-j|_\infty\le 41\ell$ 时只需第一项，远到两盒断开时保留实际的 $|g_{ij}|$。后者对于[拼合后的尺度](patch.md)很重要。

第一行前两项和第二行由[任意边界 (1)](boundary.md#结论)及[局部能量 (1)](interior.md#临界窗口内的局部能量偏差)得到。对较远两点只需同时条件于各自一个不相邻的小盒之外，再用两份均值界。对 $D_i$ 用 $6G_0(1-G(e))=1$。由[平均方程 (5)](boundary.md#平均方程)，$|\mathcal L h_i|\le C(\ell^{-5/2}+1/N)$，内点一阶差分即至多 $C\ell^{-3/2}$。具体可把 $h$ 乘以尺度 $\ell$ 的内截断，作格林反演，对主项用 $\sum_{Q_\ell}|\nabla U|\le C\ell$，截断项中 $h$ 的差分移到核和截断上，代价至多 $C\sup|h|/\ell$。以下证最后一式。

## 线性读数在小区域内的矩

设 $f,t$ 为区域上的实系数，$C_{ft}=s_f\cdot s_t$，$s_f=\sum_i f_i s_i$，$g_{ff}=\langle C_{ff}\rangle$。对 $k\ge1$，
$$
 \begin{aligned}
 \|C_{ft}-g_{ft}\|_{L^k}&\le C k N^{-1/2}\sqrt{g_{ff} g_{tt}},\\
 \|v\cdot(s_f-h_f)\|_{L^k}&\le C k N^{-1/2}\sqrt{g_{ff}}
                                      \qquad(|v|=1).
 \end{aligned}                                                       \tag{2}
$$
将 $c$ 取小到两盒及所需场的秩满足[Gram 密度](boundary.md#小盒中的方差)中的 $N-m-d-1\ge N/2$。该文的 Brascamp–Lieb 计算直接给
$\operatorname{Var} C_{ft}\le C\langle C_{ff} C_{tt}\rangle/N$。取 $t=f$ 先吸收得 $\langle C_{ff}^2\rangle\le 2g_{ff}^2$，再用 Cauchy。方向读数同理。每个读数都是增广 Gram 阵上的仿射函数，有一维对数凹分布。用二阶矩标准化后两侧尾由 Chebyshev 在距离二处各至多 $1/4$，在距离负二处至少 $3/4$，尾概率的对数凹性给指数尾。积分即得 (2)，退化常量时直接成立。

## 协方差中的一枚远端

在 $p$ 固定时取下列两种 $F$，
$$
             F=\sqrt N(C_{pq}-g_{pq}),\qquad
             F=\sqrt N v\cdot(s_p-h_p).
$$
$p,q$ 都是深点。第一种可设 $q\ne p$。写
$$
 R_{ij}=\sqrt N\langle(C_{ij}-g_{ij}) F\rangle,\qquad
            L_i=b\sum_{k\sim i}R_{ik}.
$$
对 $p$ 周围小盒求解。按[Stein 分部 (3)](fluctuation.md#条件律的-stein-等式)的同一计算，不对 $F$ 取上确界，而用 (2) 控制三个因子。得
$$
      G_0\mathcal L_i R_{ij}=-L_i g_{ij}+S_{ij}+B_{ij}.               \tag{3}
$$
第一种 $F$ 的 $S_{ij}$ 是
$$
 \mathbf1_{i=p}\langle C_{qj}-C_{pq} C_{pj}\rangle+
 \mathbf1_{i=q}\langle C_{pj}-C_{qp} C_{qj}\rangle .
$$
第二种为 $\mathbf1_{i=p}\langle v\cdot s_j-C_{pj} v\cdot s_p\rangle$。其中 $R$ 一致有界、对称且零对角。对任意行上的实权 $t$，有
$$
       \left|\sum_j B_{ij} t_j\right|
              \le C(\ell^{-2}+N^{-1/2})\sqrt{g_{tt}} .              \tag{4}
$$
确实误差只含 $D_iR_{ij}$、$(b-G_0)\mathcal L_iR_{ij}$ 及 $b\sqrt N$ 乘 $\langle(e_i-\langle e_i\rangle)(C_{ij}-g_{ij})F\rangle$，用 (2) 及 Hölder 即得。

应用[对角测试](../../../ising-to-o-n/work/phase-diagram/diagonal.md#一结论)，中心 $z$，半径 $r\le c_1\ell$。以 $s$ 为 $\max(\langle i-z\rangle,\langle j-z\rangle)$ 的二进尺度，$u$ 为 $\langle i-j\rangle$ 的二进尺度。该文 (5)–(6) 给
$$
                    |T_{ij}|\le C s^{-4}u^{-1},\qquad u\le Cs.
$$
在每个这样的块，固定 $i$ 用这一行的限制为 $t$，则
$\sqrt{g_{tt}}\le C s^{-4}u^{3/2}$。因为该行 $O(u^3)$ 个点在直径 $O(u)$ 的盒内，而 $g$ 由 $C/\langle j-k\rangle$ 控制。先求行再求两尺度，(4) 在测试中的总费用至多
$$
       C(\ell^{-2}+N^{-1/2}) \sum_{s\lesssim r} s^{-1}
                              \sum_{u\lesssim s} u^{3/2}
                            \le C/\ell .                             \tag{5}
$$

第一种的源项对测试的贡献为 $O(1/\langle p-q\rangle+1/\ell)$，一致于测试中心。事实上 $i=p$ 时，用 (1) 的二点粗界和 (2) 后，绝对值至多 $C(1/\langle j-q\rangle+1/\langle p-q\rangle+1/\ell)$。半径 $s$ 的层，单行绝对和至多 $C/s^2$。当 $s$ 远小于 $|p-q|$ 时 $j$ 也远离 $q$，其余尺度用平凡界即可。$i=q$ 同理。第二种的源项则为 $O(|v\cdot h_p|+1/\ell)$，因为 $|v\cdot h_j|\le |v\cdot h_p|+C|j-p|\ell^{-3/2}$，且该行的一次绝对矩有界。

以 $G$ 代 $g$ 提取 $L_z$，由 $\|g-G\|_\infty\le C/\ell$、(5) 和测试的分部界，
$$
 |L_z|\le C(1/r+B_*)+(C r/\ell)\sup_{Q_r(z)}|L_i|,
 \quad B_*=
 \begin{cases}
    1/\langle p-q\rangle & \text{第一种},\\
    |v\cdot h_p| & \text{第二种}.
 \end{cases}
$$
在 $Q_{\ell/4}(p)$ 用到外部距离作一次权，取 $r$ 为该距离的一小固定倍，按[加权最大点](interior.md#提取对角)吸收即得
$$
   N|\operatorname{Cov}(e_p,C_{pq})|
             \le C(\langle p-q\rangle^{-1}+\ell^{-1}),\qquad
   N|\operatorname{Cov}(e_p,v\cdot s_p)|
             \le C(|v\cdot h_p|+\ell^{-1}).                          \tag{6}
$$

最后由球面分部，
$$
 E_{ij}=-N^{-1}\mathbf1_{i=j}-(b-G_0)\mathcal L_i g_{ij}
                                      -b\operatorname{Cov}(e_i,C_{ij}).
$$
近点用 (6) 第一式。若 $|i-j|_\infty>41\ell$，两个盒不相邻，$g_{ij}=h_i\cdot h_j$，协方差用第二式取方向 $h_j/|h_j|$ 再乘 $|h_j|$，得到 $(C/N)(|g_{ij}|+\ell^{-3/2})$。$|h_j|=0$ 时该项消失。对 $\mathcal L_i g_{ij}$ 可直接用上述分部的 $b\mathcal L_i g_{ij}$ 版本控制，不需再用邻点的 $g$。这给出 (1)。
