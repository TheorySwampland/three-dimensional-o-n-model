# 真实镜面根与独立探针在有限距离的相遇下尾

**研究稿，待复核。** 三维零场最近邻铁磁 XY，取 $\beta_\chi$ 自由态。假设按方差归一化的磁场每个标度子列极限四点均满足 Wick 分解。以下在固定几何时先取自由盒穷竭。记 $a=0$，$|x|=|x|_\infty$，$Q_r=\{|x|\le r\}$，$G(x)$ 为点积二点，$K(x)=\langle z_x^2\bar z_0^2\rangle$，$z_x=e^{\mathrm i\theta_x}$。写
$$
 g(r)=G(re_1),\qquad X_r=\sum_{Q_r}G,\qquad A_r=X_r/r^3,\qquad
 \mathcal B_r=\sum_{Q_r}G^2.
$$

## 结论

沿用[真实根的条件命中 (1)](rootprefix.md)，将根移到 $a$，镜面距根 $n$，$g(2n)\ge\kappa A_n$，$\kappa>0$ 固定。将一份反射对称自由盒中的真空流折叠，按触面局部时间 $\Lambda_a$ 偏置，选择一条通过 $a$ 的触面迹 $P$。切开标记后有两条从根到面的分支，保留各处接合的单纯形份额。另从 $a$ 到 $b$ 独立抽[单荷加真空重配链](densityfree.md) $\gamma$，其中
$$
                 |b|\ge n,\qquad G(b)\ge\kappa A_{|b|}.
$$
也可取无穷远探针。若另有
$$
                  \limsup_{|x|\to\infty} K(x)/G(x)^2>0,             \tag{1}
$$
则 $\gamma$ 可直接改用普通单份流开链，结论不变。无需假设所用的每个 $b$ 本身满足荷二比值下界。

取充分大的二进半径 $r=2^i$，只用下列下降纪录，
$$
 \mathcal R=\{i:\quad r^{5/2}g(r)=\max_{0\le k\le i} 2^{5k/2}g(2^k),
                        \quad g(2r)\le 2^{-13/10}g(r)\}.
$$
令 $I$ 为其中的任意非空有限子集，$r_-=\min_{i\in I}2^i$，$r_+=\max_{i\in I}2^i$，要求 $r_+^{64}\le n$。记
$$
 u_i=\frac{r^3 A_r^2}{\mathcal B_r},\qquad
 \epsilon_i=\sqrt{\Delta_r}+(\log r)^{-1/2},
$$
其中 $\Delta_r$ 是[单壳根迹 (4)](rootring.md)的固定光滑磁窗四阶亏损，故 $\epsilon_i\to0$。按**指标**分块，$I_j=I\cap [1024^j,1024^{j+1})$，$j\ge0$，置
$$
 w_i=\frac{u_i}{\max(1,\sum_{k\in I_j}u_k)}\quad(i\in I_j),
 \qquad V=\sum_{i\in I}w_i=\sum_j\min\Big(1,\sum_{i\in I_j}u_i\Big).
$$
存在 $c,C>0$，只依赖模型、固定窗、$\kappa$ 及普通链版本中 (1) 的上极限，使
$$
 \boxed{\quad
 \Pr\left\{\#(P\cap\gamma\cap Q_{3r_+})
              \le c\,\mathcal B_{r_-} V\right\}
 \le \frac{C}{V}+\frac{C}{V}\sum_{i\in I} w_i\epsilon_i
                     +\frac{C}{\sqrt{\log n}} .
 \quad}                                                            \tag{2}
$$
计不同点。只数每个 $r$ 上两侧各自首次到 $\partial Q_{r^8}$ 前在 $r/2\le|x|\le3r$ 的共同访问的并，仍有此界。因而对自由盒上极限也成立，未用非局部命中事件在热力学极限的连续性。

下文证明选取全部足够大而 $r^{64}\le n$ 的下降纪录时 $V\to\infty$，此时 (2) 右边趋零。也可从后往前选取使 $V$ 达到总量一半的最短后段，其下端 $r_-$ 仍趋于无穷，左边的门槛多出相应的发散因子 $\mathcal B_{r_-}$。该结论允许 $n$ 沿任意合格列，并且只对所选根迹 $P$ 计数。相较于[无限探针判据](densityescape.md)，这里在取无穷远极限前就控制了低尾。

## 探针在给定旧读数后的一访

