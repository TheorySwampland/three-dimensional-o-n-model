# 任意选取部分问答的互信息下降

**格点推导，待复核。** 取[交错观测](interactive.md)的两端真角 $U,V$、真实律 $P$、独立真实边缘积 $Q$，设标准柱曲率一致有界。用 $t=\rho^\gamma,\ e_t=t^4\log^2(2/t)$，$\rho$ 取小盒到远处的半径比或两盒半径乘积除以中心距平方。$F_z(U),H_z(V)$ 仍按[中间真表](relay.md)选取，$z$ 独立取自该表的真实边缘 $\pi$。

两端可交错询问，第 $i$ 步根据过去选择一端，只依该端及已知资料生成回答 $Y_i$。用 $\mathcal A_i$ 表截至此步的全部历史，事前随机选择可先作为独立回答给出。$\mathcal A_0$ 可已含任何一段这样的历史。令 $0\le w_i\le1$ 由 $\mathcal A_{i-1}$ 决定，只在询问 $U$ 时取非零。记
$$
     \Delta_i^\lambda f=E_\lambda[f\mid\mathcal A_i]
                          -E_\lambda[f\mid\mathcal A_{i-1}] .
$$
考虑两项
$$
 \begin{aligned}
   D_w&=\sum_i E_P\!\left[
       w_i\log\frac{dP(Y_i\mid V,\mathcal A_{i-1})}
                         {dP(Y_i\mid\mathcal A_{i-1})}\right],\\
   R_w&=\Re\int\sum_i E_P\!\left[
                   w_i\,\Delta_i^P F_z\,\Delta_i^P H_z\right]d\pi(z).
 \end{aligned}
$$
$D_w$ 非负，是按指定比重计入的条件互信息下降。各步均读真实带号答案，$R_w$ 只检验两份标量预测的同步增量，无需对步数和未选步的总贡献作假设。则
$$
        \boxed{\qquad
                 |D_w-R_w|\le C(\sqrt{D_w e_t}+e_t).
             \qquad}                                                 \tag{1}
$$
也可以同时选择另一端的问答，只需在 $D_w$ 中将相应的 $V$ 换成 $U$，两种方向相加。特别对非相邻的精度区段和依历史选中的若干问答，误差中的 $e_t$ 仍只计一次。对连续一段直接由[端点估计 (2)](interactive.md)相减，既不能保证此处的 $\sqrt{D_w}$，也不能任意选步。

## 独立律中的两个鞅差

写 $\mathcal B_i=\sigma(V,\mathcal A_i)$，$\Delta_i^{V,Q}$ 为在此递增资料下的 $Q$ 鞅差，定义
$$
    d_i f=\Delta_i^{V,Q} f-\Delta_i^Q f,\qquad
    g=2\Re C_{UV},\qquad
    M=\Re\int F_z H_z\,d\pi(z),\qquad
    r_w^2=\sum_i E_Q[w_i|d_i g|^2].
