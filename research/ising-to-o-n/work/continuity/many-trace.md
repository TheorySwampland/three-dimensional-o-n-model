# 按场的方向数逐层计算条件方差

考虑[任意边界的强混合问题](many-mix.md)。下文在固定有限 $N$ 下给出更接近大分量临界值的区间。关键是同一张有限图上，一处自旋给定远处数据后的可预测方差仅为 $O(1/r)$，而仍可能受方向选择影响的维数在尺度 $r$ 至多为 $O(r^2)$。在计算迹时要让这两个量相乘。以下为研究推导，待复核。

## 定理

三维零场最近邻单位球面模型，$G_0$ 为标准正格点 Laplace 算子的原点格林值。存在绝对常数 $C,c>0$，使得
$$
 \boxed{\qquad
        0<\delta\le G_0,\quad 0\le\beta/N\le G_0-\delta,\quad
                   N\delta^2\ge C\log^2(2N)
       \qquad}                                                       \tag{1}
$$
时，对任何在有限窗 $A$ 的最大范数 $R$ 邻域内满足原 Gibbs 条件的两律 $\mu,\nu$，
$$
       \|\mu_A-\nu_A\|_{\rm TV}
                 \le C |A|\exp\big(-c\delta R/\log(2N)\big).
 \tag{2}
$$
总变差取事件上确界。特别地，全体 Gibbs 态唯一、任意确定外界的内窗及普通自由盒固定中心都有全列局部收敛。这个区间达到 $\beta=NG_0-C'\sqrt N\log(2N)$，仍未覆盖磁化率端点或体磁化起点。

## 一　不同半径的自由图预测

