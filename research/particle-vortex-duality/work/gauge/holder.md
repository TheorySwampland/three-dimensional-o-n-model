# 真实单极余因子的位置 Hölder 界

**研究推导，待复核。** 加强[允许合并的同层比较](../convex/merge.md#两个结论)。用[同一套实际标记](motion.md#两张位置表)比较两个拉回律在停止高度的边缘。误差对物理盒内的荷间距没有任何下界要求，允许某些点合并或抵消，另一些点保持分离。使用固定 GG 的 $e,\kappa,d$ 及[完整 Coulomb 归一](../convex/upper.md#结论)。

## 结论

设两份有限中性点表 $q_\sigma$ 的相同整数标签 $d_i$ 放在 $\epsilon x_{i,\sigma}$，$\lambda=\epsilon\max_i|x_{i,1}-x_{i,2}|_\infty$。用物理质量平方增量 $\nu$，先每层沿同一充分大共同容许周期取上极限。可取任意实紧段上的齐次 $\nu$，也允许只在[读数](../convex/readout.md#结论)所需的固定物理盒内齐次，外面在同一实紧段内任意。令
$$
   \mathcal R_{\nu,N}(q)=e^{\mathcal D(q)}H_\nu(q),\qquad
      H_\nu(q)=e^{E_q/(2c)} z_{\nu,q},\qquad
      c=e^2\epsilon/(4\pi^2) .
$$
周期上 $E_q$ 用周期 Coulomb 能，$\mathcal D$ 总是[无限格行列式](../lattice/determinant.md#结论)。有
$$
 \boxed{\quad
       \limsup_n |\log\mathcal R_{\nu,N}(q_2)
                         -\log\mathcal R_{\nu,N}(q_1)|
                          \le C\lambda^{1/1024}.
       \quad}                                                       \tag{1}
$$
常数可依赖物理盒、荷表上界及质量紧段，与 $N$ 无关。以下证明也给出[拉回概率](../convex/surface.md)在相同停止高度 $a_h\asymp\lambda^{1/32}$ 的内盒真空终点读数的总变差界 $C\lambda^{1/1024}$，两个拉回用本页指定的成对规范。此项在 $\lambda>0$ 充分小时使用。没有把未减去确定场的两份最细面律按总变差比较。

于是物理直径 $\delta$ 的整张中性表满足
$$
       H_\nu(q)=e^{-\mathcal D(q)}(1+O(\delta^{1/1024})).
                                                                    \tag{2}
$$
确实把各位置移到一个共同站点，$\mathcal R=1$。指数只为给出一份统一速率。齐次时[层单侧真空](../current/layer.md#结论)可由同一侧的非例外层质量逼近，取稍大的固定质量紧段，有限串按[固定层传递](../guard/source.md)取极限，故 (1)–(2) 也适用。

## 停层行列式差

取 $a=a_h$，$s=a/\epsilon$，$0<r=\lambda/a\ll1$。在[短弦规范](motion.md#两张位置表)中以 $\Delta$ 记第二张表减第一张表。令 $d_{>h}=\sum_{i=h+1}^N d_{i,n}$。先证
$$
       \limsup_n|\Delta(d_{>h}-\mathcal D)|
                                   \le C a^{-3}r^{1/10}.            \tag{3}
$$
在[停层展开 (2)](finite.md#带钉积分的一次和二次项)中，投影一阶项及整个二阶项已经有此界。确实投影在每个 $s$ 块的秩为一。二阶项用两个局部平方迹配对，变动的一份按[移动逆 (1)](motion.md#两张位置表)第二行求和，另一份用一致单块列界，$U_s$ 在块内有一致算子界。固定 $N,h$ 先取热力学极限时，远处的和用各自与平坦逆相比的指数尾截断。

剩下[闭路和 (3)](finite.md#两种回路之差)为
$$
       \sum_{l\ge1} \frac1l\left[
             (1+\lambda_s l)p_s^l B_l(A_N^0)-B_l(A_{C,N})\right],
       \qquad p_s=\frac6{6+s^{-2}},\quad \lambda_s=1-p_s .
$$
以下令 $u=l/s^2$。由[直接回路界](../convex/pinned.md#有质量回路界)及[短弦差额 (3)](motion.md#短弦与树相位)，
$$
 \begin{aligned}
  B_l(A_{C,N})&\le C,\qquad
  B_l(A_N^0-A_{C,N})\le C a\sqrt u ,\\
  B_l(\Delta(A_N^0-A_{C,N}))&\le C a\lambda^2\sqrt u .
 \end{aligned}                                                       \tag{4}
$$
第二、三式只用 $B_l(v)\le C\sqrt l\,\|D v\|_2^2$。在 $u\le r$ 时每张表的方括号分别为 $O(u^{1/4})$，因 $\sqrt{B_l}$ 满足相位加法的三角不等式，且前面的权与一之差为 $O(u)$。这段和为 $O(r^{1/4})$。

写 $R=\lambda/\epsilon=sr\ge1$。当 $l\ge R^2$ 时有
$$
                      B_l(\Delta A_{C,N})\le C R/\sqrt l .         \tag{5}
$$
只须逐枚估计单条短弦。以 $C R$ 球包住该弦，留 $R$ 余量。把闭游走正反各走一半，另一半的转移上界至多 $C l^{-3/2}$。在自由半程中按长度至多 $R^2$ 分成 $O(l/R^2)$ 段。每段访问该球的起点求和概率至多 $C R^3$，因为到这段开始时求和测度仍为计数测度，而从原点出发该段的最大位移三次矩至多 $C R^3$。故访问球的闭路根点总质量至多 $C R/\sqrt l$。未访问的部分用[停止的半程鞅 (6)](../lattice/determinant.md#连接与远端回路)，势无散，球外连同一格余地的平方和由 $C R^2\int_R^\infty x^{-2}dx$ 控制。这给出 (5)。

在 $u\ge r$ 时 $l\ge R^2$，上述三角不等式与 (4)–(5) 给
$$
 \begin{aligned}
      |\Delta B_l(A_{C,N})|&\le C r^{1/2} u^{-1/4},\\
      |\Delta B_l(A_N^0)|&\le C(1+u^{1/4})
                     (r^{1/2}u^{-1/4}+\lambda u^{1/4}).
 \end{aligned}
$$
第二行另乘 $(1+\lambda_s l)p_s^l\le C(1+u)e^{-c u}$，两行以 $1/l$ 权求和都至多 $Cr^{1/4}$。这就得到 (3)。此处从未分别要求两张表的 $\mathcal D$ 之差有界。

## 使用同一正标记

选一只[正标记盒](../convex/surface.md#终点测度)，观测盒与标记盒壁之间留固定物理余量。包含确定支撑以及后面想观察的任意一只预先固定的物理立方。$G=G_h(C)$ 取该页的好终点，$C$ 足够大。原无荷、未插入确定场的正边缘记为 $\mathsf m$，按真空配分归一。在同一给定质量表、同一停止高度下，$\mathsf m$ 和 $G$ 对两份点表完全一样。

令 $\mathbb Q_\sigma$ 为在第 $\sigma$ 份归一带荷律中减掉对应的紧支确定背景，用原无荷核重作增广得到的概率。以 $\mathbb Q_\sigma^h$ 表内盒 $Z_h,U_h$ 和归一线性平均的真实闭面 $X_h$ 的联合边缘。对 $\mathsf m$ 限制于 $G$ 的积分，$X_h$ 直接按 $g_h^{-1}\arg U_h(\partial p)$ 读取。记
$$
  d\Psi_\sigma=
   \exp\{\mathcal D(q_\sigma)-B_{F,\sigma}
                 -d_{>h,\sigma}-\widehat D_h^{A_\sigma}\}
                      \mathbf1_G d\mathsf m ,
  \qquad
  \eta_h=e^{-c\ell_h^3}+\sum_{j\ge h}g_j^{1/8}\ell_j^C .
$$
$\Psi_\sigma$ 也只取上述内盒边缘。对任意有界非负 Borel 终点测试 $0\le P\le1$，有
$$
 \begin{aligned}
      e^{-C\eta_h}\Psi_\sigma(P)
             &\le \mathcal R_{\nu,N}(q_\sigma)\mathbb Q_\sigma^h(P),\\
       \mathcal R_{\nu,N}(q_\sigma)\mathbb Q_\sigma^h(P)
             &\le e^{C\eta_h}\Psi_\sigma(P)+C e^{-c\ell_h^3}.
 \end{aligned}                                                       \tag{6}
$$
写成有限环面不等式时允许右端加随周期趋于无穷而消失的数，按 $P$ 一致。这里保留正标记，故无须在 $h$ 固定后另选 $m(h)$。

具体地，上界按[终点估计 (3)–(4)](../convex/surface.md#正活动层的两面估计)在高层全好事件中逐次舍弃子层限制，始终保留 $P$。最细比较与每步的对数误差总和至多 $C\eta_h$。未覆盖部分按[拉回守卫](../convex/upper.md#拉回律的局部守卫)及 $\mathcal R\le C$ 支付。下界在**同一终点集合**从 $G$ 出发，逐步取该证明中使子场留在小曲率域的带权历史，$P$ 仍是给定的，保留概率的损失可逐步并入 $\eta_h$。这些历史的真面平均与实际主角相等。此处内外余量在标记前同时留足。两侧用相同的 $C$ 可行，因为下界允许预定的任意固定终点阈值，向细层转移时取较大的中间常数即可。和[有限层读数](../convex/readout.md#两只标记盒)的两只盒用途不同，本页没有把正标记换成有限串的真空函数。

说明质量范围。非负段和外部变化见[外部任意质量](../convex/readout.md#外部任意有界正质量)。实紧段的 $\mathcal R$ 两面界由[负质量与逐站夹逼](../guard/plate.md#负质量与逐站夹逼)给出，齐次实紧段亦有该页的真面守卫。若外部任意变化，仍可沿[拉回守卫原证明](../convex/upper.md#拉回律的局部守卫)。理想标量用[允许固定负下端的矩界](../guard/charge.md#带振幅的角字符)，最细面只读 $\mathcal R$ 下界，盒内的真实活动积分在 $|t| a_h/(2e^2)\le1/2$ 时用同一绝对值递推。最高失败层的分割、终点平移和一步隙都只用该高处局部界、真空次高斯性、固定余量内的齐次输入和保留变量上的正权，不需在负质量终点上作强凸积分。由此 (6) 在所述实紧段可用。下游若仅用齐次表，直接用[真面小盒 (3)](../guard/plate.md#结论)获得所需守卫即可。

## 密度的逐点比较

在 $G$ 上，由[短弦的线性项与终点键 (3)–(4)](motion.md#短弦与树相位)及[磁核 (1)](motion.md#两张位置表)，
$$
      |\Delta\widehat D_h^A|
                    \le C a^{-3}\ell_h^C\sqrt r .                 \tag{7}
$$
确实线性项用 $\|\Delta v_h\|_2\le C\lambda$ 及 $\|X_h\|_2\le C a^{-3/2}\ell_h^2$。真空行完全抵消。按[曲率版密度](../convex/patching.md#局部读数)，相同核心行只需对截在 $K_0\ell_h$ 邻域内的 $K_{h,A}$ 作差，真空输运不变，矩阵元用算子界即可。外区在同一径向树上取小代表，键和站旋转的差至多 $C\ell_h^C r$，因每条树路只有 $O(\ell_h)$ 个键，读实角时两端已同时小。逐行在小表之间沿线段积分，用[实际键角的导数界](../convex/strip.md#与无荷密度比较)。总行数至多 $C a^{-3}$。这些比较直接用选定的径向读数，未把一份与位移无关的局部换表误差计入每行。

于是 (3)、(7) 与 $|\Delta B_F|\le C\lambda$ 给 $\Psi_2$ 相对 $\Psi_1$ 的双向乘性误差
$\exp\{C a^{-3}\ell_h^C r^{1/10}\}$
的上界，按先送周期理解。取 $a_h\asymp\lambda^{1/32}$，则 $N>h$ 自动成立，因为 $\lambda\ge\epsilon$。两类误差满足
$$
    \eta_h\le C\ell_h^C\lambda^{1/512},\qquad
      a_h^{-3}\ell_h^C r^{1/10}\le C\ell_h^C\lambda^{1/320}.
$$
在 (6) 先取 $P=1$，由 $\mathcal R$ 一致正下界得 (1)。再对全部 $P$ 取上确界得到所述总变差界。$\lambda$ 不小时 (1) 直接由 $\mathcal R$ 两面界，$\lambda=0$ 时两份完全相等。