先用无穷远探针。令 $V_r=\{x:r/2\le |x|\le3r\}$。在 $i\in\mathcal R$ 上 $G(x)\asymp A_r$ 于 $V_r$，并有 $X_{8r}\lesssim X_r$，见[纪录位置比较](rootring.md)。令 $J_x^r$ 为探针在首次到达 $\partial Q_{r^8}$ 前访问 $x$ 的指标。若 $1\le H\le r^{1/64}$，$f\in[0,1]$ 只读探针从根到首次到 $\partial Q_H$ 的顶点序列，则
$$
 \mathbf E[fJ_x^r]\ge c G(x)\mathbf E f
                       - C G(x)(\log r)^{-1/2},\qquad x\in V_r.    \tag{3}
$$
以下的 $q$ 为[单端唯一性文](endpointkernel.md)的物理流极限，$\pi_x$ 为源 $a-x$ 的物理流。由[增长盒解耦 (1)](endbox.md)取第一边缘，
$$
                  \|\pi_x-q\|_{1,Q_{H+1}}\le C(\log r)^{-1/2}.     \tag{4}
$$
在这里可固定取该文 $\lambda=1/8$。停止在 $\partial Q_H$ 的读数只需盒内边及根处外腿和局部配对。

对于重配链，先取有限远端 $d$，固定 $r$ 再令 $|d|\to\infty$。给定开迹访问 $x$，按[单访换向](../ising-i/trace.md)拆开 $x$ 处配对，翻转从 $x$ 通向 $d$ 的末段和方向，得到两份独立物理流，源为 $a-x,d-x$，在 $x$ 外均匀重配。从 $a$ 到 $\partial Q_H$ 的首段不变，因它在第一次遇到 $x$ 之前。即使末段返回旧盒，改变的也仅是本次首段以外的箭头。输出中 $d-x$ 的流限制到旧盒，距真空的全变差至多
$$
 C\sum_{v\in Q_{H+1}}\frac{G(v-x)G(v-d)}{G(x-d)}.
$$
确实，独立补真空，在和方向均匀配对，反转全部闭圈的和方向而不动差方向。这是保权对合。在开迹未访 $Q_{H+1}$ 时，旧盒的全部副本均在闭圈，故两物理颜色交换且箭头反向。反向后的真空仍是真空，余项用开迹一访并集界。上式的上极限至多 $C(H+1)^3 A_r$，这里用[任意固定移位的二点比](densityfree.md)。再用 (4) 替换另一流，给定访问 $x$ 后前缀读数的均值与无条件无穷远均值相差至多 $C(\log r)^{-1/2}$。无条件访问概率在极限中是 $G(x)$。

对于普通链取 (1) 中一列 $d_j$，使 $K(d_j)\ge\kappa_0 G(d_j)^2$，取有限远端 $d=d_j+x$。这只用于证明各单点条件界，最终的无穷远律由[任意方向唯一性](densityfree.md)保证相同。给定至首次到 $\partial Q_H$ 的带连续标记前缀，记终点为 $u$，剩余耦合为 $J^*$。按[普通链逐步删除](../sector/fold.md)，所有削弱均在 $Q_{H+1}$，涉及至多 $C(H+1)^3$ 条不同边，不论重访多少次。由[有限削弱导数界](foldpotential.md)，
$$
 K^*_{xd}\ge K(d_j)-C G(d_j)\sum_{v\in Q_{H+2}} G(x-v)G(d-v)
          \ge (\kappa_0/2)G(d_j)^2
$$
对充分大的 $r$，再对充分大的 $j$ 成立。这里在每条邻边的一端用一次相邻位置比较。误差除以 $G(d_j)^2$ 后至多 $C(H+2)^3 A_r$，因为先固定 $r$。普通链一访的未归一余量是 $C^*(2x-u-d)$，其中 $C^*$ 为削弱图归一化荷矩。由[背景 Gram 矩阵 (2)](../switch/background.md)只保留 $d$ 端，
$$
              C^*(2x-u-d)\ge (\kappa_0/4) G^*_{ux}G^*_{xd}.
$$
且 $G^*_{xd}\ge G(d_j)/2$，由二点导数界同样成立。**在此把前缀重新拼向 $x$。** 删除公式的前缀因子与远端无关，$x,d$ 都未在前缀中出现。保留 $G^*_{ux}$ 正好得到普通链以 $x$ 为终点的前缀测度。因此
$$
 \mathbf E_{a\to d}[f\mathbf1_{\{x\text{ 被访问}\}}]
    \ge c\frac{G(d_j)G(x)}{G(d)}\,\mathbf E_{a\to x} f.
$$
此式可先分解成各固定长度前缀，在有限图应用删除公式，再取体积极限。固定端点的路径紧性和标记相容性见[发散势文](densityescape.md)。长腿比趋一，再以 (4) 进行替换，即得普通链的未截断版本。

