# 保留一种符号连通时，真实换温的熵费还能严格下降

研究推导，待复核。三维偶周期立方图，体积 $V=L^3$，$L\ge4$，任意固定有限 $N\ge2$。取两张非负标量边表 $J,A$，每条最近邻边都有 $b_0\le J_e\le A_e\le b_1$，其中 $b_0>0$。用 $q_i^\alpha=(s_i^\alpha)^2$ 表示全部分量的平方，$r_i^\alpha=\sqrt{q_i^\alpha}$。原作用与目标作用下的全表律分别记 $\lambda_J,\lambda_A$。只保留第一轴，记其边缘为 $\lambda_J^1,\lambda_A^1$。

在给定 $q$ 后，各色号条件独立。令 $G_{ij}^\alpha(K)$ 为第 $\alpha$ 色在符号边强 $K_{xy}r_x^\alpha r_y^\alpha$ 下的自由二点，定义
$$
    D_i^\alpha=\sum_{j\sim i} r_i^\alpha r_j^\alpha
       \big(A_{ij} G_{ij}^\alpha(A)-J_{ij}G_{ij}^\alpha(J)\big),
    \qquad d_i=\lambda_J D_i^1 .
$$
各 $D_i^\alpha\ge0$，而 $\lambda_J D_i^\alpha=d_i$ 与色无关。$d_i$ 同时保留本地直接换温项和全条件图的重平衡。以下常数只读 $b_0,b_1,N$。

## 结论

