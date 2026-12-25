# 任意分量的点插入及其横向格差

**研究推导，待复核。** 采用[单点磁插入](point.md#结论)的模型和记号，现在允许任意固定有限 $N\ge3$。定义
$$
       a_d^2=d^{-3}\sum_{i\in Q_d}\mathbb E[X_i X_0],
        \qquad
       S_d=a_d^2+\sum_{j\ge1}g_{jd}.
$$
本页假设该级数有限。如果[向外条件](../slow/strip.md#向外的条件)在 $d$ 成立，就有 $S_d\lesssim a_d^2$。

## 结论

在零层任一点 $y$ 有
$$
                   \boxed{\quad
           \|T^d M_{X_y}T^d\|\ \le\ C\sqrt{S_d} .
                       \quad}                                      \tag{1}
$$
这里不依赖逐标签 Wick 上界。因而[隔带的余图单点响应](separated.md#在同一侧另给一份远处读数)中，(1) 和 (6) 的 $d^\zeta a_d$ 可以整体改为 $\sqrt{S_d}$。本页不从 $d g_d\to0$ 推出所需的级数有限。

## 平滑点的重复插入

记 $A(i)$ 如[插入位置的格差](separated.md#插入位置的格差)，取 $0<\delta<1/8$ 及 $B=Q_{\lfloor\delta d\rfloor}(d e_1+y)$，令
$$
            A_B=|B|^{-1}\sum_{i\in B} A(i).
$$
该盒关于中面反射对称，故 $A_B$ 自伴。在真实自旋律上以 $F_j$ 表示盒 $B+2dj e_1$ 中的 $X$ 均值。则
$$
               \sup_j\sum_{k\in\mathbb Z}\mathbb E F_jF_k
                             \le C_\delta S_d .                     \tag{2}
$$
自配项用盒和及单权上界，异盒间的轴距至少为 $d|j-k|$。用[轴向单调](../../large-charge/tensorhardy.md#轴值和与盒内和)即可。

固定整层上任一有限位置的自旋多项式 $\psi$。按[重复带](../slow/kernel.md#重复带两端的有限支撑测试)展开偶数 $k$ 次幂，在两端读 $\bar\psi,\psi$，中间为 $F_0,\ldots,F_{k-1}$。对端读数逐项取系数绝对值，并将所有轴换为第一轴，所得矩支配原矩的绝对值，理由见[实轴的逐个配对](point.md#实轴的逐个配对)末段。端多项式可用加入端位置的第一轴单位正场控制，常数只依赖多项式。令 $H$ 为两端出现位置上 $X$ 的和，按重数计，空表取零。对任一 $t>0$，按幂展开的系数非负，
$$
  \begin{aligned}
   0\le\langle\psi,A_B^k\psi\rangle
        &\le C_\psi t^{-k}\,
                   \mathbb E\exp\Big(t\sum_{j=0}^{k-1}F_j+H\Big)\\
        &\le C'_\psi t^{-k}\exp(C_\delta k t^2 S_d/2).
  \end{aligned}
$$
末步直接用 $H$ 有界及[单窗磁指数界](../amplitude/tilt.md#一根外腿的高阶相对估计)。取 $t=S_d^{-1/2}$，由谱定理及测试稠密性，
$$
                        \|A_B\|\le C'_\delta\sqrt{S_d}.             \tag{3}
$$

## 收回单点

写 $L_d=\|T^d M_{X_y} T^d\|$。当 $d\ge4$ 且 $h=\lfloor d/2\rfloor$，在 $A(i)$ 和正中心的算子中间都保留 $T^h M_X T^h$，两边还余至少 $d/4$ 步。由[格差证明](separated.md#插入位置的格差)对每个单位步只付 $C L_h/d$。所以
$$
          L_d\le C'_\delta\sqrt{S_d}+C\delta L_h .                 \tag{4}
$$
常数 $C$ 不依赖 $\delta$。有 $a_h^2\le C a_d^2$。前 $d$ 以内的 $g_{jh}$ 只有固定多项，各由 $C a_d^2$ 控制。往后按 $[jd,(j+1)d)$ 组合，每组至多四项，均不超过 $g_{jd}$。故有 $S_h\le C_* S_d$。取 $\delta$ 使 $C\delta\sqrt{C_*}<1/2$，由 (4) 归纳即得 (1)。同法保留中间固定正比例的 $T$ 幂，[任意阶格差 (3)](separated.md#插入位置的格差)可用 $L_d=C\sqrt{S_d}$。在该处后续插值中用 $a_r\le (d/r)^{3/2}\sqrt{S_d}$ 即可。
