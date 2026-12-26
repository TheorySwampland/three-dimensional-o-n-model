# 两端同时看过白噪声后的表面代价

**研究推导，待复核。** 本页处理 [Ising 的高斯投影步骤](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/Observation/HitAverage.lean) 中从体积磁化移到一张分隔面的部分。用匹配高斯路径上的平方信息代替逐点正号。可以两端一起选任意有界函数，也可以取两套后验钉扎。这里没有把分歧命中变成磁化差。

## 整个终端的平方信息

有限表上的真实先验任意，记 $T$ 为终端，例如两端全部原格真角的**联合**记录。另允许在白噪声以前已读任意资料 $D$，各变量取标准 Borel 空间。观测区为 $U$，$X=(X_i)_{i\in U}$ 是有界实向量信号，按
$$
                 Y_t=tX+W_t,\qquad 0\le t\le2
$$
读取，标准 Brownian 运动 $W$ 独立于已有变量。用 $\mathcal F_t$ 表 $D$ 及报告历史。条件于 $\mathcal F_t$ 与条件于 $(D,Y_t)$ 给出相同的后验。记
$$
   \pi_t=\mathcal L(T\mid\mathcal F_t),\qquad
   u_t(z)=E[X\mid T=z,\mathcal F_t]-E[X\mid\mathcal F_t],
   \qquad
   e_t=\int |u_t(z)|^2\,d\pi_t(z).
$$
则
$$
 \boxed{\quad
  E\int_1^2 e_t\,dt
       =2 I(T:Y_2\mid D,Y_1)
       \le 2 I(T:X\mid D).
       \quad}                                                       \tag{1}
$$
尤其对任何 $\mathcal F_t$ 后选的实函数 $|f|\le1$，
$$
 \begin{aligned}
   \sum_{i\in U}|\operatorname{Cov}(f(T),X_i\mid\mathcal F_t)|^2
                     &\le e_t ,\\
   \int\sum_i |u_{t,i}(z)-u_{t,i}(z')|^2\,d\rho_t(z,z')
                     &\le 4 e_t .                                  \tag{2}
 \end{aligned}
$$
第二行允许任意边缘均为 $\pi_t$ 的耦合 $\rho_t$，取独立后验钉扎时有等号形式 $2e_t$。即使在第一行让每个 $i$ 用不同的 $f_i$，逐项 Cauchy 仍给该界。换成 $\pi_t$ 下二阶矩至多一的函数也成立。两套钉扎若只要求每个边缘相对 $\pi_t$ 密度至多 $K$，第二行乘 $K$ 即可。

确实给定 $T$ 再求条件均值，(2) 直接由 Cauchy 和平方三角界得到。令 $p_t(z)=d\pi_t/d\pi_0(z)$，在真实联合律下，
$$
       \log p_t(T)
          =\int_0^t u_s(T)\cdot dB_s
                         +\tfrac12\int_0^t |u_s(T)|^2\,ds .          \tag{3}
