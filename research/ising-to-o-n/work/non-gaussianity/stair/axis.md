# 用两个格轴转移替代面对角转移

**研究推导，待复核。** 用[反号间隙](../positive/oscillation.md#一个静态条件)的模型、斜面 $\Sigma$ 与 $\ell(x)=x_1-s x_2$，其中 $0<s<1/16$。设 $\mathcal A$ 是单层 $L^2$ 或其对 $P_{e_1}$ 不变的闭子空间。称 $u$ 在 $\mathcal A$ 中满足反号间隙，若
$$
       \liminf_{n\to\infty}\inf_{f\in\mathcal A,\ \|f\|=1}
                      \|f+\tau_{n u} f\|>0 .
$$
不要求 $\tau_u$ 保持 $\mathcal A$。

## 结论

如果 $e_1$ 满足反号间隙，那么对任何 $\ell(v)>0$ 的整向量 $v$ 及任何固定整数 $k$，有
$$
 \boxed{\quad
    v-k e_1\text{ 满足反号间隙 }
          \quad\Longrightarrow\quad
    v\text{ 满足反号间隙。}
      \quad}                                                        \tag{1}
$$
特别，用 $e_2$ 换掉[斜面检验](../positive/oscillation.md#一个静态条件)中的 $e_1-e_2$ 即可。$e_2$ 和 $-e_2$ 的静态条件相同。这允许对 $e_1,e_1+e_3$ 的检验用 $y$ 作层，对 $e_2$ 的检验用 $x$ 作层。若取后者，则每个 $x$ 层上感兴趣的 $y$ 范围可依赖斜率。

## 从反号取出第一方向的保范

反设单位向量 $f=f_n\in\mathcal A$ 与趋于无穷的 $n$ 有
$$
                         \|f+\tau_{n v} f\|\to0 .
$$

固定正整数 $a$，取整数 $b$ 满足 $b\ell(v)>a$。则 $\|\tau_{bnv} f-(-1)^b f\|\to0$。写 $\Pi$ 为给定 $\Sigma$ 的投影，$T=P_{e_1}$。由[转移的乘法](../cascade/ritt.md#同一张斜格面)，在整个单层空间中有
$$
     1-o(1)\le\|\Pi\tau_{bnv}f\|
          =\|P_{n(bv-ae_1)}T^{an}f\|\le\|T^{an}f\|\le1 .
$$
因此对每个固定 $a$，
$$
                        \|\tau_{an e_1}f-T^{an}f\|\to0 .            \tag{2}
$$

由[第一方向反号间隙的推论](../positive/oscillation.md#从反号间隙到某个整步的-ritt-界)，可取固定的**奇数** $L$，使 $S=T^L$ 在 $\mathcal A$ 上满足 $\|(I-S)S^j\|\le C/(1+j)$。奇性是因为排除弧后只留下有限个奇数阶单位根。对任意固定正整数 $m$，用 (2) 和望远镜得
$$
 \begin{aligned}
   \|\tau_{Ln e_1}f-f\|
       &=\|\tau_{(m+1)Ln e_1}f-\tau_{mLn e_1}f\|\\
       &\le\|(S^{(m+1)n}-S^{mn})f\|+o(1)
        \le C/m+o(1).
 \end{aligned}
$$
先放大 $n$，再放大 $m$，得到 $\|\tau_{k Ln e_1}f-f\|\to0$。由 $L$ 为奇数，$\|\tau_{Ln v}f+f\|\to0$，故 $v-k e_1$ 亦无反号间隙。这证明了 (1)。
