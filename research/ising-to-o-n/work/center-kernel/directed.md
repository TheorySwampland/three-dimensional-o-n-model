# 逐步任选左右不同的正分解

## 一　半步及其两种自耦合

沿用[交替空间](alternate.md#交替的两个层空间)的实层转移 $T$、首值 $\lambda$ 及实层代价 $V,S$。以下把原来的 $T=AA^*$ 放宽到
$$
                   T=A_j B_j^*=B_j A_j^*
$$
其中 $A_j,B_j$ 都是从中间空间到实层的正核。第二个等号只用 $T$ 自伴。中间空间及其参考概率 $\tau_j$ 可以逐步选择。实层状态空间与参考概率记为 $E,\sigma$。先取各空间紧致、各核严格正连续，也适用于[高斯分解](product.md)。

对半步核 $X$，实层边缘 $p$ 和相应的中间边缘 $\rho$，定义
$$
 \begin{aligned}
 C_X(p,\rho)&=\tfrac12[D(p\Vert\sigma)+D(\rho\Vert\tau)+\log\lambda]
        +\inf_{\Gamma\in\mathcal C(p,\rho)}
          [D(\Gamma\Vert p\otimes\rho)-\Gamma(\log X)],\\
 V_X(\rho)&=2\inf_p C_X(p,\rho).
 \end{aligned}                                                        \tag{1}
$$
始终用原转移的 $\lambda$，即使 $X^*X$ 的首值与 $\lambda$ 不同。因此单个 $V_X$ 可以为负。对任意两个半步核 $X,Y$，中间边缘分别为 $\rho,\zeta$，定义
$$
 \boxed{\quad
 S_{XY}(\rho,\zeta)=
       \inf_p[C_X(p,\rho)+C_Y(p,\zeta)]
                   -\tfrac12[V_X(\rho)+V_Y(\zeta)]\ge0 .
 \quad}                                                               \tag{2}
$$
$S_{XY}(\rho,\zeta)=S_{YX}(\zeta,\rho)$。等价地，写
$$
    K_{XY}(z,w)=\int X(x,z)Y(x,w)d\sigma(x)
$$
则 (2) 等于[耦合代价](action.md#记号)的 $\Phi_{K_{XY}}(\rho,\zeta)$ 减去 $\Phi_{K_{XX}}(\rho,\rho)$ 与 $\Phi_{K_{YY}}(\zeta,\zeta)$ 的半和。按 $K$ 的分解补上实层，或按中间的实层拼接两段，即和[半步的代价](alternate.md#一半步的代价)一样得到这个公式。特别，两个单侧项都用自己的自耦合，不给 $K_{XY}$ 假设对称性或算子正性。

对同一分解 $T=A B^*$，则
$$
             V^\#_{AB}(\rho)=\tfrac12[V_A(\rho)+V_B(\rho)]\ge0 .
$$
确实，任取两个实层边缘 $p,q$，有
$C_A(p,\rho)+C_B(q,\rho)\ge\tfrac12[V(p)+V(q)]+S(p,q)\ge0$，
因为在给定 $p,q$ 时还可对中间的 $\rho$ 取极小。再对两个实层分别取下确界即得。

## 二　退回同一个中间边缘

一根原柱两端距离 $2L$，单层边缘按距中心的步数记为 $p_j$。从 $p_{j-1}$ 到 $p_j$ 取分解 $A_j B_j^*$，近中心的半步用 $A_j$。$\rho_j$ 表示真实路径按该分解条件抽出的中间边缘。另一侧使用镜像选择。仍取
$$
   V_j=V(p_j),\qquad s_j=S(p_{j-1},p_j),\quad
   a_j=\tfrac12(V_{j-1}+V_j)+s_j,\quad
   R_j=\tfrac1j\sum_{i=1}^j a_i,\quad \Delta_j=a_j-R_{j-1}\quad(j\ge2).
$$
记 $C_j^-=C_{A_j}(p_{j-1},\rho_j),\ C_j^+=C_{B_j}(p_j,\rho_j)$，有 $a_j=C_j^-+C_j^+$。真实路径任一区间在给定首末边缘时仍最优，故
$$
    s_j^*=S_{B_{j-1} A_j}(\rho_{j-1},\rho_j)
     =C_{j-1}^++C_j^-
        -\tfrac12[V_{B_{j-1}}(\rho_{j-1})+V_{A_j}(\rho_j)]
                                     \qquad (2\le j\le L).
$$
以上区间的最优性也可直接看[逐步拼接](action.md#二固定边缘后的精确极小)的证明，允许层与层之间的核不相同。

**定理。** 置 $V_j^\#=V^\#_{A_j B_j}(\rho_j)$。则
$$
 \boxed{\begin{aligned}
   R_{j-1}\le V_j^\#&\le a_j &&(2\le j\le L),\\
   s_j^*&\le\Delta_{j-1}+\Delta_j &&(3\le j\le L),\\
   V_j^\#-V_0+s_j^*+s_{j+1}^*
      &\le S_{B_{j-1} A_{j+1}}(\rho_{j-1},\rho_{j+1})
                                                  &&(2\le j<L).
 \end{aligned}}                                                       \tag{3}
$$
关键在第一行下界，不能直接把不同核的 $V_{A_j},V_{B_j}$ 各自下界为 $R_{j-1}$。

取两边的 $\rho_j$ 之间的整段。段代价为 $2(j-1)R_{j-1}+2C_j^-$。现在让沿途全部中间边缘都等于 $\rho_j$，在中间边缘之间的 $2j-1$ 个实层位置，按次序采用
$$
               A_j,A_j\ ;\ B_j,B_j\ ;\ A_j,A_j\ ;\ \cdots\ ;\ A_j,A_j .
$$
每对表示进出一个实层的两个半步，首末各用 $A_j$。因此所有完整的实层到实层的转移仍为 $A_j B_j^*$ 或 $B_j A_j^*$，都等于原 $T$。与区间外相接处原有的 $B_j$ 也与新的 $A_j$ 匹配。各实层可分别取使 (1) 极小的边缘，或取逼近下确界的序列。由最优性，
$$
         j V_{A_j}(\rho_j)+(j-1)V_{B_j}(\rho_j)
                           \ge 2(j-1)R_{j-1}+2C_j^- .
$$
这里改变了中间分解，比较仍成立，因为给定完整柱的实层路径，可以按新分解补入所有中间变量，其最小总自由能与原来的完全相同。用 $V_{A_j}(\rho_j)\le2C_j^-$ 即得第一行下界，上界直接由 (1)。特别
$$
       (2C_j^--V_{A_j}(\rho_j))+(2C_j^+-V_{B_j}(\rho_j))
                   =2(a_j-V_j^\#)\le 2\Delta_j,                    \tag{4}
$$
两项都非负，故也得第二行。

最后从一侧删去 $\rho_j$，把两个实层位置换成一个，进出所用的核为 $B_{j-1},A_{j+1}$。两侧保留的完整转移仍各自有原来的两个因子。中心 $p_0$ 处补一个实层整步的停留。取新段最优值，删去的两项中 $V_{A_j},V_{B_j}$ 各占一半，保留的单侧项相消，得到第三行。

## 三　同步比较

若固定中心的一个[受控插入](action.md#四读出中心插入)的交换差沿子列有严格正下界，且 $q_L\le C L\log^2 L$，则对任一 $0<\alpha<1$，在 $3\le j<\lfloor L/2\rfloor$ 除去 $1/j$ 权和 $O((\log L)^\alpha\log\log L)$ 的集合以外，必有
$$
 \boxed{\quad
    S_{B_{j-1} A_{j+1}}(\rho_{j-1},\rho_{j+1})
      \ \ge\ (R_{j-1}-V_0)+s_j^*+s_{j+1}^*,
       \qquad
    s_j^*+s_{j+1}^*
      \le C (\log L)^{-\alpha}(R_{j-1}-V_0).
 \quad}                                                               \tag{5}
$$
$R_{j-1}-V_0$ 有统一正下界。[对数求和](alternate.md#三一个对所有分解都适用的判据)只用 $a_j,R_j,\Delta_j$，故同一集合对所有分解以及各步方向的任意选择都成立。即使只希望比较某个 $j$，也可针对该 $j$ 重新选择三根实层转移的分解。

一个直接的充分条件是，对某个 $0\le\theta<1$，每个充分大的 $L$ 都能在 $1/j$ 权和至少 $c\log L$ 的层距上逐一找到三份分解，使
$$
    S_{B_{j-1} A_{j+1}}(\rho_{j-1},\rho_{j+1})
         \le C(\log L)^\theta(s_j^*+s_{j+1}^*)+o(1)
$$
且末项在所用指标上一致。取 $\theta<\alpha<1$ 即与 (5) 矛盾。还可在右侧加上同一对数幂乘 $\Delta_{j-1}+\Delta_j+\Delta_{j+1}$，证明不变。用于真实球面柱时，按[一步测试和消层](../ising-ii/prism/bridge.md#中心缺额)即可消去沿柱方向的中心平移异常。
