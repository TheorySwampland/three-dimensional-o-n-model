# 只在超过半次幂的普通纪录上检测四点

**研究推导，待复核。** 加强[正下密度](density.md)中可选的半径。沿用其三维临界自由 XY 和 $x_j=\log_2 X_{2^j}$、$d_j$。记
$$
   \mathcal D_\sigma=
     \{j\ge0:x_j-\sigma j=\max_{0\le i\le j}(x_i-\sigma i)\}.
$$
则存在 $\sigma>1/2,\ \epsilon,c>0$，使
$$
 \boxed{\quad
 \liminf_{N\to\infty}\frac1N
   \#\{1\le j\le N:j\in\mathcal D_\sigma,\ d_j\ge\epsilon\}
                      \ge c .
 \quad}                                                              \tag{1}
$$
这里不要求所有半径都有向内增长。证明仍用[首越的长短段](../growth/README.md)，但只在较稀的纪录表上使用小亏损。大端的历史增长要补偿初始点在表中的亏欠。

## 只取纪录处的亏损

先令 $1/2\le\sigma\le 13/25$，具体取值在最后选定。把[局部化](prefix.md)中的 $w_j$ 改为
$$
    w_j=\mathbf1_{\{j\in\mathcal D_\sigma\}}
                  \sum_{h\ge0} 2^{-h-1}d_{j+h},\qquad
    A_j=\max_{0\le i\le j}\frac1{j-i+1}\sum_{v=i}^j w_v .
