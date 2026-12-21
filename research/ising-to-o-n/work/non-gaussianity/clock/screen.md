# 真实时间在整个分隔带为零的极限质量

使用[时间矩及链表示](laplace.md)的全部输入。$G$ 为磁协方差的连续极限，$Y_m=e^{-m|x|}/|x|$，$\vartheta$ 为时间零反射。以 $\mathcal G$ 表示在二点内积 $\langle f,g\rangle_G=\langle f,Gg\rangle$ 下的磁测试 Hilbert 空间。对有界开集 $E$，记 $P_E$ 为到其中紧支光滑测试的闭包的投影。取 $E$ 的边界零测。

## 只有普通磁预测能支付命中

令 $f,g$ 为远离 $\overline E$ 的实光滑紧支测试，$\Pi_{fg}$ 和 $T_E$ 如[前页](laplace.md#输入)。允许按两端测试对路径测度线性延拓。令
$$
       L_E(f,g)=\lim_{s\to\infty}\lim_R
              \int(1-e^{-sT_E})\,d\Pi_{fg}.
$$
则极限存在，且
$$
         \boxed{\qquad
           0\le L_E(f,f)\le\|P_E f\|_G^2,\qquad
           |L_E(f,g)|\le\|P_E f\|_G\|P_E g\|_G .
                          \qquad}                                  \tag{1}
$$
第一步的命中按**缩放后有正时间**计算。不能在原格点把 $s$ 先送到无穷。后一做法即使只访问一步也算命中，结论不同。

由[非负时间的谱表示](laplace.md#负谱不可能被磁端看见)及极化，令 $Q$ 为 $T=K^{1/2} A K^{1/2}$ 的正谱投影，便有 $L_E(f,g)=\langle Q\psi_f,Q\psi_g\rangle$。映射 $f\mapsto\psi_f$ 由全空间协方差估计扩为 $\mathcal G$ 到 $\mathcal H=L^2(E;\mathfrak h)$ 的压缩。要证 (1)，只须证
$$
                     Q\psi_f=0\quad(f\perp P_E\mathcal G) .          \tag{2}
$$
此处不要求 $f$ 支在外部。

设 $u_f=K^{1/2}\psi_f$。有
$$
    \|(1+m^2)^{1/2}u_f\|_{\mathcal H}\lesssim_E\|f\|_G,\qquad
    \|(1+m^2)^{-1/2}A u_f\|_{\mathcal H}\lesssim_E\|f\|_G .
$$
第一项用 $\|K_m\|$ 的界，第二项用[加权核的平方可积性](laplace.md#一个紧自伴算子)。对全空间紧支光滑 $f$，[端部公式 (7)](laplace.md#三点及全部后续插入的端部)给出
$$
               (A u_f)(x)=v (G f)(x)\qquad(x\in E).
$$
事实上 $u_{f,m}=e(m)Y_m*f$，可将端部公式对 $f$ 积分。即使 $f$ 的支撑碰到 $E$，删去 $|x-a|\le\delta$ 的部分再恢复时，用
$\int Y_m(|x-a|)|f(a)|\,da\le C_f/(1+m^2)$ 和磁谱的加权可积性，故在左侧第一种加权范数中有效。$v$ 有右侧所需的加权平方可积性，取任一固定正距离用端部公式即可。$f\mapsto(Gf)|_E$ 也是从 $\mathcal G$ 到 $L^2(E)$ 的有界算子，由 $e$ 的加权界和第一项得到。因此等式延拓到全部 $f$。当 $f\perp P_E\mathcal G$ 时 $(G f)|_E=0$，便有 $T\psi_f=0$，这证明 (2)。

## 命中的确切代价

再用[磁链闭合 (2)](../branch/identity.md)，则有
$$
               L_E(f,g)=\langle P_E f,P_E g\rangle_G .
$$
此处 $f,g$ 还可以接触或落在 $E$ 中。事实上 $G_E$ 为 $G$ 在 $E$ 的限制，令 $j$ 为从 $L^2(E)$ 到 $\mathcal G$ 的零延拓，则 $j^*j=G_E$，$\overline{\operatorname{ran}j}=P_E\mathcal G$。用[时间矩 (3)](laplace.md)及闭合公式求和，在 $s>0$ 有
$$
       \lim_R\int(1-e^{-sT_E})\,d\Pi_{fg}
               =\alpha s\langle j^*f,(I+\alpha s G_E)^{-1}j^*g\rangle .
$$
先在原点附近用有界算子求和，再用右半平面的全纯性延拓。夹在 $f,g$ 之间的算子为 $\alpha s j j^*(I+\alpha s j j^*)^{-1}$，极限是所述投影。特别只要有一枚端点窗支在 $E$ 内，零时间原子就消失。

## 两侧磁窗和真实分隔

设存在正时间非负光滑紧支 $f$ 满足
$$
          \langle f,G\vartheta f\rangle>\|P_- f\|_G^2,                \tag{3}
$$
$P_-$ 用全部负时间测试。则可固定足够小的 $\delta>0$，存在 $c>0$，使两端按 $f,\vartheta f$ 取样的归一普通桥满足
$$
 \boxed{\quad
    \lim_{\varepsilon\downarrow0}\liminf_R\liminf_{\rm box}
         \Pr\left\{\sum_{|x_1|<\delta R}T_x
                           \le\varepsilon R^3 b_R\right\}\ge c .
        \quad}                                                      \tag{4}
$$
横向没有截断。该结论要求**全程**在分隔带内的总时间小，包括穿过后的一切返回。

由平移在 $\mathcal G$ 上强连续，(3) 的右边换成用 $x_1<\delta$ 的投影仍有固定正差。取
$E=\{|x_1|<\delta,\ |x'|_\infty<M\}$，减小 $\delta$ 使磁窗远离它。由反射和 (1)，$L_E(f,\vartheta f)$ 至多为扩大的过去投影的平方范数，与 $M$ 无关。因此在 $T_E$ 的极限律下，零点原子质量至少为固定正常数。这里 $\Pi_{f,\vartheta f}$ 是正测度，极限律可由两端同窗的时间律极化得到。由弱收敛对每个固定 $\varepsilon>0$ 都有上述概率下极限。扩大横向时，[六面预测](../mirror/window.md#穿过窗口与绕开窗口)给出普通桥离开 $Q_{MR}$ 的归一概率上限至多 $C/M$，用 $g_R\asymp X_R/R^3$、固定倍位置比较和滑动红外上界。取 $M$ 足够大，即证 (4)。

(3) 是连续二点的条件，不反过来假定某些微观预测量有连续极限。一个充分条件是[逆核的正质量](../spectrum/rank.md#逆核的正质量)及该文的谱界。确实 $u=\mathbf1_{\{x_1>0\}}G(f-\vartheta f)$ 有有限逆能量 $\mathcal E$，在正侧可用光滑紧支势逼近。于是
$$
 \|f\|_G^2-\|P_- f\|_G^2
           \ge 2\langle f,u\rangle-\mathcal E(u,u)
           =\langle f,G(f-\vartheta f)\rangle-\mathcal E(u,\vartheta u).
$$
第一步先对任一过去测试 $h$ 把 $\|f-h\|_G^2$ 用 $u$ 从下估计。若逆核在正时间有非零的正质量谱项，末项 $-\mathcal E(u,\vartheta u)$ 对非负非零 $f$ 严格正，由该文 (7) 和 $u\ge0$ 得到。故 (3) 成立。特别地，在无纯接触且 W 成立时，[上纪录选列](../spectrum/rank.md)的二点极限都有这一性质。

## 与首次穿越的直接冲突条件

在[普通桥首次穿越](../speed/crossing.md)的上纪录上，记该文的混合振幅为
$$
          W_R=D_R q^*_{i-\lceil C_*\log_2 A\rceil},
          \qquad R=2^i,\quad
          A=2+\max_{j\le i}2^{-3j/2}X_{2^j}.
$$
该处 $A=R^{o(1)}$。若 (3) 及本文的全部链输入成立，则
$$
                            W_R\longrightarrow\infty .              \tag{5}
$$
否则取一个有界子列。由[首次穿越实际时间](../speed/clock.md)和[穿越低尾](../speed/crossing.md)，在第一次穿完这条带以前已需用去 $R^3 b_R$ 量级的时间，低尾趋零。上界只依赖固定几何常数，两端在紧窗内相隔至少固定正倍的 $R$，可按端点取平均。这与 (4) 矛盾。

上述论证在 $W_R$ 未知时仍给出 (4)。只须能排除其中的快穿分支即可。它比用 $X_R$ 作分母的[普通链检验](../mirror/passage.md)要求严格更小的时间，因为 $b_R/g_R\to0$。