两种链在到达 $\partial Q_{r^8}$ 后才访 $x$ 的概率至多 $C(r^8)^2 g(\lfloor r^8/2\rfloor)^2$。重配链翻转逆向段，普通链按顺序在球面点及 $x$ 切路，见[前缀访问截断](densityescape.md)。常数与 $x\in V_r$ 一致。用[四点行列式推论](conedrop.md) $g(l)\le C l^{-13/10}$，此误差为 $O(r^{-24/5})$，由 $G(x)\ge c r^{-2}$ 可吸收。这证明 (3)。

## 在每个指数区间内累积相遇

固定 $r=2^i$。在两条根分支各自首次到达 $\partial Q_{r^8}$ 以前，令 $L_x^r$ 为它们在 $x$ 占据的接合所获的单纯形份额之和。记
$$
 M_r=\sum_{x\in V_r}L_x^r,\qquad
 T_i=\sum_{x\in V_r}L_x^r J_x^r,\qquad D_i=r^3 A_r^2 .
$$
以下期望取真实根和独立无穷远探针的乘积。若 $0\le f\le1$ 同时只读根及探针到 $\partial Q_H$ 的顶点序列和根分支已用接合的份额，$H+2\le r^{1/64}$，则
$$
                    \mathbf E[fT_i]\ge cD_i\mathbf E f
                                     -C D_i\epsilon_i .             \tag{5}
$$
为证此式，记 $\bar f$ 为对探针取均值。给定根样本，在 (3) 中用 $f$，得
$$
 \mathbf E[f T_i]\ge c A_r \mathbf E[\bar f M_r]
                  -C A_r(\log r)^{-1/2}\mathbf E M_r .
$$
[根迹条件命中 (1)](rootprefix.md)给第一项中的均值下界
$cX_r\mathbf E f-C X_r\epsilon_i$。这里 $\bar f$ 只读根外腿及无向接合给出的前缀与份额，所需关联边包含在 $Q_{H+2}$，符合该文条件。由[触面二点上界 (8)](../sector/residue/fold-moment.md)和[单壳估计](rootring.md)，对 $x,y\in V_r$ 有
$$
 \mathbf E L_x^r\le C A_r,\qquad
 \mathbf E[L_x^r L_y^r]\le C(A_r^2+A_rG(x-y)),\qquad
 \mathbf E M_r^2\le C X_r^2 .                                      \tag{6}
$$
具体地，将两分支放大为全部活动迹，在真空折叠中以 $\Lambda_a$ 偏置。[触面三标记 (10)](../sector/residue/third.md)给出上述第二式，第三式再用 $X_{8r}\lesssim X_r$ 求和。故 $\mathbf E M_r\le C X_r$，证明 (5)。

对两种无穷远探针，都有无条件上界
$$
 \mathbf E[J_x^r J_y^s]\le C(G(x)+G(y))G(x-y).
$$
重配链用[实际双访](../ising-i/trace.md)，普通链用[离开边切路 (7)](foldpotential.md)，把远端送走时均用固定移位的二点比。同点直接用一访。两种上界都不需 (1)。在同一壳有
$$
 \mathbf E T_i^2\le C\sum_{x,y\in V_r}
      \big(A_r^2+A_rG(x-y)\big)A_r G(x-y)
 \le C D_i\mathcal B_r.                                             \tag{7}
$$
第一项用 $X_{8r}\lesssim X_r$ 后为 $O(D_i^2)$，由 Cauchy–Schwarz 有 $D_i\le C\mathcal B_r$。第二项用[泡图固定倍增](densityfree.md)。当 $s=2^k\ge 16r$，$i,k\in I$ 时，$x\in V_r,y\in V_s$ 处的探针二访至多 $C A_r A_s$。由独立及 (6)，
$$
 \mathbf E T_i T_k\le C A_r A_s\,\mathbf E M_r M_s
                       \le C D_i D_k .                              \tag{8}
$$

对每块 $I_j$ 置
$$
 Z_j=\sum_{i\in I_j}\frac{w_i}{D_i}T_i,\qquad
 \tau_j=\sum_{i\in I_j}w_i\le1,\qquad
 e_j=\sum_{i\in I_j}w_i\epsilon_i .
$$
由 (7)–(8)，
$$
                         \mathbf E Z_j^2\le C\tau_j .               \tag{9}
$$
确实，指标相差不超过三者用 Cauchy–Schwarz，连对角线总贡献至多 $C\sum_{i\in I_j}w_i^2\mathcal B_r/D_i\le C\tau_j$。其余至多 $C\tau_j^2$。这一步保留了 $r$ 以内的整个泡图。除非另有输入，不能把 (7) 中的 $\mathcal B_r$ 换成单壳量 $D_i$。