$$
若 (1) 对此 $\sigma$ 失败，沿某列 $N\to\infty$ 有
$\sum_{j\le N,\ j\in\mathcal D_\sigma}d_j=o(N)$。仍有 $\sum_{j\le N}w_j=o(N)$。确实任一列 $j\to\infty$ 上，$d_j\to0$ 蕴含 $d_{j+h}\to0$ 于每个固定 $h$。取支在单位立方体内部的非零非负光滑测试，按四点逐项非负亏损，其四阶检验趋零。因此任一磁场聚点由[四阶判别](../../os/gaussian.md#判别)都是高斯的。再用较大光滑窗覆盖放大的盒，就有上述蕴含。因加权尾一致小，纪录处 $d_j\to0$ 蕴含 $w_j\to0$。对 $w_j$ 的任意固定正门槛，这给充分大指标处 $d_j$ 的正门槛，故其前缀和为 $o(N)$。于是[例外数估计 (3)](density.md#取有增长的最外层)仍成立。

以下取 $R=2^j\to\infty,\ A_j\to0$，并设
$$
         x_j-x_i\ge p(j-i)-C \quad (0\le i\le j),\qquad
                        5/6\le p\le9/8 .                           \tag{2}
$$
$C$ 固定。$j$ 之前含自身的最后一个 $\sigma$ 纪录距 $j$ 至多 $C/(p-\sigma)$，故该纪录的 $w$ 趋零，$j$ 处任一固定倍磁窗都有[局部 Wick 收敛](prefix.md#固定窗口)。此外 $A_{j-h}\le(1+h)A_j$ 对每个固定 $h\ge0$ 成立。只需向内移动。

## 从任意内点接上纪录表

沿用[单臂比较](../ratio/arm.md)记号。置
$$
  H=R/s,\qquad J=\frac{a_s s}{a_R R}=H^2 X_s/X_R,\qquad
  a=\frac{p-\sigma}{p(2-\sigma)},\quad
  b=1-2a,\quad
  \theta=1-ap=\frac{2-p}{2-\sigma}.
$$
这里单字母 $a,b$ 是幂指数，附半径下标时仍为原格点量。对任意 $\zeta>0$，有
$$
          \frac{\tau_s}{t_R}\lesssim_\zeta H^{b+\zeta}J^a
                 \lesssim H^{\theta+\zeta}
                               \qquad(1\le s\le R\text{ 二进}).     \tag{3}
$$
令 $s=2^i,\ L=j-i,\ \Delta=x_j-x_i$。取 $i$ 以前含自身的最后一个 $\sigma$ 纪录 $u$，记
$$
       D_i=\sigma(i-u)-(x_i-x_u)\ge0 .
$$
因 $x_i\ge x_u$，有 $i-u\ge D_i/\sigma$，故
$$
       \Delta\ge pL+(p-\sigma)(i-u)+D_i-C
                       \ge pL+(p/\sigma)D_i-C .                    \tag{4}
$$

在 $[i,j]$ 的 $\sigma$ 纪录表加入 $i,j$，按[有例外时的比较](prefix.md#从任意内半径到选定大端)走，仍先到下一点，再以固定步长上限 $M$ 贪心取远。记 $B$ 为首步及所有长度超过 $M$ 的步长之和。长步的 $x$ 增量至多 $\sigma$ 乘步长加常数，**首步另加 $D_i$**，由下一纪录以前的上界及最后一格的倍增即知。故
$$
        (2-\sigma)B\le 2L-\Delta+D_i+O(1+L/M).
$$
其余各步中若末端是 $\sigma$ 纪录且 $w$ 足够小，仍可用[双外端平均](prefix.md#从任意内半径到选定大端)。末端若为人工加入的 $j$，短步至多另付 $M$。故
$$
 \log_2(\tau_s/t_R)\le B+O(1+L/M)+O_M(1+(L+1)A_j).
$$
代 (4) 后，$B$ 的主项至多 $L-a\Delta$。先取 $M$ 大，再用 $A_j\to0$，即为 (3)。这里给任意内点 $i$，无须对该点作纪录或 Wick 假设。取 $C=0,\ p=5/6$ 时，以上常数可对所给紧区间内的 $\sigma$ 一致选择，因纪录处的固定倍率比较可按指数 $1/2$ 取。

## 二荷与本地腿

令 $\rho_*=3-p+\theta$。由 (3)
$$
       P(se_1)\lesssim_\zeta H^{\rho_*+\zeta}P(Re_1).
$$
故对任意 $\rho_*<\rho<3$ 有
$$
           t_R\asymp q_R,\qquad b_s\lesssim H^\rho b_R
                                       \qquad(1\le s\le R).          \tag{5}
$$
这直接按[二荷纪录与恢复大端](../ratio/record.md#先用普通臂归一)将普通臂幂界代入该文 (4)，取 $\zeta<\rho-\rho_*$。在短段的 $p=5/6$ 处，$\rho_*\le13/6+175/222<3$，取 $\rho=2.98$ 即可，常数同样对 $\sigma$ 一致。[短段的一座前方盒](../returnmark/step.md)只需 (5)。

对 $p>1$ 再假定
$$
                \theta<(p+1)/3 .
$$
则有某个 $\chi<1$ 使
$$
       \boxed{\qquad
              \min_{1\le h\le s} t_h
                       \lesssim q_R (R/s)^\chi\quad(1\le s\le R).
       \qquad}                                                      \tag{6}
$$
这给[弱外端停后小集](../radius/adaptive.md)的输入。说明所用的幂。由 $g_s/g_R\gtrsim H$ 及 (3) 有
$t_s/q_R\lesssim H^{b+\zeta}J^{1+a}$。若小端 $s$ 自身二荷合格于固定 $\lambda\in(\rho,3)$，则[合格壳比较](../../embedding/association/residence-power.md#结论)给 $t_s\asymp q_s,\ g_s\asymp a_s$。合用 (3)、(5)，得
$$
   q_s/q_R\lesssim
    \min(H^{b+\zeta}J^a,H^{\rho-1}/J)
                  \le H^\kappa,\qquad
   \kappa=\frac{b+\zeta+a(\rho-1)}{1+a}.
$$
对一般二进 $s$，如[选择可用腿](../ratio/arm.md#寻找一条可用的本地腿)，在 $u,v\le s$ 的二进数中分别最大化 $u^\lambda b_u,\ v^\lambda a_v$。$u$ 二荷合格于 $\lambda$，$g_v\asymp a_v$。用[普通臂上界 (1)](../../embedding/association/residence-power.md#结论)，有
$t_v\lesssim u^\lambda b_u/(v^\lambda a_v)$。令 $F=s/u$，与 $t_s$ 合并得到
$$
 \frac{\min(t_s,t_v)}{q_R}\lesssim
     \min\{ H^{b+\zeta}J^{1+a},\
           (HF)^\kappa,\
           H^{\rho-1}J^{-1}F^{-(\lambda-\rho)}\}.
$$
把前两项分别取 $1/(1+a),(\lambda-\rho)/\kappa$ 次幂和第三项相乘，得 (6) 所需指数
$$
 \frac{\lambda-1+(b+\zeta)/(1+a)}
      {1+1/(1+a)+(\lambda-\rho)/\kappa}.
$$
当 $\zeta\to0,\ \rho\downarrow\rho_*,\ \lambda\uparrow3$ 时，$\kappa\to\theta$，因 $ap=1-\theta$。上式趋于 $3\theta/(p+1)<1$，故可用固定参数。一般 $s$ 向下取二次幂即可。

## 参数与总预算

不再从全部内尺度的荷二盒和估计最外半径。直接用[无条件普通二点严格幂 (1)](../../large-charge/magneticpower.md#结论)，取 $0<\epsilon_0<1/2$ 使 $x_n\le(2-\epsilon_0)n+O(1)$。在[总预算 (6)](../growth/budget.md#总代价)中，把分段门槛 $B<n/8$ 换为 $B<\epsilon_0 n/4$。此时 $n-x_n/2-Z/2\ge(\epsilon_0/2-p\epsilon_0/8)n-O(k+1)$。余下的 $B$ 仍有固定正比例，原第二种估计不变。

按 (5) 的统一短段常数，预先选短段净代价及长度 $k_0$。再按[长短段选择](../growth/budget.md#两种长度)选 $0<\eta<1/16$，长段指数 $p=1+\eta$。最后固定
$$
                      \sigma=\tfrac12+\eta/4 .
$$
因 $1/2\le\sigma\le13/25$，所用短段常数有效。对 $p'\in[1+\eta/4,1+\eta]$ 都有
$$
                 \sigma<\frac{5p'-4}{p'+1}
                 \quad\Longleftrightarrow\quad
                \frac{2-p'}{2-\sigma}<\frac{p'+1}{3}.
$$
所以长段及其[固定倍率终点补偿](../radius/local.md#二次选择普通增长半径)中的两次内放大，依次取指数 $1+\eta,1+\eta/2,1+\eta/4$，都可用 (5)–(6)。这些半径满足 (2) 的相应版本，允许统一加法常数 $C$。对每个固定的放大量，向内移位以后的 $A$ 仍趋零，需对角列时如[固定倍率的局部应用](prefix.md#两类首越段的应用)先取足够大的原始半径。

上述三个指数均有 $\rho_*<2.7$，格点二荷可用 $\rho=11/4<14/5$，同时极限磁核的小距离指数严格小于二。因而[单列准备](../radius/bound.md)及[宽磁链](../branch/range.md)的输入保持。原[固定倍率的补偿](../radius/local.md)和[局部探针恢复](../growth/stop.md#长段开始时的局部恢复)中写的 $\rho<5/2$ 在近窗分格时只需奇数阶 $m$ 满足 $(3-\rho)m>3+\rho$，见[格点指数与极限分开](../branch/range.md#余下证明的指数)。普通内放大仍有完整格点 (2)，在放大后用 (5) 重取二荷合格性即可。其余[两类首越段](prefix.md#两类首越段的应用)的固定窗口及换端论证不变。

据此按[先选区间再去掉例外](density.md#先选区间再去掉例外)取 $n\ge c_1N$ 为 $5/4$ 纪录，选区间后删除外端 $A$ 超过门槛的 $o(n)$ 段。代入上述预算及首越下界仍矛盾。这证明 (1)。

尤其可把[双向选择](anchor.md)及[全场复返](return.md)中的好点集一开始就限制到 $\mathcal D_\sigma$。此时任一所选极限的 $M(t)\lesssim t^\sigma$ 于 $t\le1$，故同一复返场的两端指数满足 $p\ge\sigma>1/2$。此处的 $p$ 指复返场的指数，与长段参数分开。
