# 每点弦长代价下的固定极值磁窗

**原格定理，研究推导待复核。** 对有限自由铁磁 XY 图分别给两组非负系数 $u_i,v_i$。允许两组有共同支撑。对实函数 $F$ 写 $F\in\mathcal L(u)$，若仅改变第 $i$ 点时
$$
              |F(s)-F(s')|\le u_i |s_i-s'_i|.
$$
距离是单位圆在平面中的弦长。记 $g_{ij}=E_0(s_i\cdot s_j)$。则
$$
 \boxed{\qquad
 \sup_{F\in\mathcal L(u),\,G\in\mathcal L(v)}
                   |\operatorname{Cov}_0(F,G)|
          =\operatorname{Cov}_0\left(\sum_i u_i X_i,\sum_j v_j X_j\right)
          =\tfrac12 \sum_{ij}u_i g_{ij}v_j .
       \qquad}                                                      \tag{1}
$$
$X_i=e\cdot s_i$，$e$ 是任一固定单位方向。任意同一向量外场下有下面的逐表版本，真观测后可以看完整报告再选两端函数，费用仍由这对**事前固定**的线性磁窗和原格开迹计算。无需标准柱曲率或单盒恢复。

## 一份实场表

记 $P$ 为任意向量实场 $h_i$ 下的铁磁 XY 律，$K^\circ_{ij}(P)$ 为[单色普通开迹](../../continuity/real-wick.md#被标记的一条路)的总质量。只许走铁磁边，未走的场项均保留在余配分。此量依赖 $h$，为非负实数。则
$$
    \boxed{\qquad
     |\operatorname{Cov}_P(F,G)|\le
                       \sum_{ij}u_i v_j K^\circ_{ij}(P) .
           \qquad}                                                 \tag{2}
$$
给 $F$ 用[逐路降到铁磁符号 (1)–(4)](../marked/line.md)。补充记录的每个终局 $\pi$ 都有 $\pi F=P F$，已知点不再变动，未知点集 $D$ 上
$$
      s_i=y_i+e_i x_i,\qquad |e_i|=1,\qquad x_i=\pm r_i.
$$
$D$ 上的符号律是带实场铁磁 Ising。置 $U=\sum_{i\in D}u_i x_i$，$V=\sum_{j\in D}v_j x_j$。在这个终局中
$$
               U+F,\quad U-F,\quad V+G,\quad V-G
$$
均逐号递增。对前两项与后两项的各自配对用 FKG。把两份同号配对相加，再把两份异号配对相加，得
$$
    |\operatorname{Cov}_\pi(F,G)|\le\operatorname{Cov}_\pi(U,V)
            \le\sum_{i,j\in D}u_i v_j K^\circ_{ij}(\pi).
$$
末步只对一维符号用同一实场开迹上界。对记录平均，左边的平均至少是 $|\operatorname{Cov}_P(F,G)|$，因为 $F$ 的均值不变。右边由逐路比较至多是 (2) 的右侧。这也允许先对 $P$ 中的若干点固定真角，删去已读点后把相邻项加进 $h$。当 $h=0$ 时，普通开迹质量正是 $g_{ij}/2$，两线性窗用旋转对称性直接取等。于是有 (1)。

在有场情形中还能保留一组与 $G$ 无关的费用。给 $F$ 选取上述记录后置
$$
   b_j(F)=E_{\mathcal R}
            [\mathbf1_{\{j\in D\}}\operatorname{Cov}_\pi(F,x_j)] .
$$
降维的终端定向保证内层协方差非负。于是
$$
 \begin{aligned}
      |\operatorname{Cov}_P(F,s_j)| &\le b_j(F)
                                           \le\sum_i u_i K^\circ_{ij}(P),\\
      |\operatorname{Cov}_P(F,G)| &\le \sum_j v_j b_j(F)
                      \quad\text{若每个终局的 $F$ 都递增}.
 \end{aligned}                                                       \tag{3}
$$
第一行的左界是把单位方向 $e_j$ 提进记录平均再取模，右界在每个终局用 $U-F$ 递增。第二行用 $V\pm G$ 递增。例如[端位表示](../marked/terminal.md)中所保持的第一枚端号在每份终局均递增，此时对内部 $G$ 有 (3) 第二行，只需保持均值及终图铁磁。没有由第一行反向控制 $b_j(F)$。

## 真表与后验选择

回到零场。在固定点集 $S$ 直接给真角，在其余点任取 $t_i\ge0$，独立读 $Y_i=\sqrt{t_i}s_i+N_i$，$N_i$ 为标准二维高斯。记报告为 $\mathcal F$。令 $P_{ij}$ 为按照 $g_{ij}/2$ 归一的零场普通开迹，写 $T_k$ 为在 $k$ 用去的半径平方。$g_{ij}=0$ 时以下相应项按零。由 (2) 和[真实消元 (2)](../../continuity/noisy-path.md#一条带削弱参数的路)，对支撑不交的 $u,v$ 有
$$
 \boxed{\quad
 E\sup_{F\in\mathcal L(u),\,G\in\mathcal L(v)}
      |\operatorname{Cov}(F,G\mid\mathcal F)|
 \le \frac12\sum_{ij} u_i g_{ij}v_j\,E_{P_{ij}}\!\left[
          \mathbf1_{\{\gamma\cap S=\varnothing\}}\,
                        e^{-\sum_k t_k T_k/2}\right] .
 \quad}                                                              \tag{4}
$$
上确界可在各函数去掉一个固定点值后取可数一致稠密族。两函数依赖报告时只在固定报告下看对自旋的弦长代价。若把其中一侧换成加性标准高斯的线性报告表 $\sum U_i s_i+N$ 的任意模一测试的私有噪声均值，可取 $u_i=\sqrt{2/\pi}\,\|U_i\|_{\rm op}$，因高斯平移密度的一阶导数有这个积分范数。两端都可如此选，输出维数不计入常数。

举例，三维 $\beta_\chi$ 零场自由态下假定[非零全格距磁极限 W](../normalization.md)。令 $X_r$ 暂表示普通二点盒和，$v_r=\sqrt{r^3 X_r}$，$a_r=v_r/r^3$。半径 $r,s$ 的两个格盒相隔 $D\ge 10\max(r,s)$，各侧弦长代价分别不超过 $C/v_r,C/v_s$ 且只支撑在相应格盒。由 (4) 及[二点正规变化](../normalization.md)，任意 $\epsilon>0$ 有
$$
 E\sup_{F,G}|\operatorname{Cov}(F,G\mid\mathcal F)|
 \le C'\frac{a_D^2}{a_r a_s}
 \le C_\epsilon (rs/D^2)^{\Delta-\epsilon}.                         \tag{5}
$$
固定正比先送格距时可去 $\epsilon$，此处取相对尺度再趋零。大盒至多与 $D$ 同阶且仍留正比例间隙时，费用是 $(r/D)^{\Delta-\epsilon}$。在三维有 $\Delta>1/2$，故可吸收[近表面的单侧和](../tilt/step.md#壳上四套实外场)中 $h^{-1/2}$ 的幂，但 (5) 本身给的是后验平均，尚未控制与该和在同一报告上的乘积。全格版先在大自由图作，固定有限报告和原格支撑后取耗尽，条件分布用有限角表的连续正密度和高斯似然即可传递。若有无界数量报告可再取条件期望鞅的极限。

这里的端部限制在逐点弦长。未将任意微观端号赋予磁窗级别的弦长，也未把任意背景下的开迹上界改成同图零场二点。