有只改局部星的随机映射 $q\mapsto q'$，使 $q_i^{\prime 1}\ge q_i^1$ 逐点成立，且
$$
 \boxed{\quad
   D\big(\mathcal L(q')\Vert\lambda_A\big)
      +c\sum_i d_i^2\ \le\ D(\lambda_J\Vert\lambda_A).
       \quad}                                                       \tag{1}
$$
因此在第一轴任意冻结温度下，给定全表做第一色自由 FK，原有开边能全部保留。又有
$$
 \boxed{\quad
     \sup_{F\uparrow}\{\lambda_J^1 F-\log\lambda_A^1 e^F\}
        +c\sum_i d_i^2
             \le D(\lambda_J\Vert\lambda_A),\qquad
     d_i\ge c\sum_{j\sim i}(A_{ij}-J_{ij}) .
       \quad}                                                       \tag{2}
$$
上确界取有界逐点非降测试。局部映射的系数 $d_i$ 是预先算好的数，不再读取局部星以外的样本。这里不要求实际磁化或冻结磁化非零。与[有序符号流](../resample/flow.md)的三分量结论相比，(1) 有定量的严格降费，但移动只在局部条件合适时做，未把剩余熵费降到面积以下。

## 一处星上两色得分分离

相对独立的 $\operatorname{Dirichlet}(1/2,\ldots,1/2)$ 先验，$\lambda_K$ 的密度正比于 $\prod_\alpha Z_\alpha(K)$，其中 $Z_\alpha$ 为对应的自由符号配分。任一有统一上界的有限点集上，给定其余点时密度相对该组先验有上下常数界，直接改动相接边即可。对任意 $i$，用 $\partial_i$ 指在 $i$ 处增加第一色平方、等量减少第二色平方的方向导数。在两者都正时，
$$
       \partial_i\log(d\lambda_A/d\lambda_J)
              =\tfrac12\left(\frac{D_i^1}{q_i^1}
                                      -\frac{D_i^2}{q_i^2}\right).
                                                                    \tag{3}
$$

令 $S_i$ 是 $i$ 加上六个邻点。给定其补集，写 $d_{i,\alpha}^*=\lambda_J[D_i^\alpha\mid q_{S_i^c}]$。有
$$
 \begin{aligned}
   D_i^1&\ge c d_{i,1}^*
           &&\text{若所有 }j\in S_i \text{ 有 } q_j^1\ge 1/4,\\
   D_i^2&\le C\sqrt\epsilon\,d_{i,2}^*
           &&\text{若所有 }j\sim i\text{ 有 }q_j^2\le\epsilon .
 \end{aligned}                                                       \tag{4}
$$
第二行不要求 $q_i^2$ 小。

为证 (4)，在 $K=J+v(A-J),\ 0\le v\le1$ 上积分。记 $\Delta_e=A_e-J_e$，固定一色，略去上标。对 $e=ij$ 写 $R_e=r_i r_j,\ K_e'=K_e R_e$。$D_i$ 的被积量为
$$
   \sum_{e\ni i}R_e
       \left(\Delta_e G_e(K)
            +K_e\sum_f\Delta_f R_f\partial_{K_f'}G_e(K)\right).
$$
括号内每项非负。对有限批改动的边，用[两个符号核的展开](../contraction/shell.md#两个符号核的估计)。把 $G_e$ 乘 $Z$ 时，各边用 $\cosh K_l'$ 或 $\sinh K_l'$，系数非负。把导数乘 $Z^2$ 时，改动各边只需 $1,\ \sinh(2K_l'),\ \cosh(2K_l')-1$ 的非负组合。故把 $S_i$ 上该色平方都改到 $[1/4,1]$，不会将括号或 $R_f$ 减小超过固定倍数，不管 $f$ 在哪里。分母配分也只改动常数倍。最外面的 $R_e$ 在上述第二行情形原来至多为 $\sqrt\epsilon$，改动后至少为 $1/4$。对 $v$ 积分，再用该色平方全在 $[1/4,1]$ 的条件概率有固定正下界即得 (4)。只保留直接项，利用 $G_e(K)\ge\tanh(b_0 R_e)$，同时证明 (2) 的末项。

取 $0\le h_i\le1$ 为对本星平方表的光滑截断，在下列条件内部支撑且具有正的先验平均，
$$
      q_i^1,q_i^2\ge1/4,\qquad
           q_j^1\ge1/4,\quad q_j^2\le\epsilon\quad(j\sim i) .
$$
用同一模板平移。由于条件密度界，$h_i$ 在给定星外时的均值与其先验平均之比在与 $\epsilon$ 无关的两个正常数间。因此由 (3)–(4)，取 $\epsilon$ 为充分小的固定正数，利用
$\lambda_J d_{i,1}^*=\lambda_J d_{i,2}^*=d_i$，得
$$
          \lambda_J[h_i\partial_i\log(d\lambda_A/d\lambda_J)]
                              \ge c_1 d_i .
                                                                    \tag{5}
$$
该式只在平均后断言，给定星外时两色得分本身未必接近。

## 同一批点一起移动

任选一个奇偶子格 $E$，在 $i\in E$ 改为
$$
         q_i^{\prime 1}=q_i^1+a_i h_i,\qquad
         q_i^{\prime 2}=q_i^2-a_i h_i .
$$
其余坐标保持。取确定的 $0\le a_i\le a_*$，$a_*$ 充分小。固定未动各坐标，每个变化只读这批固定数字及本点，故整体可逆，Jacobian 为 $\prod_{i\in E}(1+a_i\partial_i h_i)$。每个变化在单纯形的相应线段端点附近恒为零。

令 $p_K$ 为 $\lambda_K$ 相对单纯形 Lebesgue 测度的密度。沿本次变化，
$$
       \log p_A(q')-\log p_A(q)
            \ge \sum_{i\in E} a_i h_i\partial_i\log p_A(q)
                                     -C\sum_{i\in E}a_i^2.
$$
先验部分仅在移动的两色均远离零时改变。各符号配分关于边强是凸的对数配分函数，可用原处切面下估。每条边最多一个端点移动，动的分量开平方时二阶误差有统一界，且符号二点至多为一。这一步不用热容上界。

对换元后的熵减去原熵，得上界
$$
    -\sum_{i\in E}a_i\lambda_J[
       \partial_i h_i+h_i\partial_i\log p_A]+C\sum_{i\in E}a_i^2 .
$$
分部后方括号的均值正是 (5) 左侧。令 $a_i=c_2 d_i$，$c_2>0$ 固定充分小，因 $d_i$ 一致有界，这同时保证可逆性及降费至少 $c_3\sum_{i\in E}d_i^2$。等概率选一色子格，由熵的凸性得到 (1)。第一色冻结 FK 的比较由固定表的随机簇格条件成立，(2) 用熵变分式和第一色的逐点序即得。
