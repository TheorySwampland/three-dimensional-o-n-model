# 任意空间方向上的实场谱隙

**研究推导，待复核。** 取[混合收缩](schur.md)的三维最近邻零场球面、固定有限 $N\ge3$、偶周期磁化率端点的周期热力学极限、W、可积二荷纪录及共同子列。单层记
$$
          p(b)=\log\mathbb E e^{\langle b,Y\rangle},
           \qquad P=I-vv^{\mathsf T},\qquad K|_{v^\perp}\preceq(1-\gamma)I .
$$
$K$ 的主特征值是一，$\gamma>0$ 固定。对任意实向量场 $b$，$P$ 同时作用于每一色。下面允许 $P b$ 完全集中在少数位置，因而不能直接使用要求逐点受 $v$ 支配的实场余项。

## 两个范围

有 $c>0$ 一致满足
$$
       \boxed{\qquad p(b)\le\frac12\|b\|^2+C-c\tau\|b\|^2
                                       \qquad(\text{全部实场}).\qquad} \tag{1}
$$
写 $b=v h+w,\ P w=w$。对任意固定 $L<\infty$，若
$$
             |\eta h|\le L\sqrt{\log(1/\eta)},\qquad
             \eta\|w\|\le L\log^2(1/\eta)
$$
则有固定 $\epsilon>0$ 使
$$
       \boxed{\quad
         p(vh+w)\le \tfrac12|h|^2+\tfrac{1-\epsilon}2\|w\|^2
                                             +C(\eta|h|)^4 .
           \quad}                                                   \tag{2}
$$
格距门槛可依赖 $L$。其中 $\epsilon,C$ 不随 $L$ 变化。

## 对齐后的亏损

先看标量场，置 $E(g)=\|g\|^2/2-p(g e_1)$。有 $E\ge0$，因为在配对展开中可先取系数绝对值，再用非负窗的 Lee–Yang 次高斯界和 $\|K\|=1$。凸性给
$$
              E(g+l)\le E(g)+\langle\nabla E(g),l\rangle+\|l\|^2/2 .
$$
故 $\|\nabla E(g)\|^2\le2E(g)$，即 $\sqrt{E}$ 的 Lipschitz 常数至多 $1/\sqrt2$，可先在根号内加小正数再取限。

任意场先取 $g_i=|b_i|$，逐点对齐后配分不减，仍由非负配对给出。置 $t=\|g\|$。非负 $g$ 还满足 $E(g)\ge\gamma\|P g\|^2/2$，同时 $\|g-tv\|\le\sqrt2\|P g\|$。因此
$$
        \sqrt{E(tv)}\le (1+\sqrt{2/\gamma})\sqrt{E(g)}.
$$
由[主窗的全轴亏损 (7)](../continuation/response/ising.md#两种衰减一起使用)，
$$
          \tfrac12\|b\|^2-p(b)\ge E(g)
                    \gtrsim_\gamma\frac{\tau^2 t^4}{1+\tau t^2}.
$$
这就证明 (1)。

## 集中项与其余项分开

以下证明 (2)，转动颜色使 $h=t e_1,\ t\ge0$。取 $\alpha=\gamma/N$。固定小数 $\delta>0$，稍后只按 $\alpha$ 选取。令 $T\ge1$ 待选，将
$$
       E_T=\{i:|w_i|>T\|w\|v_i\},\qquad
                     g=w\mathbf1_{E_T^c},\quad r=w-g .
$$
有 $\sum_{i\in E_T}v_i^2\le T^{-2}$。从 $v^{\mathsf T}w=0$ 得
$|v^{\mathsf T}g|\le\|w\|/T$。

又由[三维窗的核界](start.md)，对某个 $q>2$，
$K_{ij}/(v_i v_j)$ 在 $v_i^2v_j^2$ 所给概率下的 $q$ 阶范数一致有界。用 Hölder 在 $E_T\times E_T$ 估 Hilbert–Schmidt 范数得
$$
       \|\mathbf1_{E_T} K\mathbf1_{E_T}\|_{\rm op}
                           \lesssim T^{-\kappa},\qquad
                     \kappa=2-4/q>0.
$$
将 $r$ 逐轴并按系数符号拆成 $2N$ 根列 $r_l$，每一列只占一根轴且系数同号。包含可能的零列。令 $\beta=\delta/(2N)$，由凸性
$$
   p(vh+w)\le (1-\delta)p(vh+g/(1-\delta))
                                +\beta\sum_l p(vh+r_l/\beta).
$$
每一项都保留同样的 $h$，这样线性响应能精确相消。

第一项用[任意有号场的谱隙 (4)](../continuation/response/ising.md#保留任一分量的空间谱隙)，上界为
$$
     (1-\delta)t^2/2+t v^{\mathsf T}g^1+
       \frac{(1-\alpha)\|g\|^2+\alpha\|w\|^2/T^2}{2(1-\delta)}
                  +C\{(\eta t)^4+\eta^4 T^4\|w\|^4\}.
$$
对于 $r_l$ 在纵轴的项，记 $a_l^2=K[ r_l]/\beta^2$，用[两根非负窗的实场 (1)](../duplicate/hardy.md#过渡矩阵的端点求和与两份单窗的余量)，第一根取 $M^1$，第二根取 $|r_l|$ 的第一轴读数并归一，参数为 $t,\ \pm a_l$。误差至多
$$
       C\eta^{4/3}(t a_l)^{4/3}
                             \le C\{(\eta t)^4+a_l^2\}.
$$
这是对两个实参数的估计，允许第二个为负。若 $a_l=0$，其读数本就为零。

若 $r_l$ 在横轴，先取 $e^{tM^1}$ 图。在空轴用同号窗的 Lee–Yang 次高斯界，方差由[横向比较 (1)](../larger/transverse.md#结论)上控为 $2e^{C\eta t}a_l^2$。主窗本身的对数配分至多 $t^2/2$。因此两类合计有
$$
       \beta\sum_l p(vh+r_l/\beta)
          \le\delta t^2/2+t v^{\mathsf T}r^1+
                  C_\delta\{e^{C\eta t} T^{-\kappa}\|w\|^2+(\eta t)^4\}.
$$
先取 $\delta\le\alpha/8$，再取 $T=A e^{B\eta t}$，常数 $A,B$ 充分大，使最后的 $\|w\|^2$ 系数与前面 $1/T^2$ 的损失之和不超过 $\alpha/8$。在指定范围内
$$
                \eta^4 T^4\|w\|^2\le C_L\eta^2
                e^{4BL\sqrt{\log(1/\eta)}}\log^4(1/\eta)=o(1).
$$
代回并用 $v^{\mathsf T}w=0$ 即证 (2)。以上两式对任意固定份独立图的直和仍成立，按层相加即可。