## 跨块的条件均值及鞅差

在奇数块与偶数块中选总权较大的那一组，只看其中非空的块，按从小到大排列，仍记下标为 $j$。记 $\mathcal F_j$ 为至第 $j$ 个所用块为止的 $Z$ 值生成的代数，初始代数平凡。若 $s$ 是前一所用块中的最大半径而 $r$ 在本块，则 $r\ge s^{1024}$。所以旧代数只需两类前缀到 $\partial Q_{s^8}$，且 $s^8+2\le r^{1/64}$。在 (5) 中取任意 $0\le f\le1$ 的旧代数读数，乘权求和，得到
$$
 \mathbf E[f Z_j]\ge c\tau_j\mathbf E f-C e_j .
$$
记 $a_j=\mathbf E[Z_j\mid\mathcal F_{\rm prev}]$，其中下标表示前一所用块。取 $f=\mathbf1_{\{a_j<c\tau_j\}}$，得
$$
 \mathbf E(c\tau_j-a_j)_+\le C e_j,\qquad
 \mathbf E\left(\sum_j(Z_j-a_j)\right)^2
         \le\sum_j\mathbf E Z_j^2\le C V .                          \tag{10}
$$
第二式用鞅差正交。因所用块的总权至少为 $V/2$，对第一式求和用 Markov，对第二式用切比雪夫，
$$
 \Pr\{\sum_j Z_j\le c V/4\}
         \le C V^{-1}\left(1+\sum_{i\in I} w_i\epsilon_i\right).
$$
每个格点至多属于四个 $V_r$，每项 $L_x^r\le1$，且 $w_i/D_i\le1/\mathcal B_{r_-}$。故所数共同访问的不同点数至少为 $\mathcal B_{r_-}\sum_j Z_j/4$。

最后，把无穷远探针换回任一题设有限远端 $b$。全部 $Z_j$ 只读探针到首次到达 $\partial Q_{r_+^8}$ 的前缀。由 $r_+^8\le |b|^{1/8}$，可在[增长盒解耦](endbox.md)固定取 $\lambda=1/6$，在探针一侧用第一边缘估计，误差至多 $C/\sqrt{\log |b|}$。普通链只须再加局部配对，重配链还加一份真空，都是共同概率核。根实验独立，故同一误差控制联合事件，得到 (2)。

## 权重确实发散

令 $b_i=2^{3i}g(2^i)^2$，先只按 $2^{5i/2}g(2^i)$ 的历史纪录选指标，不加下降要求。相邻两次纪录之间，若前一纪录是 $p$，则 $b_i\le 2^{-2(i-p)}b_p$。若某纪录 $p$ 不满足下降要求，则 $p+1$ 仍是纪录，且 $b_{p+1}>2^{2/5}b_p$。连续不下降的纪录串必在有限步内结束，因为[四点行列式推论](conedrop.md)给 $r^{13/10}g(r)\to0$。而全部纪录无穷多，因 $g(r)\gtrsim r^{-2}$。所以 $\mathcal R$ 无穷，且在每个 $i\in\mathcal R$，
$$
 \mathcal B_{2^i}\le C\sum_{k=0}^i b_k
                 \le C'\sum_{k\le i,\, k\in\mathcal R} b_k .
$$
第一式是按立方壳求和。第二式中非纪录串计入此前的下降纪录，连续未达下降要求的纪录串由随后的下降纪录控制，均是几何和。由[临界反射下界](../os/reflection.md)，左边趋于无穷。记最右的和为 $S_i$，则
$$
           \sum_{i\in\mathcal R} u_i
                 \ge c\sum_{i\in\mathcal R} b_i/S_i=\infty .
$$
这里用了 $g(r)\lesssim A_r$。若末和收敛，则最终 $b_i/S_i<1/2$，故 $\log S_i$ 的相邻正增量之和也收敛，矛盾。逐块将总权截在一仍保留发散性。于是取所有可用下降纪录有 $V\to\infty$，又 $\epsilon_i\to0$，(2) 右边确实趋零。

临界性用于红外与反射估计、端点解耦及下降纪录的选择。四点 Wick 反设用于增长盒估计、条件命中和 $r^{13/10}g(r)\to0$。本结果未证 (1)，也没有给出将 (2) 的误差压到[最后命中](foldpotential.md)所需的任意小逃逸概率以下的速率。特别是重配链不能直接代入普通链的反射首次停止公式。全尺度平方泡图比较仍待证明。