$$
这里 $B_t=Y_t-\int_0^t E[X\mid T,\mathcal F_s]ds$ 是扩大域内的创新 Brownian 运动。证明同[单端能量 (3)](../pressure/response.md#比值过程)，给定 $D$ 后对两份似然取对数相减。取期望及塔式公式得 (1)。

## 改变报告输入律的代价

设
$$
     \mathcal E=\int_0^2 e_t\,dt,\qquad
     E[p_2(T)^\eta]\le e^{\eta L},\qquad
                         0<\eta\le1,\quad L\ge0 .                   \tag{4}
$$
左边的矩是在真实联合律下算的，等价于条件乘积参考下 $1+\eta$ 阶矩。因 $T\to X\to Y_2$ 在给定 $D$ 后是 Markov 链，可改用 $(T,X)$ 相对各自条件边缘乘积的同阶矩。对任意 $p\ge1$，
$$
           \boxed{\quad\|\mathcal E\|_p
                           \le C p(L+p/\eta).\quad}                \tag{5}
$$
若 $T$ 只取 $k$ 个值，不需 (4)，直接有
$$
                        \|\mathcal E\|_p\le C p\log k .              \tag{6}
$$

为证 (5)，先用 $J=\int_0^2 |u_t(T)|^2dt$。在 $J\ge x$ 上，或 $\log p_2(T)\ge x/4$，或 (3) 中的鞅 $M$ 满足 $M_2\le-J/4$。后一概率由 $E\exp(-M_2/4-J/32)\le1$ 至多为 $e^{-x/32}$，前者由 (4) 至多为 $e^{\eta L-\eta x/4}$。积分得 $\|J\|_p\le C(L+p/\eta)$。对任意 $p>1$、$Z\ge0$ 且 $\|Z\|_{p/(p-1)}\le1$，
$$
     E[Z\mathcal E]\le E[J\sup_{0\le t\le2}E(Z\mid\mathcal F_t)]
                              \le p\|J\|_p .
$$
第一步先对各时刻取投影，第二步为 Doob 不等式。这证明 (5)，$p=1$ 直接用 $E\mathcal E=EJ$。

若 $T$ 有 $k$ 个取值，在任意时刻 $s$ 后继续 (1) 的证明，得
$$
       E\left[\int_s^2 e_tdt\mid\mathcal F_s\right]\le 2\log k .
$$
把正整数次幂写成有序时间上的积分，从最后一个时刻依次条件化，得 $E\mathcal E^n\le n!(2\log k)^n$，即 (6)。

令 $P$ 为 $(D,Y_2)$ 的模型边缘，$Q$ 为实际输入边缘，$d=D_{\rm KL}(Q\Vert P)<\infty$。以同一独立 Brownian 桥补齐各 $Y_t$，两律相对熵仍是 $d$。这包含由任意与噪声独立的错配信号 $X'$ 生成整条报告的情形，$D$ 的实际律也可改变。后验始终按原模型计算。由 (5)、(6)，
$$
 \boxed{\quad
 E_Q\sqrt{\mathcal E}\le C
 \begin{cases}
    \sqrt{(1+d)L}+(1+d)/\sqrt\eta,&\text{在 (4) 下},\\
    \sqrt{(1+d)\log k},&\#T\le k.
 \end{cases}
 \quad}                                                            \tag{7}
$$
具体地，(5) 及 Markov 给
$P\{\mathcal E>C x(L+x/\eta)\}\le e^{-x}$，$x\ge1$。取 $x$ 为右侧阈值关于 $\mathcal E$ 的反函数再与一取最大，$P$ 下它的一半有统一指数矩。相对熵变分给 $E_Q x\le C(1+d)$，代入再用 Jensen。有限表同理。若只改动白噪声中的独立信号，保持 $D$ 不变，任选给定 $D$ 的信号耦合可用
$$
                  d\le E\left[|X-X'|^2\right].
$$
这是在时间二的高斯相对熵上积分再作资料处理。对更一般的输入，在 (7) 中只需比较实际传入的报告律。

## 由体积平方和到一张分隔面

取 $R=Nr$，中央观测区 $U$ 中有 $m\asymp N$ 张表面，每张以 $O(N^2)$ 个半径 $r$ 盒 $J$ 覆盖，全部 $3J\subset U$ 且合计覆盖次数有界。读 $X_i=w_i s_i$，在这些 $3J$ 上有 $w_i^2\ge c_*/\chi_r$，$\chi_r>0$。令 $v_r=(r^3\chi_r)^{1/2}$。

取 (2) 中任一类磁化差，去掉权 $w_i$ 后的范数记为 $a_i$。若用两套钉扎，以下可取对钉扎的条件均方根。具体在 $T=(A,B)$ 时可以对两个后验端点任取耦合，可以固定 $B$ 后令 $A,A'$ 为给定 $B$ 的两次条件样本，也可用
$$
   a_i^2=\int |E[s_i\mid A,B,\mathcal F_t]-E[s_i\mid B,\mathcal F_t]|^2
                                                           d\pi_t(A,B).
$$
末式来自条件方差分解，给定 $B$ 后仍按其真实后验平均。还可以在使用钉扎差的乘积后才对钉扎平均，由条件 Cauchy 转回两边各自的均方根，不要求两组钉扎独立。

以 $\mathcal J_j$ 记第 $j$ 张面的片集，写
$$
             A_J=v_r^{-1}\sum_{i\in3J}a_i .
$$
另一组 $b_i,B_J$ 取法相同。**逐报告**有
$$
 \begin{aligned}
   \sum_{j,J\in\mathcal J_j} A_J^2 &\le C e_t,\\
   \frac1m\sum_{j,J\in\mathcal J_j} A_J
                      &\le C\sqrt{N e_t},\\
   \frac1m\sum_{j,J\in\mathcal J_j} A_J B_J
                      &\le C e_t/N .                               \tag{8}
 \end{aligned}
$$
第一行因 $A_J^2\le C\chi_r^{-1}\sum_{i\in3J}a_i^2$，按覆盖数求和后用 (2)。后两行分别对总片数和两组平方和用 Cauchy。乘积中的片也可改为同一面上相距 $O(r)$ 的有界多个邻片，只要两侧的重数都一致有界。

在 $1\le t\le2$ 均匀选择一次精度因子，整个模型按这同一个 $t$ 读报告。若 $I(T:X\mid D)\le I_*$，匹配输入下 (8) 后两行的平均分别至多
$$
                         C\sqrt{N I_*},\qquad C I_*/N.               \tag{9}
$$
给错配输入时，第二行的对应平均至多为 $C\sqrt N$ 乘 (7) 的右侧。第三行若先与一取小，按面与精度平均的上界为 $C/\sqrt N$ 乘 (7) 的右侧，因为 $\min(1,x)\le\sqrt x$。若 $dQ/dP$ 有 $p/(p-1)$ 阶矩，则第三行不截断也有
$C p(L+p/\eta)\|dQ/dP\|_{p/(p-1)}/N$ 的上界，由 (5) 直接得到。此处 $Q$ 是时间二上的错配，按独立桥缩到较低精度。

## 临界自由 XY

三维最近邻零场取 $\beta_\chi$，设[标准柱曲率](../../os/vector/twist.md)一致有界。令 $U$ 在边长 $O(R)$ 的盒中，$T$ 为与 $U$ 距离至少 $cR$ 的任意内外真记录。允许先在 $U$ 一侧和 $T$ 一侧各自取得私有记录 $D_U,D_T$，两侧扩大后仍须有上述正比例间隙。给定 $D=(D_U,D_T)$，有
$$
         I(T:X\mid D)
               \le I((T,D_T):(X,D_U))\le C .
$$
首式用链式法则，末式用[分离记录](../../ising-ii/compact.md#格点和磁场芽)。同文 (2) 的 $3/2$ 阶矩也给 (4)。具体地，设扩大两记录的联合密度比为 $h$，以独立边缘积为参考。分别将一侧或两侧只保留 $D$ 所得的条件平均记作 $h_1,h_2,h_0$，则条件两端的密度比为 $h h_0/(h_1 h_2)$。真实律下 $h,h_0$ 有 $1/2$ 阶矩，$h_1^{-1},h_2^{-1}$ 有一阶矩，因此可用 $\eta=1/6$。独立私有报告和缩小任一侧记录均由 Jensen 处理。有限零场自由子图同样可用[分片及接线比较](../risk/flags.md)，常数只依赖固定几何和柱曲率界。

故取 $\chi_r=X_r$ 为普通磁盒和，若另有[非零全格距极限](../normalization.md)，则
$$
   \sqrt{\frac{X_R/R^3}{X_r/r^3}}
          \ \frac1m\sum_{j,J\in\mathcal J_j} E A_J
             \le C_\epsilon N^{1/2-\Delta+\epsilon}.               \tag{10}
$$
这里已包括精度平均，$1/2<\Delta<3/4$，用正规变化的倍率比较即可。因而若从命中换成 $A_J$ 时只再付 $N^\delta$，任意 $0\le\delta<\Delta-1/2$ 均给小量。若能用同片乘积，(9) 的第二式无需另乘二点倍率。即使没有柱曲率，(9) 仍可用 $I_*=I(T:Y_2\mid D,Y_1)$，对事先给定的 $k$ 值终端可以取 $\log k$。

**适用范围。** 这里对 $T$ 不作特定角图样的钉扎上确界。给定任意穿过缓冲带的报告以后，条件互信息不在上述分离记录估计内。输入整表接合产生的大相对熵也不能直接放入 (10)。缺的还有将单片分歧同这些一阶磁化差作充分强的比较。