沿用[带半径的方程 (1)](many-gap.md#一带半径的矩阵方程)，$D$ 是任一有限格点域。记 $d\ge4$、$t_i\in(0,1]$、$v_i=\sqrt{t_i}s_i$，$\gamma$ 为内边耦合，测度密度正比于 $\exp(\gamma\sum_{i\sim j}v_i\cdot v_j)$，无外场。记 $b=\gamma/d$，$G_{ij}=\mathbb E[v_i\cdot v_j]$，$T=\operatorname{diag}(t_i)$，
$$
 M_{ii}=\frac{1+b\sum_{j\sim i}G_{ij}}{t_i},\qquad
 M_{ij}=-b\mathbf1_{\{j\sim i\}}\quad(i\ne j).
$$
假设 $0\le b\le G_0-\alpha$，$d\alpha^2\ge C_0$。固定点 $o\in D$。若只给出 $|i-o|_\infty>r$ 的自旋，$\mathcal F$ 为这批数据，则
$$
             \mathbb E\big|\mathbb E[v_o\mid\mathcal F]\big|^2
                         \le C(1/r+r/d) \qquad(r\ge1).
 \tag{3}
$$
对一根固定单位轴的投影，右边再除以 $d$，由旋转不变性即可。这里的球可截在 $D$ 内，不必假定 $o$ 远离 $D$ 的边界。

**证明。** 由带半径的矩阵方程和该文 (2)，
$$
   MG=I+E,\quad 0\le E\le(2/d)T^{-1}G,\qquad
   0\le G_{ij}\le C/(1+|i-j|_\infty).
$$
最后一步用有质量格林核的上界，$b$ 小时有固定杀率，其余用无质量核。以上不等式逐项理解。又
$(1-2/d)T^{-1}G\le I+b A_D G$，其中 $A_D$ 为内边邻接阵，因此
$$
               G_{ij}/t_i\le C/(1+|i-j|_\infty).
 \tag{4}
$$

在[球面得分 (2)–(3)](score.md#一一个全图矩阵)中使用边权 $\gamma\sqrt{t_i t_j}$，将各点得分除以 $\sqrt{t_i}$，记为 $p_i$。直接得到
$$
 \mathbb E[p_i\mid s_{D\setminus\{i\}}]=0,\qquad
 \mathbb E[p_i\cdot v_j]=\mathbf1_{\{i=j\}},\qquad
       \operatorname{Gram}(p)\preceq M+(C/d)T^{-1}.
$$
最后一式因为按原单位自旋计的对角和内边系数误差至多 $C/d$，每行只有至多七项，再作对角缩放。无需控制半径的正下界。

取 $w_i=G_{io}$。令 $\chi$ 为在 $r/2$ 球内等于一、$r$ 球外为零、值在 $[0,1]$ 内且邻差至多 $C/r$ 的截断。因 $\sum_i\chi_i w_i p_i$ 与所有 $\mathcal F$ 可测向量正交，有
$$
 \begin{aligned}
   \mathbb E|\mathbb E[v_o\mid\mathcal F]|^2
        &\le \mathbb E|v_o-\sum_i\chi_i w_i p_i|^2\\
        &\le -G_{oo}+(\chi w)^\mathsf T M(\chi w)
                    +(C/d)\sum_i\chi_i^2 w_i^2/t_i.
 \end{aligned}
$$
如[核截断 (5)](../dimer-hit/score-cut.md#核和环带)，展开二次型为
$$
       \sum_i\chi_i^2 w_i(Mw)_i+
                b\sum_{\{i,j\}\text{ 内边}}(\chi_i-\chi_j)^2 w_i w_j .
$$
第一项至多 $G_{oo}+(2/d)\sum_i\chi_i^2 w_i^2/t_i$。由 (4)，该和不超过 $Cr$，边项至多 $C/r$。得到 (3)。

## 二　实场的最大单点方差

以下为局部估计。用最大范数，取边长至多 $L\ge2$ 的格点长方体内任意有限子集 $D$。内部最近邻耦合 $\beta$，$\beta/N\le G_0-\delta$。实场 $h_i$ 的模至多 $C_1 N$，其非零位置的集合 $S$ 满足
$$
        |S\cap Q_r(x)|\le C_1(1+r)^2\quad(x\in\mathbb Z^3,\ r\ge0).
 \tag{5}
$$
常数可依赖 $C_1$。在
$$
        L\le c_1\sqrt N,\qquad L\le c_1 N\delta,\qquad
                         N\delta^2\ge C_2\log(2N)
 \tag{6}
$$
下有
$$
   \boxed{\quad
      \rho_i:=\|\operatorname{Cov}(s_i,s_i)\|_{\rm op}
          \le \frac{1+C_3 L/N}{N} \quad(i\in D).
          \quad}                                                      \tag{7}
$$
而且对全部 $i,j$ 和任意单位方向 $u,v$ 有
$$
     |\operatorname{Cov}(u\cdot s_i,v\cdot s_j)|
         \le \frac C N
                 \big(e^{-c\delta |i-j|_\infty}+N^{-20}\big).
 \tag{8}
$$
这里 $C_3$ 不依赖 $c_1$ 的具体小值，(6) 的 $c_1$ 取充分小、$C_2$ 取充分大。

固定当前域和实场，将内部耦合和所有实场乘共同参数 $s\in[0,1]$。同时考虑所有长方体 $B$ 截出的 $D\cap B$，并允许在 $D\setminus B$ 上给定任意外自旋。截出的图仍满足 (5)，常数多一个固定量，因为新场只在至多六个坐标面上出现。场模也仍有同型上界。进一步截取时直接回到原 $D$ 的长方体截面，外界按最后给定的自旋使用，不累加截面的代价。允许这些长方体限制为空时略去相应图。

先在某个 $s$ 假定对全部这些条件图有
$$
                      N\rho_i\le1+\eta\delta,                         \tag{9}
$$
其中 $\eta>0$ 为足够小的绝对常数。对任一条件图，令 $E$ 是其场张成的空间，$k=\dim E$，$d=N-k$，$P$ 为到 $E$ 的投影。由 (5)、(6)，$k\le C L^2\le N/2$。由[实场比较](real-wick.md#被标记的一条路)，$\rho_i$ 恰为任一单位轴 $e\in E^\perp$ 上的二点 $\mathbb E(e\cdot s_i)^2$，该轴均值为零。因此 $1-\mathbb E|P s_i|^2=d\rho_i$。

给定全图的 $P s$，余下 $d$ 维为自由模型。由[投影平方的单侧尾 (2)](many-variance.md#结论)，除去至多 $N^{-20}$ 的概率，所有剩余平方半径同时至多
$$
                q=\frac dN(1+\eta\delta)+\eta\delta .
$$
确实 $|D|\le L^3$，(6) 允许先定 $\eta$ 再取 $C_2$。除以 $\sqrt q$ 后自由模型的耦合为 $s\beta q$，且
$$
          s\beta q/d\le (G_0-\delta)(1+3\eta\delta)\le G_0-\delta/2 .
$$
于是对该轴二点用[有质量上界](many-gap.md#二全格比较)，例外记录上改用 $1/d$。先平均再用实场比较给 (8)，与[单次投影估计](many-radius.md#三缩小任意外自旋的窗口)的最后一步相同。

还可在任意一个条件图上给出离 $o$ 的最大范数距离大于 $r$ 的全部自旋，写 $\mathcal H_r$ 为这些数据。先多给出 $P s$，使条件均值的平方只会增大。给定 $P s$ 时 $(I-P)s$ 共同旋转不变，故坏记录上给出的贡献至多 $N^{-20}/d$。好的记录用 (3)，得到
$$
  \mathbb E|\mathbb E[e\cdot s_o\mid\mathcal H_r]|^2
                 \le\frac C N\left(\frac1r+\frac rN\right)
                              \qquad(1\le r\le 2L).
 \tag{10}
$$
这里 $e$ 必须在本次给出的外部数据之前选在当前场的正交补中。

## 三　迹的递推

仍在 (9) 下，固定任何上述条件图，选定待测点 $o$。从覆盖全域的二进半径 $r_0\in[L,2L)$ 出发，依次取 $r_{j+1}=r_j/2$ 到一。令 $\mathcal F_j$ 为原先给定的数据及域内在 $Q_{r_j}(o)$ 外的全部自旋。当前条件律的场空间 $E_j$、正交投影 $P_j$ 及方向数 $k_j=\dim E_j$ 均由 $\mathcal F_j$ 确定。设
$$
 \Sigma_j=\operatorname{Cov}(s_o,s_o\mid\mathcal F_j),\qquad
 \rho_j=\|\Sigma_j\|_{\rm op},\qquad D_j=\rho_j I_N-\Sigma_j .
$$
则 $D_j\succeq0$，且只支在 $E_j$ 上，因为每根垂直于 $E_j$ 的轴都取得最大方差。注意 $E_{j+1}$ 未必包含于 $E_j$。

全方差公式给
$$
 D_j=(\rho_j-\mathbb E[\rho_{j+1}\mid\mathcal F_j])I_N
       +\mathbb E[D_{j+1}\mid\mathcal F_j]
       -\operatorname{Cov}\big(\mathbb E[s_o\mid\mathcal F_{j+1}]
                                             \mid\mathcal F_j\big).
$$
取任一 $\mathcal F_j$ 可测的 $e\in E_j^\perp$ 单位向量，在该轴上左侧为零，故
$$
  \rho_j-\mathbb E[\rho_{j+1}\mid\mathcal F_j]
     \le \mathbb E\big[|\mathbb E[e\cdot s_o\mid\mathcal F_{j+1}]|^2
                                                     \mid\mathcal F_j\big]
     \le\frac C N\left(\frac1{r_{j+1}}+\frac{r_{j+1}}N\right).
$$
末步在给定 $\mathcal F_j$ 后使用 (10)。选择 $e$ 时可按固定次序投影标准基并取首个非零向量归一化。另一方面，仅取该恒等式在 $E_j$ 上的迹，丢掉最后的非正项，得到
$$
  \operatorname{tr}D_j\le
       \mathbb E[\operatorname{tr}D_{j+1}\mid\mathcal F_j]
        +\frac{C k_j}N\left(\frac1{r_{j+1}}+\frac{r_{j+1}}N\right).
 \tag{11}
$$
由 (5)，$k_j\le C r_j^2$。由 (6)，新增项至多 $C r_j/N$。半径一处直接用秩与 (9)，得迹至多 $C/N$。取期望并对二进半径求和，
$$
          N\rho_0=\operatorname{tr}\Sigma_0+\operatorname{tr}D_0
                                     \le1+C_3 L/N .
$$
这里用了单位自旋的协方差迹至多一。这就从 (9) 得到了 (7)。

最后，全部条件图的最大 $N\rho$ 关于 $s$ 连续。确实对固定有限图只是连续核在紧外自旋空间上的最大值，再对有限个截取形状取最大值。取 $s=0$ 时为一。选择 (6) 中的 $c_1$ 还满足 $C_3 c_1<\eta/2$，则首次达到 $1+\eta\delta$ 会与 (7) 冲突。这里 $C_3$ 只用 $L\le\sqrt N$ 及对秩的固定常数要求，并不随随后缩小的 $c_1$ 增大。故 (7)、(8) 直到 $s=1$ 都成立。

## 四　任意边界

回到[按小立方体计数的耦合](many-mix.md#二只计算不同的小立方体个数)。取该文的固定大整数 $a$ 和 $\ell=\lceil C_4\log(2N)/\delta\rceil$。条件图 $D=B_z\setminus F$ 是边长至多 $(2a+1)\ell$ 的长方体内一些整块的并，场只来自与未更新块或已指定的 $F$ 邻接的面。于是四角插值的每一张图满足 (5)，其常数只依赖 $a$。给定 $C_4$，取 (1) 中常数充分大，(6) 对 $L=(2a+1)\ell$ 成立。

把 (8) 用于[混合导数式 (4)](many-mix.md#一有限图上两处边界的相互影响)，控制对数密度比的上界为
$$
             C_a N\ell^4(e^{-c\delta\ell}+N^{-20}).
$$
先取 $C_4$ 足够大，再令 (1) 的常数满足上述要求，即可使总变差至多 $(2a+1)^{-3}$。这里 (1) 也保证 $N$ 足够大。其余由该文 (5) 的收缩原样给出 (2)。

本页仍在大于自然长度 $1/\delta$ 一个对数因子的盒上比较总变差，且要在整盒内保留至少一半的分量作为场的正交补。尚未排除更近临界处出现不同的 Gibbs 态。
