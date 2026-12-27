# 相对于同一不动律的实际步必严格小于割线

**研究推导，待复核。** 三维最近邻临界自由 XY。用[秩一弧的内部段](../analytic/distance.md#同一参数及中央区间)、[真实相邻两步](../analytic/chain.md#结论)及[固定字母切向](../analytic/limit.md#结论)。在这段中取一列实际整数格长的相邻报告 $p_0,p_1$，共同字母规则的历史和深度满足所引相邻步的要求，当前时刻 $t$，$w=|v(t)|$。收缩到一条内部闭弧即可，$w>0$，固定偏移下 $v(t+z)/v(t)\to1$。以下还假定这两步及所需双向段有[共同指数量级的势](secant.md)，并用同一参照不动律 $q$。可沿访问取当前参数趋于一个**固定**内部点，$q$ 就取该点的固定字母律。

## 结论

若[割线 (1)](secant.md#结论)在所述对数长度上成立，则
$$
     \boxed{\qquad w\le C d^\gamma,\qquad
                    1<\gamma<\min\{2,\rho(1-1/u)\}.
            \qquad}                                                \tag{1}
$$
这里及下文常数可依赖固定参照 $q$。当参照随样本改变时，使用该结论需要[整格势谱](../modulus/moment.md)及所需非零带至三的间隙有共同常数。即使 $q$ 的有限对称群不变能量三层不止一维，(1) 仍成立。

这直接给出相对同参律的距离下界 $d\ge c w^{1/\gamma}$。在[亏损区间](deficit.md#在峰附近有固定符号)内，$w\asymp m$，故
$$
                   d\ge c m^{1/\gamma}\gg m .
$$
不必拿一份绝对 $O(m)$ 的端点误差与 $m/\log^2(e/m)$ 比较。这里的下界使用整盒 $L^\rho$ 加权距离，仍允许小概率记录贡献占满，不能直接改成一张固定表的下界。

## 与两份概率共同改字

用中心报位的有限根对数比 $b_l(p)$，[真实改字层](../analytic/root.md#结论) $d_l(p)=b_l(p)-b_{l-1}(p)$。字母指标始终有限。令 $N=\lceil C\log(e/d)\rceil$ 足够大，
$$
               G=\bigcap_{\epsilon=0,1}
                    \{1/2\le p_{\epsilon,B_N}/q_{B_N}\le2\} .
$$
其 $q$ 概率趋于一，补集概率至多 $C(1+N)^C d^\rho$。由[换律的共同盒 (5)](overlap.md#将一份实际变量读在另一份律上)，两份 $h(p_\epsilon)^\sharp$ 均可在 $G$ 上换回 $b_N(p_\epsilon)$，误差的一阶范数 $O(d^\gamma)$。用[超一次中心估计 (2)](secant.md#结论)的两式相减，
$$
        E_q[\mathbf1_G |b_N(p_1)-b_N(p_0)|]\le C d^\gamma .        \tag{2}
$$
此处只使用同一枚 $z$，即使对它只取带对数的上盖也可以。

## 检出一步

在上述左端有
$$
          \liminf\frac1w E_q[\mathbf1_G |b_N(p_1)-b_N(p_0)|]>0 .    \tag{3}
$$
先固定 $l_0$。对 $b_{l_0}$，[强步长极限 (3)](../analytic/chain.md#强导数和整步的极限)给
$$
          \frac{b_{l_0}(p_1)-b_{l_0}(p_0)}
                      {(\log b)v(t)}
                         \longrightarrow \partial_u b_{l_0}(q)
$$
逐字母成立，因固定盒有共同正底。$u$ 在此式指不动弧定向参数。右端在 $l_0\to\infty$ 时趋于[严格非零的根梯度 (1)](../analytic/limit.md#结论) $\partial U_3 A$ 于二阶。

须将 $l_0$ 至 $N$ 的余层一同估计。取[强步长坐标](../analytic/root.md#结论)的阶数 $1<p_*<\infty$，令 $\mu_i$ 为 $p_i$ 在 $B_l\setminus0$ 上的边缘。记 $\mathscr B_{i,l}=\mu_i^{1/p_*}d_l(p_i)$。由[共同通道步差 (2)、(3)](../analytic/chain.md#结论)，有
$$
       \|\mathscr B_{1,l}-\mathscr B_{0,l}\|_{\ell^{p_*}}
                        \le C w e^{-c l},\qquad
       \|\mu_1^{1/p_*}-\mu_0^{1/p_*}\|_{\ell^{p_*}}
                        \le C w(1+l)^5 .
$$
条件于 $B_l\setminus0$ 的 $q$ 限制到 $G$ 的边缘由 $2\mu_0,2\mu_1$ 同时上盖。故
$$
 \begin{split}
    E_q[\mathbf1_G |d_l(p_1)-d_l(p_0)|]
     &\le C\|\mathscr B_{1,l}-\mathscr B_{0,l}\|_{\ell^{p_*}}\\
     &\quad+C\|\mu_1^{1/p_*}-\mu_0^{1/p_*}\|_{\ell^{p_*}}
                               \|d_l(p_0)\|_{L^{p_*'}(\mu_0)}
         \le C' w e^{-c'l}.
 \end{split}
$$
确实将左边逐值的权写成 $\mu_1^{1/p_*}$ 乘剩余项，后者由 $2\mu_0^{1/p_*'}$ 上盖。末步用[未微分的指数尾 (11)](../relative/matched.md#真实根规格的加权入口)。在 $l_0<l\le N$ 求和，再取 $l_0$ 足够大，得 (3)。结合 (2) 即证 (1)。因此压住速度幂只用同一割线，不需要不同访问在同一稀有记录上的导数比较。