$$
[两侧首荷的乘法 (4)](relay.md#中间表上的近似乘法)及[首荷的近似律 (4)](interactive.md#独立预测的剩余部分)给出
$$
 \begin{aligned}
    &\|g\|_\infty+\|M\|_\infty\le Ct,\qquad
                       \|M-g/2\|_{L^2(Q)}\le C\sqrt{e_t},\\
    &L=(1+g)Q,\qquad D(P\Vert L)\le Ce_t.
 \end{aligned}                                                       \tag{2}
$$
以下取 $t$ 充分小，$1+g$ 距一不超过 $1/4$。其它情形 $D_w\le I_P(U:V)$ 由互信息链式法则，$R_w$ 由 Cauchy 和鞅差正交直接有界，故放大常数即可。

在 $Q$ 下给历史后两端独立。因此在读 $U$ 的步，给 $\mathcal A_{i-1}$ 与给 $\mathcal B_{i-1}$ 的 $Y_i$ 核相同，记为 $q_i$。在 $L$ 下对应的两份核对 $q_i$ 的密度为
$$
    a_i=1+\frac{\Delta_i^Q g}{1+E_Q[g\mid\mathcal A_{i-1}]},
    \qquad
    b_i=1+\frac{\Delta_i^{V,Q}g}{1+E_Q[g\mid\mathcal B_{i-1}]},
                 \qquad u_i=b_i-a_i .
$$
所有涉及这些核的积分均限在读 $U$ 的步。由有界性和两组鞅差的正交，
$$
    a_i,b_i=1+O(t),\qquad
    \sum_i E_Q[w_i|u_i-d_i g|^2]\le Ct^4,\qquad
    \sum_i E_Q[w_i|d_iM-d_i g/2|^2]\le Ce_t .                       \tag{3}
$$
因而 $r_w\le Ct$。

对 $l_i=u_i$ 或 $l_i=d_i M$，记
$$
           T_l=\sum_i w_i\int l_i^2\,dq_i .
$$
在 $Q$ 下有 $E_Q\exp(c T_l/t^2)\le C$。事实上两者都由 $\mathcal A,\mathcal B$ 下 $g,M$ 两组鞅各自可预测平方和的常数倍上盖，见[有界预测的平方和](martingale.md#有界预测的平方和)。故对
$$
            T=\sum_i w_i\int l_i l_i'\,dq_i
            \quad(l_i,l_i'\in\{u_i,d_iM\})
$$
同样有 $E_L\exp(c|T|/t^2)\le C$。由[指数矩下换测度 (2)](martingale.md#有界预测的平方和)和 (2)，
$$
       |E_P T-E_L T|\le Ct^2\sqrt{e_t}\le C e_t,\qquad
       |E_L T-E_Q T|\le Ct E_Q|T|\le Ct(r_w^2+e_t).
                                                                    \tag{4}
$$
这里预先在 $q_i$ 下只平均本步答案，$T$ 仍随机。对有号情形最后一步用 $2|l_i l_i'|\le l_i^2+(l_i')^2$。

## 只移动本步的两个答案核

给定实际历史，写 $p_i^0=P(Y_i\mid\mathcal A_{i-1})$，
$p_i^1=P(Y_i\mid\mathcal B_{i-1})$。两份相对熵分别为
$$
        k_i^0=D(p_i^0\Vert a_i q_i),\qquad
        k_i^1=D(p_i^1\Vert b_i q_i).
$$
它们是读 $U$ 时的非负随机量。按两组资料各用一次熵链式法则，
$$
             \sum_i E_P[w_i(k_i^0+k_i^1)]\le 2D(P\Vert L)\le Ce_t.
                                                                    \tag{5}
$$
若 $K_i$ 为 $\mathcal B_i$ 上的实测试，$|K_i|\le Ct$，
$\sum_i E_P[w_i\int K_i^2dq_i]\le C(r_w^2+e_t)$，则
$$
   \left|\sum_i E_P\!\left[w_i\int K_i(d p_i^j-c_i^j\,dq_i)\right]\right|
        \le C(r_w\sqrt{e_t}+e_t),\qquad
                   (c_i^0,c_i^1)=(a_i,b_i).                         \tag{6}
$$
积分时固定 $\mathcal B_{i-1}$，只改 $Y_i$ 的核，即使 $j=0$ 也保留本步以前给定的 $V$。由[平方 Hellinger 换测度 (7)](interactive.md#条件独立重抽的熵)逐历史应用，再用 Cauchy 和 (5) 即得。$K_i=\log(b_i/a_i)$ 和 $K_i=d_iM$ 都可用 (6)，由 (3)、(4) 及 $|\log(b_i/a_i)|\le C|u_i|$。

把 $D_w$ 的对数比写成 $\log(b_i/a_i)$ 与两次改核的对数比。后二者按 $P$ 积分后的和是 $\sum_i E_P[w_i(k_i^1-k_i^0)]$，因为 $w_i$ 可在 $\mathcal A_{i-1}$ 读出。对前者用 (6) 的 $j=1$，得
$$
  \begin{aligned}
    D_w&=\sum_i E_P[w_i D(b_iq_i\Vert a_iq_i)]
                                +O(r_w\sqrt{e_t}+e_t)\\
       &=\tfrac12 r_w^2+O(r_w\sqrt{e_t}+e_t).
  \end{aligned}                                                       \tag{7}
$$
这里每份相对熵等于 $(1/2+O(t))\int u_i^2 dq_i$，再用 (3)、(4)，且 $t r_w^2\le Ct^2 r_w$。

## 从两套预测回到同一真实预测

先定义
$$
  R'_w=\Re\int\sum_i E_P[w_i\,\Delta_i^Q F_z\,\Delta_i^P H_z]\,d\pi(z).
$$
在读 $U$ 的步，
$$
               d_i M=\Re\int
                   \Delta_i^Q F_z\,
                   (H_z-E_Q[H_z\mid\mathcal A_{i-1}])\,d\pi(z).
$$
确实此步在 $Q$ 下不改变对 $H_z$ 的预测，且在给定 $V$ 时对 $F_z$ 的预测仍等于只给历史时的预测。在给定 $\mathcal A_{i-1}$ 后，将 $Y_i$ 与 $V$ 按各自条件边缘独立重抽，只含 $Y_i$ 或只含 $V$ 的项均不改变均值。故
$$
        R'_w=\sum_i E_P\left[w_i\int d_iM\,(dp_i^1-dp_i^0)\right].
$$
由 (6) 及 (4)、(3) 依次得
$$
  \begin{aligned}
       R'_w&=\sum_i E_P\left[w_i\int(d_iM)u_i\,dq_i\right]
                              +O(r_w\sqrt{e_t}+e_t)\\
            &=\tfrac12 r_w^2+O(r_w\sqrt{e_t}+e_t).
  \end{aligned}                                                       \tag{8}
$$

最后将 $\Delta_i^Q F_z$ 换成 $\Delta_i^P F_z$。由 $\|F_z\|_\infty\le C\sqrt t$、[两套后验的全部鞅差 (1)](martingale.md)和 $D(P\Vert Q)\le Ct^2$，有
$$
        E_P\sum_i |\Delta_i^P F_z-\Delta_i^Q F_z|^2\le Ct^3 .
$$
对 $H_z$，在已知 $\mathcal A_{i-1}$ 后，按 $Y_i$ 改动 $V$ 的条件分布，Pinsker 给
$$
                 E_P\sum_i w_i|\Delta_i^P H_z|^2\le Ct D_w .
$$
这两式均对 $z$ 一致，故 $|R'_w-R_w|\le Ct^2\sqrt{D_w}$。代入 (7)、(8)，用 $r_w^2\le C(D_w+e_t)$ 即得 (1)。可数步时两组鞅差都平方可和，有限截断后的结论保持。

## 按历史比较下降量

在给定历史上记本步回答与对侧真表的互信息为 $d_i^\ast\ge0$，记标量同步增量对本步答案条件平均后的实值为 $r_i^\ast$，即 $D_w=\sum_i E_P w_i d_i^\ast$、$R_w=\sum_i E_P w_i r_i^\ast$。对任意 $0<\epsilon\le1$，取权重为两个差值各自为正的历史指标，(1) 给
$$
   \sum_i E_P\left(\left|d_i^\ast-r_i^\ast\right|-\epsilon d_i^\ast\right)_+
                                \le C e_t/\epsilon .
$$
故即使计入任意依已知资料选中的离散步骤，超出相对误差的正余项仍可在二维格面上求和。
