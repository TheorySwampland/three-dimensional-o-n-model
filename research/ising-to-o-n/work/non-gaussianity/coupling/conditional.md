# 给定整个过去的精确抽点似然平方

取[镜面连接](reflection.md)的正时间盒 $\Lambda$、镜面 $\Pi$ 和核 $G,M$，盒与镜面留固定正的宏观距离。要求[角密度幂积分](power.md)的 (1) 及其高斯极限假设。各点以概率 $p_i\le T/X$ 独立抽入 $S$，记 $P=\operatorname{diag}(p_i)$、$C=\sqrt P G\sqrt P$、$L=\sqrt P M\sqrt P$。令 $f_{S|\Pi}$ 为给定整个过去时，$S$ 上真实角度相对独立 Haar 概率 $m_S$ 的密度。置
$$
       Z_\vartheta(S)
          =\mathbb E_\Pi\int f_{S|\Pi}^2\,dm_S,\qquad
       Z_2(S)=\int(\mathbb E_\Pi f_{S|\Pi})^2\,dm_S .
$$
过去可换成零时刻整层，由[整层 Markov 性](../../ising-ii/plane.md#整层-markov-性)即可。这里积分前保留了每个格点的角度，未作有限维分箱。

## 分离盒的二次信息

若 $\|C+L\|\le1-\epsilon$，$\epsilon>0$ 固定，则
$$
     \boxed{\quad
      \mathbb E_S \left|
          Z_\vartheta(S)\det(I-C-L)\det(I+C-L)-1
                  \right|\longrightarrow0 .
              \quad}                                                \tag{1}
$$
因此依概率有
$$
       \frac{\mathbb E_\Pi\|f_{S|\Pi}-\mathbb E_\Pi f_{S|\Pi}\|_{L^2(m_S)}^2}
                      {\|\mathbb E_\Pi f_{S|\Pi}\|_{L^2(m_S)}^2}
          =\frac{\det(I-C^2)}
                 {\det(I-C-L)\det(I+C-L)}-1+o_{\mathbb P}(1).        \tag{2}
$$
同样的式子适用于将左侧的分子、分母先对 $S$ 分别求期望。右边行列式的比值在 $1$ 与固定常数之间，因为 $\operatorname{tr}L=O(1)$，可沿 $[0,L]$ 积分对数导数。分子、分母自身均可能发散。若 $\liminf\|C+L\|\ge1$ 而 $\|C\|\le1-\epsilon$，则 (2) 左侧趋于无穷，见末节。

## 同一图上的认点

记 $W=G_{SS}-I_S$、$U=M_{SS}$。平方积分与反射的关系为
$$
         Z_\vartheta(S)
           =\sum_{q\in\mathbb Z^S}\mathbb E[z^q\overline{z^{\vartheta q}}].
                                                                    \tag{3}
$$
确实先用 Parseval，再对给定零面的两侧作条件独立化。因而它就是[一份图内认点](identify.md)的配分比，组为 $\{x,\vartheta x\}$，$x\in S$。相认前在指定点上的非对角核和组内换点矩阵为
$$
                V=\begin{pmatrix} W&U\\ U&W\end{pmatrix},
          \qquad J=\begin{pmatrix}0&I\\I&0\end{pmatrix}.
$$
按半边和差分块，$VJ$ 的谱由 $W+U$ 及 $U-W$ 给出，范数为 $\|W+U\|$，用到了 $|U-W|\le U+W$ 逐项成立。

以趋一概率有 $\|W+U\|\le\rho<1$，且
$$
         \log D(W,U)=\log D(C,L)+o_{\mathbb P}(1),
        \qquad D(C,L)=\frac1{\det(I-C-L)\det(I+C-L)} .               \tag{4}
$$
说明[抽点矩阵的迹估计](power.md#抽点矩阵)所需的改动。用 $G\pm M$ 代替 $G$，$|M_{xy}|\lesssim X/N$，每行加权平方和及四次和均保留原界，宏观核的 $L^{3/2}$ 界也保留。先去掉全部对角，按[闭步行的重合计数](../posterior/subgraph.md#随机矩阵的迹)即得次数 $k\ge2$ 的迹收敛。恢复 $U$ 的对角只付 Hilbert–Schmidt 范数平方的均值 $O(X/N)$，对二次迹仅有平方项，对更高次用一致有界的四次迹。一次迹只需 $\operatorname{tr}U-\operatorname{tr}L=o_{\mathbb P}(1)$，方差至多 $O(X/N)$。对 $W+U$ 的高次偶迹用谱隙即证明断言。注意 $\operatorname{tr} C$ 在一次项里完全相消。

## 从弱边恢复精确角

在 (4) 的谱隙事件上，(3) 的每项受高斯圈中相应净荷质量支配，见[逐荷比较](identify.md#指定点上的行列式)。重复访问同一组的总概率趋零，使用[二次标记计数](power.md#每个位置至多一条连接)时，沿圈中任一段对两端的半边求和，可用非负矩阵 $(W+U)^k$ 和常数二。故只需
$$
         \sum_{i\in S}\big(U_{ii}+((W+U)^2)_{ii}\big)^2
                               =o_{\mathbb P}(1).
$$
$W$ 的部分用[行平方估计 (4)](power.md)，$U$ 的部分用 $|S|=O_{\mathbb P}(N/X)$、$U_{ij}\lesssim X/N$。确定概率表的高斯圈改为 $C+L$，对角多出 $p_i$，仍有 $\sum_i p_i^2=o(1)$。

在 (3) 仅保留每个 $|q_i|\le1$ 时，对抽点求期望正好得到[同图弱连接 (2)](reflection.md)展开中每组至多一条有向连接的质量，真实与高斯两侧皆然。因此这一部分的非负亏损对 $S$ 的期望是 $o(D(C,L))$。结合 (4) 与重复访问概率，证明了 (1) 所需的依概率收敛。

再把集合按 $Z_\vartheta(S)$ 倾斜。若给集合 $A$ 添 $i$，用角密度分解，对 (3) 给出的条件平方积分先固定 $\Pi$ 及 $A$ 的角。单点密度有一致上界，且当 $\operatorname{dist}(i,A)>l$、$aR>l$ 时为 $1+o_l(1)$，用[任意外角的一点估计](power.md#罕见点集上的幂积分)。所以同一顺序耦合给出倾斜后仍有 (4) 所需的固定谱隙和上述行平方小量，概率趋一。这里只转移谱隙及行小量，不在倾斜下使用迹收敛。

在已相认 $S\setminus\{i\}$ 的图上，$i,\vartheta i$ 两点的二点函数由[归一上界 (6)](identify.md)至多为
$$
            M_{ii}+\frac1{1-\rho}
                     \sum_{j\in S\setminus\{i\}}(G_{ij}^2+M_{ij}^2).
$$
第一项是原图直接配对。对这两个点再用[首达抽取 (1)](identify.md)，第 $k$ 次谐波至多是此上界的 $k$ 次幂。因此在倾斜下，归一荷表上存在 $|q_i|\ge2$ 的概率为 $o(1)$，先在好事件上求并，再加坏事件概率一次。与[幂积分末段](power.md#罕见点集上的幂积分)相同，期望比也趋一，得 (1)。按该文 $d=2$ 的结论，分母是 $(1+o_{\mathbb P}(1))/\det(I-C^2)$，即得 (2)。

## 条件平方积分先到极点

与[稀疏极点检验 (1)](edge.md)一样，有 $L_R'=O_{\mathbb P}(1)$，使
$$
   \log Z_\vartheta(S)-\operatorname{tr} W_S^2
       \ge\log Z_\vartheta(S')-\operatorname{tr} W_{S'}^2-L_R'
                   \qquad(S'\subset S).                            \tag{5}
$$
这里不假设 (1) 的谱隙。下文补足改用同一份图后的局部估计。

固定前述小块切分，使每块 $B$ 的 $W_B=G_{S_B S_B}-I$、$U_B=M_{S_B S_B}$ 满足 $\|W_B+U_B\|\le1/2$，三次和四次迹有界，概率趋一。记 $H=W_B+U_B$。从任意子集逐点增至 $S$，加入 $x\in S_B$ 前仅保留同块已有的相认点 $A$，由 Ginibre 这只减小 $x,\vartheta x$ 二点。给定 $\Pi$ 和 $A$ 的共同角度后，左右两侧仍独立同律，故该二点是左侧条件均值的平方模期望。用 $v_y=G_{xy}$（$y\in A$）预测，得下界 $v^{\mathsf T}v-v^{\mathsf T}(\Sigma-I)v$，$\Sigma$ 表示共同角的二点。

由认点上界，逐项有
$$
       \Sigma\le I+W_A+
          \left[\sum_{k\ge0}
                \begin{pmatrix}I+W_A&U_A\\U_A&I+W_A\end{pmatrix}
                J(V_A J)^k
                \begin{pmatrix}I+W_A&U_A\\U_A&I+W_A\end{pmatrix}
                        \right]_{++},
$$
下标 $++$ 表示左侧到左侧的块。$k=0$ 时常数项为零。展开后用 $H$ 逐项放大，得
$$
       v^{\mathsf T}(\Sigma-I)v
            \le C_*\sum_{j\ge3}(H^j)_{xx}.
$$
所有 $x$ 的费用之和有界，且 $\sum_x(v^{\mathsf T}v)^2$ 由四次迹控制。添点配分比至少是一加两倍该镜像二点，按[逐点对数增量](edge.md#同一集合所有子集的下界)即证 (5)。

现在若 $\liminf\|C+L\|\ge1$，以比例 $\alpha=(1-\delta)/\|C+L\|$ 独立稀释到 $S'$，$\delta>0$ 先固定。由 (1)、(4)，$\log Z_\vartheta(S')-\operatorname{tr} W_{S'}^2$ 依概率等于
$$
       \sum_{k\ge1}\frac{\alpha^k}k
        \left(\operatorname{tr}(C+L)^k+\operatorname{tr}(L-C)^k\right)
             -\alpha^2\operatorname{tr}C^2+o_{\mathbb P}(1).
$$
括号为非负矩阵圈的迹，二次扣除后仍非负。只取偶数 $k\ge4$ 即至少有 $\sum_{k\ge4,\ k\ {\rm 偶}}(1-\delta)^k/k$。用 (5) 再送 $\delta\downarrow0$，得到原点集扣除二圈的对数平方积分依概率趋于无穷。若 $\|C\|\le1-\epsilon$，则无条件的 $Z_2(S)$ 扣除同一项后仍紧，故 (2) 左侧趋于无穷。对分子分母先取期望亦然，由 (1) 的无条件对应式及下界事件的概率趋一得到。
