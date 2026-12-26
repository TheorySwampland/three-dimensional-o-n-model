# 停止高度之间的校准值唯一且可复合

**研究推导，待复核。** 本页加强[近零质量重标](crossover.md)和[有限部](offset.md)。保持同一 $\kappa$、小场基准类、锐窗常数及选数处方。称两套参数为
$$
       A=(e,d),\qquad B=(e',b),\qquad
       \lambda=\frac b{5^k d},\qquad
                    e'=e/\sqrt\lambda,\qquad k\in\mathbb Z .
$$
两端最粗值及电荷取在上述结论允许的范围。高度数分别为 $N,N+k$，后者只要求在尾部为正。记 $\epsilon=d5^{-N}$，则 $\epsilon'=\lambda\epsilon$，最细格电荷相同。$k$ 是两端输入之间的固定整数，允许在以后选取第二个物理极限时再改变。

## 结论

[冻结中心](period.md#结论)之差有**全序列**极限
$$
  \boxed{\quad
    \Delta_{AB}=\lim_{N\to\infty}
       \frac{2e^2}{\epsilon}
                 \big(\mu_{*,N+k}(e',b)-\mu_{*,N}(e,d)\big).
       \quad}                                                       \tag{1}
$$
令 $a_{AB}=4\kappa(1-\lambda^2)+\Delta_{AB}$。若 $C$ 是第三个相容输入，尺度比为 $\lambda_{BC}$，则 $\lambda_{AC}=\lambda\lambda_{BC}$ 且
$$
 \boxed{\quad
        \Delta_{AC}=\Delta_{AB}+\lambda^2\Delta_{BC},
               \qquad a_{AC}=a_{AB}+\lambda^2a_{BC}.
       \quad}                                                       \tag{2}
$$
因此[原先的 $t^\diamond_e$](crossover.md#选共同连续子列)在给定参考终点和此配平处方后不依赖所选的层列、连续子列或聚点。其中间的物理质量差也不依赖它们。以下不给连续场的唯一性结论。

## 一个固定高度的极限

在同一细环面上对齐两套数据，最粗环面边长取 $M$ 及 $M/5^k$。首先设 $k\ge0$，$M$ 可任意大且满足相应整除。对固定 $N$，记系统 $A$ 的归一质量提取为
$$
        A_h^{N,M}=5^{-2(N-h)}\mathrm{mm}(\mu_*(N,ML),h),
                       \qquad L=5^N ,
$$
这里在实际的有限中心上读取。对各固定 $h$，存在唯一极限 $A_h^A$，按先热力学、再 $N\to\infty$ 的顺序取得。

具体地，固定 $N$ 时由[两周期比较 (5)](period.md#抽取二次系数并闭合)，在第二张环面上先用第一张的中心输入，再由[质量方向差分](stability.md#变量和局部界)及[中心收敛](period.md#结论)换回第二张的实际输入。故每个高度的提取值为 Cauchy 列。对任意去格距序列，每个 $N$ 上都可选足够大的 $M_N$ 使所有提取值同热力学极限的误差至多 $1/N$，同时满足[固定周期的整除](orbit.md#候选总作用)。用周期候选的共同紧性，存在同时读取所有固定高度的再抽取。[候选唯一性](contraction.md#结论)说明各高度的数值与任何选择无关。故确有全序列极限。对于系统 $B$ 的 $A_{h+k}^{B}$ 同样成立。不必有两套总步数同样的热力学误差率。

## 用共同细端读出反项差

先在有限环面，令
$$
        z_{N,M}=5^N\big(\mu_B-\mu_A\big).
$$
它有与 $N,M$ 无关的上界，由[两端的轨道比较 (4)](offset.md#按步分开)得到。将 $A$ 的前 $N$ 步改为 $x_0'=\lambda\epsilon$，仍用 $\mu_A$，记为 $I$。由[实总作用差 (6)](range.md#跨级求和)及[二次系数提取](range.md#闭合局部界)，对任意 $0\le h<N$ 有
$$
           |A_h^I-A_h^{N,M}|\le C 5^{-\gamma h},
                \qquad \gamma=(8/5)(19/20)>1 .                     \tag{3}
$$
$A_h^I$ 取相同的 $5^{-2(N-h)}$ 归一。这个严格大于一的幂使改变真空值的影响在较细高度消失得快于输入质量的放大项。

比较 $I$ 和 $B$ 的共同前 $N-h$ 步。它们有相同的参数和窗口，使用[核的唯一性与复制](period.md#线性核与复制)以及[重编号](../gauge/restriction.md#无去除区的递推逐步相同)。设
$$
             D_{N,h}=1-\frac{4\kappa b^2 5^{-2(h+k)}}
                                             {\mathrm{pin}(N-h)} .
$$
对两条有界轨道使用[质量方向下界和误差 (2)](stability.md#变量和局部界)，得到
$$
   A_{h+k}^{N+k,M/5^k;B}-A_h^I
      =5^{-h}z_{N,M}
             \big(D_{N,h}^{-2}
                      +O(E 5^{-h/2}(1+\ell+h)^8)\big),              \tag{4}
$$
其中 $E=e\sqrt d$。误差只用这段前缀的耦合和。由 $D_{N,h}^{-2}=1+O(5^{-2h})$、(3) 和 (4)，
$$
 \left|z_{N,M}-5^h\big(A_{h+k}^{N+k,M/5^k;B}-A_h^{N,M}\big)\right|
       \le C\big(5^{-(\gamma-1)h}
                          +E5^{-h/2}(1+\ell+h)^8\big).              \tag{5}
$$
先对任一固定 $h$ 取两次极限的上、下极限，右边一致。左边括号内的两个提取系数均有唯一极限。送 $h\to\infty$，得 (1)，且
$$
        \Delta_{AB}=\frac{2e^2}{d}
              \lim_{h\to\infty}5^h\big(A_{h+k}^B-A_h^A\big).
                                                                    \tag{6}
$$
$k<0$ 时交换两端，有 $\Delta_{AB}=-\lambda^2\Delta_{BA}$。三端时将有限层的输入差相加，$2(e')^2/\epsilon'=2e^2/(\lambda^2\epsilon)$，直接给 (2)。

## 单位磁通和质量坐标

将 $B$ 的质量平方增量记作 $u$。对应的 $A$ 参数为
$$
                       t=a_{AB}+\lambda^2 u.                        \tag{7}
$$
[重标恒等式 (6)](crossover.md#选共同连续子列)在参考族有共同连续响应的范围内成立。现在跨层校准已给出全序列值，不必为 (7) 再抽取专门的子列。给定任一相容轨道上的固定参考 $R$，定义
$$
           t_A^\diamond=4\kappa+\Delta_{AR},\qquad
           t_B^\diamond=4\kappa+\Delta_{BR}.
$$
则精确有
$$
       t_A^\diamond=a_{AB}+\lambda^2 t_B^\diamond,\qquad
          \boxed{\quad
             \frac{t-t_A^\diamond}{e^4}
                   =\frac{u-t_B^\diamond}{(e')^4}.\quad}           \tag{8}
$$
例如固定 $d,e_\circ$，取[最粗参考选择](crossover.md#结论)。同一 $d$ 下的电荷按 $\sqrt5$ 的整数幂变化时，只要仍在参考电荷以下，共用同一终点。式 (8) 是在这些重标下的无量纲质量坐标。若另换参考终点，同一轨道上这个坐标会整体平移一个常数。未要求不同轨道共用同一常数。正则化的相容条件是 $e'\sqrt b=5^{k/2}e\sqrt d$，不能仅由物理量纲把不同的离散序列视为同一条。

[窗口有限部](offset.md#结论)因而给对**唯一**校准值的估计。在上述固定 $d,e_\circ$ 的轨道上，
$$
                  t_A^\diamond
          =4\kappa+\frac{2e^2}{d}D(d)+O(e^4(1+\ell)).
$$
在 $t_A^\diamond-t\ge 4\kappa\lambda_K^2$ 的区间，[联合响应、隙及重标](crossover.md#两个尺度区间)现在适用于任一给定的连续起始列，可按不同观察量继续作共同抽取。这里没有把配平原点当成无隙边界。

## 无须隙的集合版本

即使 $u$ 不在上述连续响应范围，也可对**允许趋零质量误差**的磁通聚点集使用 (7)。每个固定层先用冻结中心，允许任意热力学子列，之后取 $N\to\infty$，并允许给 $t$ 加 $\eta_N\to0$。记所有所得磁通律的集合为 $\mathcal C_A(t)$。用相同方式定义 $\mathcal C_B(u)$。则
$$
     \boxed{\quad
       \mathcal C_B(u)=
              \big\{\operatorname{Law}(h\mapsto\lambda J(h(\lambda\,\cdot))):
                                \operatorname{Law}(J)\in\mathcal C_A(t)\big\}.
        \quad}                                                      \tag{9}
$$
事实上用 (1) 的有限层表达式 $\Delta_{AB,N}$，(7) 在层号 $N,N+k$ 上只须将 $u$ 改为
$u+(\eta_N+\Delta_{AB}-\Delta_{AB,N})/\lambda^2$。此误差趋零，而且每个参考侧趋零误差也能反向取得。原格正律按[精确换元](range.md#精确换元)相同，单位磁通细面权之比给 (9)。没有在任一质量处假设热力学或连续的唯一性。若只取严格固定 $t$ 的层列且质量响应可能跳跃，不能从这个集合等式直接删去允许的误差。可参见[单侧质量极限的旋转结论](../gauge/comparison.md#连续磁通)。
