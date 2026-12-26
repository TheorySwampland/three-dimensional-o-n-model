# 一端逐点读取时的整表总变差

**原格定理，研究推导待复核。** 在[固定极值磁窗 (4)](window.md#真表与后验选择)的有限图和实际报告 $\mathcal F$ 下，假设各点的耦合和至多 $D$。$A,B$ 是两组不交点。$A$ 的输出 $U$ 是逐点独立的二维高斯
$$
             U_i=\sqrt{\lambda_i}s_i+N'_i
$$
或真角，用 $\lambda_i=\infty$ 表真角。$B$ 的输出 $V$ 是任意一份随机表，要求仅改变 $s_j$ 时，其律的总变差至多 $v_j|s_j-s'_j|$。两组都可以在已读资料 $\mathcal F$ 以外使用自己的独立随机数，$V$ 的核可以按 $\mathcal F$ 选。$v_j\ge0$ 在读之前给定。记
$$
     d(U,V\mid\mathcal F)
        =E\|\mathcal L(U,V\mid\mathcal F)
                -\mathcal L(U\mid\mathcal F)\otimes
                     \mathcal L(V\mid\mathcal F)\|_{\rm TV},
$$
总变差取事件差上确界。各端可以是任意标准 Borel 表。设 $w_i=1\wedge\sqrt{\lambda_i}$。按任意预定次序排列 $A$。对[原格桥](window.md#真表与后验选择) $\gamma:i\to j$ 令
$$
   W(\gamma)=
    \mathbf1_{\{\gamma\cap S=\varnothing\}}\,
            \exp(-\tfrac12\sum_k t_k T_k),\qquad
   L_i(\gamma)=\exp(-\tfrac12\sum_{\substack{k\in A\\ k<i}}
                                             \lambda_k T_k).
$$
用 $W^{\setminus i}$、$W^{\setminus i,j}$ 分别表略去指数中 $t_i$、$t_i,t_j$ 的版本，避开 $S$ 的指标不变。$L_i$ 遇真角用避开该点的指标。$n_i$ 表路径在 $i$ 的访问次数，起终点也计。则
$$
 \boxed{\quad
    d(U,V\mid\mathcal F)\le C_D
       \sum_{i\in A,j\in B} w_i g_{ij}v_j
         E_{P_{ij}}\!\left[W^{\setminus i}(\gamma)\mathbf1_{\{n_i=1\}}L_i(\gamma)\right].
          \quad}                                                     \tag{1}
$$
整表记一份总变差，不在两侧各自先选一个事件。$B$ 可只用一张线性磁表加标准高斯，此时 $v_j$ 取本站系数矩阵的算子范数，不计输出维数。$U$ 可含任意多枚真角。

若 $B$ 也用逐点读取的真角或高斯，另取它自己的次序、$w'_j,L'_j$，则
$$
 \boxed{\quad
    d(U,V\mid\mathcal F)\le C_D
       \sum_{i\in A,j\in B} w_i g_{ij}w'_j
        E_{P_{ij}}\!\left[W^{\setminus i,j}(\gamma)
           \mathbf1_{\{n_i=n_j=1\}}L_i(\gamma)L'_j(\gamma)\right].
          \quad}                                                     \tag{2}
$$
特别地，两端都给真角时，各自取独立的随机排列。次序平均后的两个 $L$ 的乘积可换成
$$
              \frac1{|\gamma\cap A|\,|\gamma\cap B|} ,
$$
分母按不同点计。若其中一端为真角、另一端任意满足上文模量的表，在 (1) 中同样可以换一侧。

## 给出一处真角的费用

在任意已有的向量实场 $P$ 下，先看没有给定真角的剩余图。取 $i\notin B$，$f(V)$ 为任一 $[0,1]$ 值测试，对给定自旋的私有核积分记为 $G$，有 $G\in\mathcal L(v)$。令 $P_c$ 为删去 $i$ 后，以 $c$ 代替 $s_i$ 进入其它点实场的概率，允许 $|c|\le1$。当 $c$ 为单位向量时它就是给定真角的条件律。两值之间沿直线插值，用[弦长不等式 (2)](window.md#一份实场表)求导得
$$
      |P_c G-P_{c'} G|\le
         2\sum_{k\ne i}\sum_{j\in B} J_{ik}v_j
                 \int_0^1 K^\circ_{kj}(P_{a c+(1-a)c'})\, da .        \tag{3}
$$
这里允许 $k=j$。积分中的开迹可换成任一真实 $s_i$ 下的开迹，至多乘 $e^{4D}$。这是因为余配分及分母配分中，场总改量各自不超过 $2D$，包括已降低了自旋半径的图。

记 $P_i$ 为 $P$ 的本点边缘。对任意 $V$ 的测试使用同一右端，给真角引起的总变差由下式上盖
$$
      C_D \sum_{k\ne i}\sum_{j\in B} J_{ik}v_j
                               \int K^\circ_{kj}(P_c)\,dP_i(c).
                                                                    \tag{4}
$$
把真角改成 $U_i$ 至多再乘 $w_i$，因为高斯平移通道的任两行总变差不超过 $1\wedge\sqrt{\lambda_i}$。具体地，联合律减去边缘积的有号测度在第一坐标上总质量为零，按第二坐标分解后可逐项用此收缩。

## 逐步加表和接回一步

记 $U_{<i}$ 为上述次序中先于 $i$ 的所有记录。受控量可写成
$$
  E\|\mathcal L(V\mid\mathcal F,U)-\mathcal L(V\mid\mathcal F)\|_{\rm TV}
        \le\sum_i d(U_i,V\mid\mathcal F,U_{<i}).                     \tag{5}
$$
这里是把联合表先条件到实际的 $U$，沿其前缀直接用三角不等式。即使 $V$ 是一张很大的表也没有字母数因子。

在右侧的单步，用 $\mathcal F,U_{<i}$ 的后验作 $P$，它仍是铁磁 XY 加实场及若干真角。若 $i$ 已为已知点，则该项为零。对 (4) 按真实报告、前缀及 $s_i$ 本身平均。按[真实消元 (2)](../../continuity/noisy-path.md#一条带削弱参数的路)，对每个 $k,j$ 正是原图从 $k$ 到 $j$ **不经过 $i$** 的普通开迹乘 $W L_i$。已经钉住的 $k$ 或 $j$ 没有贡献。这里只按后验再补一枚真角，没有另改成整面特殊钉扎的先验。

按[逐步权重](../../continuity/noisy-path.md#一条带削弱参数的路)在该迹左端接上一步 $i\to k$。新点 $i$ 从未被访问，且 $j\ne i$，新增步权为 $J_{ik} u\,du$，$0<u<1$。余配分变化比在 $[e^{-D},e^D]$ 内。新增点在 $W^{\setminus i}$ 中不付费，对 $u$ 积分即可将带 $J_{ik}$ 的总和改成 (1) 中 $n_i=1$ 的开迹上界。

当所略去的 $t_i$ 或 $t_i,t_j$ 有固定上界，尤其已有资料只在两端以外时，仍可用原来的 $W$，常数相应调整。若无上界而需原来的 $W$，以下任一式可在右端另乘相应端点的 $\prod(1+t_x)$。因为
$$
     \int_0^1 u e^{-t(1-u^2)/2}\,du=(1-e^{-t/2})/t
                                      \ge c/(1+t).
$$
(1) 也允许跳过接回的一步，直接保留 (4) 的开迹形式。

## 两套逐点记录

在 (5) 的每项中交换两端再对子端 $B$ 用 (5)，则上界是
$$
            \sum_{i,j} d(U_i,V_j\mid\mathcal F,U_{<i},V_{<j}).
$$
给出这些前缀以后，$U_i,V_j$ 分别由 $s_i,s_j$ 经两个私有通道生成，故可同时提取 $w_i,w'_j$。在剩余图中使用[两点的条件密度 (3)](../../continuity/noisy-path.md#两个点的条件密度)，将两真角的总变差上盖于
$$
           C_D\left(J_{ij}+\sum_{k,l\notin\{i,j\}}
              J_{ik}J_{lj} K^\circ_{kl}(P_{s_i,s_j})\right).
$$
确实，若对数相对密度绝对值有非负上盖 $b$，负差部分的总质量至多 $1-e^{-b}\le b$。再补给 $s_i,s_j$ 并按真律消元，将两侧各一步接回。在右侧把本来止于 $l$ 改成再走到 $j$，末次从 $l$ 出发的步权带有该点此前的半径乘积。原来以 $l$ 为终点时，在 $l$ 每次提前离开均多计一次本次半径变量。两种乘积相同，接步后仍只多付 $J_{lj}$ 和新终点的半径积分。$k=l$ 时包含中间一点零步的开迹。直接项 $J_{ij}$ 由单步开迹下控，积分两个端点的降半径变量时用同一配分比较。前缀的场强作用在不含 $i,j$ 的中间开迹上，故恰留 $L_i L'_j$。这证明 (2)。最后按各自独立的均匀次序平均，$i$ 先于开迹在 $A$ 上用过的其它各点的概率恰为 $1/|\gamma\cap A|$，$B$ 同理。

这一步沿用了原格开迹和真观测，不需要任意固定端型间的常数交比。大端上的点对和还可能太大，且路径占据不等于横簇体积。
