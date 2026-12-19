# 多荷的总折返损失

在[多荷分块](routing.md#多荷的分块损失)中，取每个块的深区 $D$，先将其余顶点作配对压缩。结合有向路由的负乘积与擦环后的同步换尾，可以允许深返回弧数是电荷的任意固定倍数。以下计数有完整推导，所需三维空间输入仍未建立。

## 一步指数矩

沿用[正向顺序匹配](dispersion.md#顺序选择消去新弧的排列数)的记号。$p=a-b$，$k$ 条左腿反向，$1\le k<p$。在本步成功时由左端读取各活动弧，不论它原来指向哪一侧。按上述规则取得可用且第一条向前、第二条反向的箭头匹配，大小记为 $s$。与左腿无关的新割返回弧中，到达深区的数目为 $N$。记本步未发生左左折返为 $\mathcal S$，之前的记录连同已固定的方向、重数为 $\mathcal F$。则
$$
 \boxed{\displaystyle
 \mathbb E_Q\left[\left.
    \mathbf1_{\mathcal S}\exp\left(\frac{s^2}{256(s+N)}\right)
                     \right|\mathcal F\right]\le1 .
 }                                                                     \tag{1}
$$
零分母取零代价。半边优先顺序可在本步配对前任意固定。

证明再条件于本步的**全部**开放边图 $B_*$，即把所有闭迹及其配对披露，暂不区分哪些弧属于 $N$。此后配对均匀无闭迹。若压缩时已经出现左左回返则 (1) 平凡，以下略去预先接通的新割直达段和已经直接离开的左腿。记 $S$ 为剩余左源，$T$ 为剩余左汇，$Y$ 为本步左左回返条数，$\mathcal S=\{Y=0\}$。设 $H$ 为 $B_*$ 的吸收矩阵，
$$
 h_i=\sum_{j\in T}H_{ij},\qquad \Lambda=\sum_{i\in S}h_i .
$$
对[路由乘积不等式](routing.md#任意阶乘积)先取 $g=\mathbf1_{T^c}$，再对 $S$ 的每个 $t$ 元子集取 $g=\mathbf1_T$。得
$$
 \Pr(Y=0)\le e^{-\Lambda},\qquad
 \Pr(Y\ge t)\le\mathbb E\binom Yt
   \le\sum_{I\subseteq S,\,|I|=t}\prod_{i\in I}h_i
   \le\frac{\Lambda^t}{t!}.                                           \tag{2}
$$
本节中间的概率均还条件于 $B_*$。

若有成功配对，在成功记录上 $N$ 已由 $B_*$ 决定，因为总源数减去 $|S|+|T|$ 即得 $N$。对每个 $s\ge m$ 的成功配对，从顺序匹配中选 $t\le m$ 条同时换尾。换尾只改开放弧间的接法，没有闭迹产生或消失，故仍在同一 $B_*$ 的条件空间。输出恰有 $t$ 对左左回返和 $N+t$ 条深返回弧。由[顺序恢复](dispersion.md#顺序选择消去新弧的排列数)，每个输出至多有 $\binom{N+t}t$ 个逆像。记 $P_m=\Pr(Y=0,s\ge m)$，则
$$
 P_m\binom mt\le\binom{N+t}t\Pr(Y=t)\le \binom{N+t}t\frac{\Lambda^t}{t!}. \tag{3}
$$
特别是取 $t=\lceil m/2\rceil$，对 $x_m=m^2/(m+N)$，
$$
 P_m\le\left(\frac{e^2\Lambda(N+t)}{mt}\right)^t
       \le\left(\frac{15\Lambda}{x_m}\right)^t.                        \tag{4}
$$
这里用了 $\binom mt\ge(m/t)^t$、$\binom{N+t}t\le(e(N+t)/t)^t$ 及 $t!\ge(t/e)^t$。

取 $c=1/256$。在 $x_s\le60\Lambda$ 部分，成功指标乘 $e^{cx_s}-1$ 的期望由 (2) 至多为 $60c\Lambda e^{-\Lambda/2}$。对 $x_m>60\Lambda$，由 (4)
$$
 P_m\le \frac{60\Lambda}{x_m}\,2^{-m}.
$$
因 $x_m\le m$，剩余部分的同一期望至多
$$
 \sum_{m>60\Lambda}60c\Lambda(e^c/2)^m
 \le180c\Lambda e^{-30\Lambda}.
$$
因此总增量至多 $240c\Lambda e^{-\Lambda/2}\le 1-e^{-\Lambda}$，末式用了 $2\sinh(\Lambda/2)\ge\Lambda$。再加 (2) 首式即得 (1)。这一论证同时用了相反的两个端点读数。若 $\Lambda$ 大，整步生存本就稀少；若 $\Lambda$ 小，大量回返的逆像很少，足以抵消选择新返回弧的二项式因子。

## 正向图上的读数

现在取偶数 $p$、$a=p,b=0,k=p/2$。分块和深区取确定值。对每步的原 $P$ 记录，只保留 $p$ 条正向活动弧，得到[正向图](advance.md#只保留活动弧) $B$；这里的 $B$ 和证明 (1) 时的 $B_*$ 不同。记 $H^+$ 为 $B$ 的吸收矩阵，$\Delta=p-\|H^+\|_{\rm HS}^2$，直达段同样补上。置
$$
 L=\frac{\Delta}{\log(ep/\Delta)}
$$
且零分子时取零。存在绝对常数 $c_0>0$ 使
$$
 \boxed{\displaystyle
 \Gamma_{p,0;p/2}
 \ge\frac1{256}\limsup_{n\to\infty}\frac1n
      \sum_{\rm 块}\mathbb E_{\widehat P,\rm ord}\frac{s^2}{s+N}
 \ge c_0\limsup_{n\to\infty}\frac1n
      \sum_{\rm 块}\mathbb E_P\frac{L^2}{L+N}.
 }                                                                     \tag{5}
$$
第一步用 (1) 逐块相乘，只留全柱贯穿的成功事件，再用[其条件律与速率](../large-charge/return.md#有限柱上的条件律)及 Jensen。第二步给定 $P$ 中的 $B$ 和其余非活动配对，于是 $N$ 已知。按[顺序选择与 Wilson 覆盖估计](dispersion.md#任意分散量的期望下界)，在剩余抽样、优先顺序及反向选择上有 $\mathbb E s\ge c L$。反向不改变这些无向弧的形状。用 $t\mapsto t^2/(t+N)$ 递增凸，即得第二步。

特别地，若一批长度至多 $A R$ 的连续块中，$\Delta\ge\delta p$ 且 $N\le C p$ 以平均概率 $\epsilon>0$ 成立，则这批块的总长度占比每有固定正下界，$R\Gamma_{p,0;p/2}/p$ 就有正下界。常数可依赖 $A,\delta,C,\epsilon$ 和占比。这里 $C$ 不必小。还可只用 $\mathbb E_P\Delta\ge\delta p$ 及 $\mathbb E_P N\le C p$ 的块平均版本，因为 $0\le\Delta\le p$，Markov 不等式即可给出前一个概率条件。

与[临界记录尺度的必要条件](../large-charge/proof.md#假想近线性谱所强迫的相遇上界)相接时，若刚度无界，在所取的记录半径及一整段二进荷上必须有
$$
 \sum_j \limsup_{n\to\infty}\frac{R}{n\,2^j}
   \sum_{\rm 块}\mathbb E_{P,\,p=2^j}\frac{L^2}{L+N}\le C_* .
$$
因此若有无界多层二进荷在同一记录窗口满足前段的统一条件，就排除了刚度无界。若 $N$ 比 $p$ 大，(5) 仍保留按 $p/(p+N)$ 计的损失。当前没有无条件的三维临界空间估计来使这个和发散。
