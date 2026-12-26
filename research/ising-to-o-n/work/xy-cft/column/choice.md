# 真实二荷单位、齐次压强和一张平面的选择检验

**原格推导与条件归约，待复核。** 三维最近邻 $\beta_\chi$ 自由 XY。沿用[轴距单位](curve.md#可以固定的试验)和[两个二值报告](bit.md)。不假设全格距极限 W。第一节给出已由磁场确定的两条标量曲线及其协变关系。后面的取等和选择用实际的二值报告。它们提供判据，尚未验证角势满足所需条件。

## 单位随倍率的变化

在磁场聚点 $P\in\mathcal K$ 中写
$$
  a_P(r)=\langle\Phi(0)\bar\Phi(re_1)\rangle_P^{1/2},\quad
  b_P(r)=\langle U(0)\bar U(re_1)\rangle_P^{1/2},\quad
  \Gamma_P(r)=r^3 b_P(r),\qquad r>0 .
$$
这里的点值是分离核。记 $\mathfrak p(h)$ 为格点齐次正场下单位体积的压强增量，$p_P(u)$ 为其物理极限。若 $\Phi_R\to P$，则
$$
 \begin{aligned}
   a_{\lfloor rR\rfloor}/a_R&\longrightarrow a_P(r),\qquad
   \Gamma_{\lfloor rR\rfloor}/\Gamma_R\longrightarrow\Gamma_P(r),\\
   R^3\mathfrak p\big(u/(R^3a_R)\big)&\longrightarrow p_P(u).
 \end{aligned}                                                     \tag{1}
$$
这些极限严格正，随 $P$ 连续，倍率或场强在正实紧段上收敛一致，所得曲线实解析。前一行由[联合场和分离核](curve.md#联合场和远处的单点)，后一行用[齐次极限 (1)](../operator/bulk.md#结论)的[全尺度版](../operator/field.md#从磁场律读出正场)。连续性也可从每条原序列的结论作对角选取。不对取整后的阶梯函数求导。

令 $S_rP$ 为同一列在 $\lfloor rR\rfloor$ 的磁场极限。将位置按 $r$ 倍读出，再将两场分别除以 $a_P(r),b_P(r)$ 即得联合极限。具体地，对测试 $f$，磁场变为 $\Phi(r^{-3}f(\cdot/r))/a_P(r)$。同一关系对任意 $r_R\to r>0$ 成立，因测试随 $r$ 连续及全列的矩界。$S_r$ 构成连续乘法群作用，且
$$
 \begin{aligned}
     a_P(rs)&=a_P(r)\,a_{S_rP}(s),\\
     \Gamma_P(rs)&=\Gamma_P(r)\,\Gamma_{S_rP}(s),\\
     p_{S_rP}(u)&=r^3p_P\left(\frac{u}{r^3a_P(r)}\right).
 \end{aligned}                                                      \tag{2}
$$
从 (1) 直接换元即得。随格距的取整对任一步都不影响。轴单位和[固定磁窗方差单位](../normalization.md#只需要哪一种唯一性)的聚点空间自然同胚。正向除以固定测试的第一分量标准差，这是连续的正数。反向若两场相差正常数倍，分离核连续且轴距一处均为一，故两场相同。再用紧性。对实时间 $v=\log R$ 采用 $R=\lfloor e^v\rfloor$ 的试验，场聚点和全部有界偏移规律相同。

取 $P$ 是所有倍率的不动点的情形。由 (2) 的连续乘法关系，存在指数 $\Delta,D_2$ 使
$$
  a_P(r)=r^{-\Delta},\qquad \Gamma_P(r)=r^{3-D_2},\qquad
  p_P(u)=p_P(1)u^{3/(3-\Delta)},\qquad
  \tfrac12<\Delta<\tfrac34,\quad 2\Delta<D_2<\tfrac32 .               \tag{3}
$$
严格范围由[全尺度单位 (1)](../operator/field.md#全尺度单位)和[相对下降 (3)](curve.md#联合场和远处的单点)，令 $r\to\infty$ 即得，不需要先知道 W。故在不动点族中单看 $\Gamma_P,p_P$ 等价于比较三个数 $D_2,\Delta,p_P(1)$。没有证明这三个数分辨全部不动点。即使只知某点的 $p_P(u)=C u^q$，由 (2) 和 $p_{S_rP}(1)\asymp1$ 也只能直接读到
$$
       a_P(r)= r^{3/q-3}\left(\frac{C}{p_{S_rP}(1)}\right)^{1/q} .
$$
此处沿轨道的幅度可能变化，故不能以此计算断定轴值严格为纯幂。

## 由两种倍率判等

取[信息差 (8)](bit.md#两份试验的一个信息差)中的正实紧段 $J$。用同样的公平选择和公开参数定义格点信息差 $\mathcal J(R,S)$，将两份报告分别取在 $R,S$。固定 $c$ 及全套探针。置
$$
  d_R=\mathcal J(R,2R)+\mathcal J(R,3R),\qquad
  d(P)=\mathcal J(P,S_2P)+\mathcal J(P,S_3P).
$$
这里 $d_R$ 只表示本节的试验量。对任一 $\Phi_R\to P$ 有
$$
 \boxed{\qquad
      d_R\longrightarrow d(P),\qquad
      d(P)=0\quad\Longleftrightarrow\quad
          S_rP=P\quad\text{对一切 }r>0 .
 \qquad}                                                          \tag{4}
$$
事实上 $d(P)=0$ 当且仅当 $S_2P=S_3P=P$。因 $\log 2/\log 3$ 无理，两种倍率及其逆生成稠密子群，故由连续性即得。(4) 也可使用 $M(R)\to\infty$ 任意慢的[有限自由截面](bit.md#一层实现和有限误差)。

于是有一份伸缩不动聚点等价于 $\liminf_R d_R=0$。若此量沿全列为零极限，只推出所有聚点均不动，还需排除慢漂移。对于任意 $R_i,S_i\to\infty$，$\mathcal J(R_i,S_i)\to0$ 则等价于所有同时取得的两份场聚点相同。这是 (8) 的连续性、零集及紧性的直接推论。

## 一次访问和一个实参数

以下以 $I_P(t)$ 表[二值互信息](bit.md#双侧报告)。对任一紧集 $C\subset\mathcal K$，有
$$
 \boxed{\qquad
   C\text{ 不可数}\ \Longrightarrow\,
   \{I_P(t):P\in C\}\text{ 在除至多可数个 }t>0
                           \text{ 外都不可数} .
 \qquad}                                                          \tag{5}
$$
证明如下。若 $C$ 不可数，则其中有无原子概率 $\mu$。可先去掉有可数相对邻域的点，余下非空完美紧集。再递归取两两分离、直径趋零的二叉闭球，按公平位取得这样的概率。令
$$
       g(t)=(\mu\otimes\mu)\{(P,Q):I_P(t)=I_Q(t)\}.
$$
对任意正实紧段上的两两不同参数 $t_j$，有 $g(t_j)\to0$。确实几乎每对 $P,Q$ 不同，实解析曲线之差不恒为零，在该紧段内只有有限个零点，故用有界收敛即可。于是对每个正整数 $m$，紧段内 $g(t)\ge1/m$ 的参数只有有限个。若像可数，则推前概率有原子，必有 $g(t)>0$。以可数个紧段覆盖即得。完全相同的结论适用于[局部压强比](curve.md#可以固定的试验)。

把这一事实接入 [Ising II 形式的访问选择](../isolation/passage.md#轨道和角势)。使用该处的 $M_k,T_k,L_k,e_k$ 以及实际场轨道 $Y_v$。假设势的斜率下界、共终上界和 $L_ke_k\to0$。等式集 $E$ 按 $k_j\to\infty$、$v_j\ge T_{k_j}$、$M'_{k_j}(v_j)\to0$ 的全部场聚点定义，用 (2) 的单位对应识别。以下三项足以得到 W。

* 对每一列上述时刻，$d_{\lfloor e^{v_j}\rfloor}\to0$。
* 对同一列递增 $k_j$ 的两组[平静时刻](../isolation/passage.md#轨道和角势) $v_j,w_j$，若 $\mathcal J(\lfloor e^{v_j}\rfloor,\lfloor e^{w_j}\rfloor)\to0$，则 $M_{k_j}(v_j)-M_{k_j}(w_j)\to0$。也可只验[一次访问的局部势差条件 (13)](../selection/endpoint.md#只比较一次访问内的端点)，其中趋于同一场 $P$ 可换成两列报告曲线同时趋于 $I_P$。
* 对每个非空完美集 $A\subset E$，有一点及其开邻域 $V$，使任一列越来越晚且整数样本都留在 $V$ 内的整数段，若样本集有 Hausdorff 极限 $B$，则在不可数多个参数 $t$ 上
$$
                  \{I_P(t):P\in A\cap B\}
                          \quad\text{至多可数} .                    \tag{6}
$$
  参数集可依赖于这一次极限。不需要逐个参数比较整个曲线空间。

第一项经 (4) 给 $E$ 上的全部有界偏移稳定。第二项给同场平静端点检验或其局部放宽。第三项由 (5) 给访问的可数交。由[两次定位](../isolation/passage.md#再定位一次)或[局部端点选择](../selection/endpoint.md#只比较一次访问内的端点)，实时间场收敛，故 W 成立。若 $E$ 自己在不可数多个参数上有可数像，第三项自动成立。这里取的是交集的像，若直接用两像的交验证则是更强的条件。

## 完全不借势的单曲线检验

全体整数 $R\to\infty$ 的场聚点集 $\mathcal K$ 连通。事实上 $(R+1)/R\to1$，由 (2) 的变倍率版及紧性，相邻场律的距离趋零。若紧聚点集有两个分离的非空闭分支，把它们以正距离隔开，则尾部不能从一侧走到另一侧，矛盾。于是对每个 $t>0$，$I_R(t)$ 的聚值集恰为闭区间 $\{I_P(t):P\in\mathcal K\}$。特别地有如下二择一。

* W 成立，则每个固定参数的互信息都收敛。
* W 不成立，则任取不同的两份场聚点，其曲线只在离散集上相等。故除离散集外，所有参数的互信息聚值集均含非退化区间。对充分大的参数没有例外。

因此要证 W，可以只在任一事先给定的 $t_j\to\infty$ 上证明逐个固定 $t_j$ 的互信息聚值集无内点。只用趋于正实内点的两两不同参数也足够。此判据并未给出格距方向的单调性或取等，不能将它当作全列结论。
