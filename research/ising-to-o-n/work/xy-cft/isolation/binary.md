# 有界均值的全尺度积分和符号表

**条件引理，研究推导待复核。** 接[全尺度换表](enlarge.md)。把另一份有限维信号 $U$ 限制到 $[-1/2,1/2]^n$ 中，$n\le N^C$，各真窗支在 $B_{N^C}$，其余光滑性和磁矩要求同该文，位置球半径及所有幂改用 $N$ 记。给定真场，独立抽 $b_i=\pm1$，均值 $U_i$，记 $p$ 为实际符号律。下文约定 $U$ 本身不加报告高斯。高斯只留在需要重建的平滑表中。

## 均值立方体的读数

对 $[-1,1]^n$ 上的光滑四形式 $\gamma$，将[全尺度积分 (1)](period.md#泛函)的 $Y$ 换为 $U$，记为 $\mathcal C_U(\gamma)$。即对 $U$ 拉回四形式，取原位的对数伸缩和三个平移槽，再对这一真场读数作该文的位置、正交及尺度积分。仍记粗测试费用为 $\mathcal A=m^B\omega^{1-\theta}$。有
$$
 \begin{aligned}
    \mathcal C_U(d\beta)&=0,\\
   |\mathcal C_U(\gamma)|&\le C_{\delta,\theta}\mathcal A N^C
       \|\gamma(U)\|_2^{1-\delta}
          \big(\|\gamma\|_\infty+\|\nabla\gamma\|_\infty\big)^\delta ,
 \end{aligned}                                                     \tag{1}
$$
对光滑三形式 $\beta$ 及任意充分小的固定 $\delta>0$。系数及导数按 Hilbert 范数计。

记 $A_0=\|\gamma(U)\|_2$，$A_1=\|\gamma\|_\infty+\|\nabla\gamma\|_\infty$。小窗与远中心用[任意局部信号](enlarge.md#任意局部信号的积分)的界，读数在 $t<2$ 阶至多 $C_t N^C A_0$。对宽度 $w>C_\theta(mN)^{C_0}$，在近中心区抹去物理半径 $\sqrt w$ 内的真场，仍先微分再抹去。记所得信号及速度为 $U^*$ 及其标星速度。各坐标中信号差在每个 $k\ge2$ 阶至多 $C\sqrt k\,N^C w^{-c}$，速度差至多 $C k N^C w^{-c}$，$c=(3-\Delta)/2$。故原读数减切后读数在 $t$ 阶至多 $C_t N^C A_1 w^{-c}$。切后读数用[测试端高带](period.md#小窗)与三角不等式，乘位置体积后整个近中心贡献至多 $C_\theta\mathcal A N^C A_1 w^{-c'}$，$c'>0$。不作切除的粗界是 $C_\theta\mathcal A N^C A_0$。两式取几何平均再积 $d\log w$ 得第二式。同样衰减可用于任意光滑三形式的端面，故由[闭形式的 Stokes](period.md#闭形式)得第一式。此处先固定 $n$，用于定性消去的 $\beta$ 的上确界无需随 $N$ 一致。

## 符号表上的无损估计

取[符号外微分](../hodge/cube.md#矩阵)，表 $v=(v_I)$ 的次数为四，$v_I$ 只读 $I$ 外各位。令 $\mathcal I v$ 是[逐坐标仿射插值 (3)](../hodge/cube.md#平移试验)，即在给定均值 $u$ 时把 $v_I$ 积掉独立符号，作为 $du_I$ 的系数。则
$$
       |\mathcal C_U(\mathcal I v)|
                \le C_\theta \mathcal A N^C
                     \operatorname{dist}_{4,p}(v,\operatorname{im} d).
                                                                    \tag{2}
$$
$du_I$ 在此表示按递增指标的有序外积。差分用两端值之差除二，故 $d\mathcal I=\mathcal I d$，按 (1) 可以扣掉准确部分。这里只需证明右边换成 $\|v\|_{4,p}$ 的界，不能直接把 (1) 的上确界用符号串最小概率控制。

先看 $u=U$，由条件 Jensen，$\|(\mathcal I v)(U)\|_2\le\|v\|_{4,p}$。小窗与普通位置项已足够。对大窗的标星变量有 $|U_i^*|\le1/2$，要求信号的有界性逐输入成立。给定真场，按原始均值与标星均值抽符号的密度比为
$$
       L(b)=\prod_i\frac{1+b_i U_i^*}{1+b_iU_i},\qquad
           |L-1|\le C V e^{C V},\qquad V=\sum_i|U_i^*-U_i|.
$$
$V$ 在每个 $k\ge2$ 阶至多 $C\sqrt k\,N^C w^{-c}$。由 $w>C_\theta(mN)^{C_0}$ 可得所需固定高阶下 $L-1$ 有 $C_\theta N^C w^{-c}$ 界。现在 $(\mathcal I v)(U^*)$ 可以由原条件律加权 $L$ 来计算。逐个速度差展开，以 Hölder 配 $\|v\|_{4,p}$ 和这些高矩，所得 $t$ 阶读数差仍有 $w^{-c}$ 的衰减乘 $\|v\|_{4,p}$。切后项本身用高带。其余位置和尺度同 (1)，得到 (2)。

## 逐坐标的同伦

对立方体上的光滑 $j$ 形式 $\Omega$，定义符号表
$$
        (R\Omega)_I(b)
               =2^{-j}\int_{[-1,1]^I}\Omega_I(u_I,b_{I^c})\,du_I .
$$
右端 $du_I$ 为正体积元。每个坐标的基本定理给 $dR=Rd$，并有 $R\mathcal I=1$。定义 $P_i$ 对不含 $i$ 的槽作第 $i$ 坐标的仿射端点插值，对含 $i$ 的槽作该坐标的区间平均。它们彼此交换且与 $d$ 交换，乘积是 $\mathcal I R$。定义 $K_i$ 先作 $\iota_{\partial_i}$，再对每个系数 $g$ 作
$$
        \int_{-1}^{u_i}g(\ldots,t,\ldots)\,dt
              -\frac{1+u_i}{2}\int_{-1}^{1}g(\ldots,t,\ldots)\,dt .
$$
对只含 $i$ 的方向用基本定理，对其它方向用外乘和内乘的反交换，得 $dK_i+K_i d=1-P_i$。故
$$
       1-\mathcal I R=dK+Kd,\qquad
             K=\sum_{i=1}^n P_1\cdots P_{i-1}K_i .                 \tag{3}
$$
取 $j=4$，则 (1) 得
$$
                  \mathcal C_U(\Omega)=
                       \mathcal C_U(\mathcal I R\Omega)
                                       +\mathcal C_U(Kd\Omega).
$$
第一项由 (2) 只需对符号表 $R\Omega$ 求到准确表的距离。第二项只看到五形式，所需的点值中，前段坐标按真实条件独立符号取值，后段取真实均值，另至多五个坐标可在 $[-1,1]$ 任取。确实 $K_i$ 本身只积分坐标 $i$，前段中对余下四个微分槽作区间平均，其余才作端点插值。这组混合中间值在[稀疏求积](symbol.md)中同时受控。
