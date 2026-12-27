# 以少数顶点分开有号磁窗，异号二秩测试的统一余量

**研究推导，待复核。** 取整数 $d\ge3$，零场球面铁磁图任意。直接依赖[多锚点角体积](anchorvolume.md)、[同向补偿四阶界 (2)](fewsigned.md#结论)和[两张投影 (1)](twoplane.md#任意实阵的下界)。以下允许两个符号都出现在任意多个顶点。记 $F_p=\sum_i p_i s_i$，$G(p,q)=E F_p\cdot F_q$。

## 结论

取 $m\le d-2$ 个锚点。删去它们后的各连通分量上分别选一根非负窗 $v_j$，可为零。令 $\mathcal U$ 是这些窗及锚点坐标列的实线性张成。每根窗可含任意多个顶点，不同分量的系数互不约束，分量总数任意。对所有 $p,q\in\mathcal U$，
$$
 \boxed{\begin{gathered}
          E|F_p|^4\le C_d G(p,p)^2,\\
         E|F_p\wedge F_q|^2\ge c_d
                   \big[G(p,p)G(q,q)-G(p,q)^2\big].
       \end{gathered}}                                              \tag{1}
$$
常数不读图、窗及耦合。第一式特别允许 $p$ 的正负支集经至多 $d-2$ 个顶点分离。第二式要求两窗在同一分量都来自同一根非负窗。若原图有一个大小至多 $d-2$ 的顶点覆盖，则全部实列都满足此条件。例如允许任意权重的 $K_{d-2,n}$，小侧可另有边。

按[二秩符号](twoplane.md#二秩中的符号)，对 $A=(p q^{\mathsf T}+q p^{\mathsf T})/2$ 就有
$$
                            V\le(3-c_d)W .                          \tag{2}
$$
确实 $3W-V=G(p,q)^2/d^2+E|F_p\wedge F_q|^2/[2d(d-1)]$，而 $W$ 受第一式及 Cauchy 控制。若先删去一些总强度为 $J$ 的边后满足以上条件，则 (1) 第一式的常数至多乘 $e^{6J}$，第二式的常数至少乘 $e^{-6J}$。这是直接比较两边的密度比及 $G$ 的二阶子空间 Gram 行列式。因此 (2) 的余量还可乘 $e^{-12J}$。特别允许 $J=o(\log n)$ 时只付次幂小的损失。

## 线性补偿空间

$m=0$ 时补一枚孤立锚点。下文去掉 $v_j=0$ 的分量。其余记 $A_j=F_{v_j}$。如[多锚点](anchorvolume.md)以 $e_i$ 记各锚方向，$C$ 为其 Gram 表，星号表示锚点全部同向，$Z$ 表示与它们正交的一根单位轴。令
$$
         B_j=E_* (Z\cdot A_j)^2,\qquad
         B_j(C)=E_C (Z\cdot A_j)^2.
$$
其中 $E_C$ 表给定方向的条件期望。对
$p=\sum_j x_j v_j+\sum_i y_i\delta_{o_i}$ 写
$$
   S(p,p)=\sum_j x_j^2 B_j,\qquad
   P_p=\sum_i\Big(y_i+\sum_j x_j b_{ji}\Big)e_i,
$$
$b_{ji}$ 是 $v_j$ 的[同向系数](sentinel.md)。它对窗是线性的。条件于锚点后各分量独立，且空轴读数均中心化。对全部 $x_j>0$ 的和、全部 $x_j<0$ 的反向和分别用[同向补偿 (2)](fewsigned.md#结论)，得
$$
          \|\,|F_p-P_p|\,\|_4\le C_d S(p,p)^{1/2}.                  \tag{3}
$$
这里两份同向空轴方差之和恰为 $S(p,p)$。又
$$
             G(p,p)\ge\sum_j x_j^2 E B_j(C)\ge c_d S(p,p),
$$
第二步由[空轴比较 (7)](anchorvolume.md#同向钉住和只读一根空轴)。故
$$
            G(p,p)\asymp_d S(p,p)+E|P_p|^2 .
$$
$P_p$ 只在 $m$ 个锚点上，按[小支集四阶界](shadow.md#矩界)及 (3) 得 (1) 第一式。

## 一份共同的小角区域

用[锚点角体积 (1)–(2)](anchorvolume.md#配分量只需一棵树)的 $F,K,\mathcal T$，取事件
$$
    E_0=\{\ \theta_{ik}\le \epsilon/\sqrt{1+K_{ik}}
                                  \text{ 对每条树边 }ik\ \},
                      \qquad\theta_{ik}=\arccos C_{ik}.
$$
固定充分小的 $\epsilon=\epsilon_d>0$。按所引证明，事件概率有固定正下界，任一对上 $0\le1-C_{ik}\le C_d\epsilon^2/(1+K_{ik})$。在此事件上同时有
$$
               B_j(C)\ge B_j/2\qquad\text{对全部 }j .               \tag{4}
$$
事实上只对某一 $j$ 加场 $u Z\cdot A_j$，取 $u=B_j^{-1/2}$。记相应角配分和平均次数为 $F',K'$。由[多锚点 (6) 的证明](anchorvolume.md#同向钉住和只读一根空轴)，$F'(\mathbf1)\le e^{1/2}F(\mathbf1)$，每个割上 $K'_S\le2K_S+1$。于是按角差的平方能量比较，或沿树上两点间最弱边切割，$E_0$ 上
$$
     \sum_{i<k} K'_{ik}(1-C_{ik})\le C_d\epsilon^2,\qquad
          F'(\mathbf1)-F'(C)\le C_d\epsilon^2 F(\mathbf1).
$$
在 $C_{ik}\ge0$ 的这个区域，以 $u$ 展开的每一偶次系数从同向点到 $C$ 都不增，因新增腿只能沿空轴成对相连。故左边配分差至少为
$$
          \tfrac12 u^2\left[F(\mathbf1)B_j-F(C)B_j(C)\right],
$$
即得 (4)。

这个区域还保持任意锚点线性表的方差尺度。即取任意确定实系数 $l_i$，
$$
       E\left[\mathbf1_{E_0}\left|\sum_i l_i e_i\right|^2\right]
                       \ge c_d E\left|\sum_i l_i e_i\right|^2 .      \tag{5}
$$
为证，将树从根定向，写 $\tau_i=(1+K_{i,p(i)})^{-1/2}$ 于各非根点，根的 $\tau$ 取一。令 $a_i$ 为以 $i$ 为根的子树内 $l$ 的总和。由[实际角尾界 (3)、(5)](fewsigned.md#在实际角度上平均)，
$E|e_i-e_{p(i)}|^2\le C_d \tau_i^2$。确实角小于 $\pi/2$ 时二次矩可直接用树上的指数积分，另一侧用该边的指数尾。将 $\sum l_i e_i$ 写成根向量乘 $a_{\rm root}$ 及各边差乘 $a_i$ 的和，故右端的二次矩至多 $C_d\sum_i\tau_i^2 a_i^2$。

在 $E_0$ 上，实际测度以固定倍数下盖沿树独立抽取各个相应球冠方向的概率。记球冠均值方向传递比为 $g_i$，则 $1-g_i\asymp_d\tau_i^2$。取 $c_i=l_i+\sum_{k:p(k)=i}g_k c_k$ 由叶向根递推。球冠树上将 $\sum l_i e_i$ 展成根向量乘 $c_{\rm root}$ 及正交增量 $(e_i-g_i e_{p(i)})c_i$ 之和，其二阶矩至少是 $c_d\sum_i\tau_i^2 c_i^2$。而 $a_i=c_i+\sum_{k\ {\rm 严格后代}}(1-g_k)c_k$，节点数至多 $d$，故这一量控制 $\sum_i\tau_i^2 a_i^2$。这证明 (5)。

## 外积的三个来源

只须处理 $G$ 在两列上正定的情形。可换两列的基，使 $G$ 为单位阵且 $S$ 对角，写 $S(p,p)=s_1\ge S(q,q)=s_2$。因外积平方和 Gram 行列式在同一换基下都乘相同的行列式平方，取此基不改变所需比值。令 $q=\sum_j x'_j v_j+\sum_i y'_i\delta_{o_i}$，并置 $M_p=E_C F_p,\ M_q=E_C F_q$。

给定锚点，$A_j-E_C A_j$ 互相独立且中心化，其协方差在垂直于所有锚点的空间为 $B_j(C)$ 倍单位阵，与平行部分无交叉。这个空间至少二维。展开 $F_p\wedge F_q$，按不同分量指标的子集分组彼此正交，重复同一指标的外积为零。故
$$
 \begin{aligned}
 E_C|F_p\wedge F_q|^2
  \ \ge{}& \sum_j B_j(C)|x_j M_q-x'_j M_p|^2\\
        &+\sum_{j<k} B_j(C)B_k(C)(x_j x'_k-x_k x'_j)^2 .
 \end{aligned}
$$
第一项由中心化向量与一根均值向量的外积得到，均值向量位于平行空间。第二项可只保留两根空轴。限制在 $E_0$ 后用 (4)，利用 $S(p,q)=0$ 和二阶 Cauchy–Binet，得到
$$
             E|F_p\wedge F_q|^2\ge c_d s_1
                     \left(s_2+E[\mathbf1_{E_0}|M_q|^2]\right).       \tag{6}
$$
当 $s_2$ 足够小时，由 (3) 有 $\|\,|M_q-P_q|\,\|_2\le C_d\sqrt{s_2}$ 及 $\|\,|P_q|\,\|_2\ge1-C_d\sqrt{s_2}$，故 (5) 控制 (6) 的括号有固定正下界。$s_2$ 不小时该括号已有下界。因此只剩 $s_1$ 很小。

这时由 (3)，$P_p,P_q$ 的 $G$ 型矩阵与二阶单位阵相差至多 $C_d\sqrt{s_1}$。对它们实际支集上的系数外积用[两张投影 (1)](twoplane.md#任意实阵的下界)，$E|P_p\wedge P_q|^2\ge c_d$。用 (3) 和两列已得的四阶上界将这两根线性读数换回原式，外积的二阶范数损失至多 $C_d\sqrt{s_1}$。当 $s_1$ 充分小时仍有固定正下界，完成 (1)。
