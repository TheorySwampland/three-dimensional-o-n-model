# 格距变化中的大正质量与磁通全频首项

**研究推导，待复核。** 取冻结 GG 中心，裸参数按[反项线性首项](counterterm.md)与[物理单位](../gauge/source.md#参数和测试)给定。$e,d,\kappa>0$ 固定，格距 $\epsilon=d5^{-N}$，$g=e\sqrt\epsilon$，$\lambda=\kappa g^2$。各层先取热力学极限。$t_N$ 为加在标量作用上的物理质量平方增量。以下放宽[正裸质量极化](polarization.md#乘子求逆与物理换算)的下门槛，允许总裸质量平方为负。

## 结论

若
$$
            \liminf_N t_N\epsilon/e^2>0,\qquad
                         t_N\epsilon^2\to0,
$$
记 $\mu_N=\epsilon\sqrt{t_N}$。在每一层任意热力学聚点的动能单位真磁通协方差 $\Sigma_N$ 上有
$$
     \boxed{\quad
       \operatorname*{ess\,sup}_{p\ne0}
       \left\|
        \frac{\mu_N}{g^2}\big(P(p)-\Sigma_N(p)\big)
                  - P(p)\frac{\Pi_1(|p|^2/\mu_N^2)}
                                      {|p|^2/\mu_N^2}
       \right\|\longrightarrow0 .
      \quad}                                                       \tag{1}
$$
格点动量取第一基本胞、边中点相位，$P(p)$ 为格上无散投影，$\Pi_1(s)=(2\pi)^{-1}\int_0^1(\sqrt{1+x(1-x)s}-1)\,dx$。在[单侧真空](../current/zone.md#结论)取连续代表可用通常上确界，尤其动能单位的零动量系数 $U_N$ 满足
$$
                 1-U_N\sim\frac{e^2}{24\pi\sqrt{t_N}} .             \tag{2}
$$
以全频横向二次型的下确界代替 $U_N$ 也成立，因 $\Pi_1(s)/s$ 最大值为其零端的 $1/(24\pi)$。只有满足[刚度等式的裸质量条件](saturation.md#结论)时，本批证明也给与点荷留数的等号；本页的扩大窗口只用于磁通。

## 从两侧的闭桥比较到频率

置
$$
        a_*=(8\kappa+1)G_*,\qquad
        -a_N g^2=\nu_N
                 =\tfrac12(d_{*,N}+t_N\epsilon^2)-2\lambda r_f^2 .
$$
$d_{*,N}$ 为逐层冻结反项。由[反项 (1)](counterterm.md)，
$$
              a_*-a_N=\frac{t_N\epsilon}{2e^2}
                                            +O_{e,d,\kappa}((N+1)g^2).
                                                                    \tag{3}
$$
先在 $t_N\epsilon/e^2$ 有上界的列上工作。(3) 使 $a_N$ 在固定紧段，$a_*-a_N\ge\eta>0$。真实模长均值满足[插入下界 (1)](birth.md)，由中心的模长极限及非负质量方向的径向序。于是合并[试加闭桥 (2)](birth.md#结论)与[有限程上界 (1)](noise.md#结论)，有
$$
               \left|\Gamma_g(v)
                   -(v,K^{((a_*-a_N)g^2)}v)\right|
                         \le o(g^{-1})\|dv\|_2^2                   \tag{4}
$$
对所有紧支键表成立。

按[精确物质流响应 (1)](matter.md#有限格与极限)，$R=*d$，有
$$
        (Rv,(P-\Sigma_N)Rv)=g^2\Gamma_g(v).
$$
先对实紧支表在同一有限环面用二次导数，再取极限；径向及实面高斯上界保证二阶传递。$P-\Sigma_N$ 有界且只读横向，格上 $R$ 在平方可和表中的像在横向稠密。故 (4) 在各频点给出本质一致的二次型误差。用[自由格点 Hessian (3)–(5)](polarization.md#自由标量的格步计算)，参数取 $\mu=\sqrt{2(a_*-a_N)}\,g$，即得 (1)。这里 $\mu/\mu_N\to1$，商 $\Pi_1(s)/s$ 在紧化半轴连续，可统一更换。


若沿子列 $t_N\epsilon/e^2\to\infty$，则 (3) 给 $\nu_N/g^2\to\infty$ 而 $\nu_N\to0$。直接应用[正裸质量的全频极化](polarization.md#结论)。任意序列均可再抽入上述两种之一，(1) 遂成立。若单侧律用逐层普通质量逼近，可在固定 $N$ 处先使逼近误差任意小，以上不等式按有限支撑二次型传递。故 (2) 对两侧都成立。

## 较慢增长的必要大小

若 $t_N\ge0$ 且 $t_N\epsilon/e^2\to0$，则单侧律有
$$
                         (1-U_N)/g\longrightarrow+\infty .
$$
确实用[质量序](../current/floor.md#结论)在任意固定 $\eta e^2/\epsilon$ 的右侧比较，按 (2) 下极限至少为 $1/(24\pi\sqrt{\eta})$。再令 $\eta\downarrow0$。对任意周期聚点、全频横向下确界而言同法成立。这里只给相对 $g$ 的下界，不足以对这样的任意趋大 $t_N$ 判断 $\sqrt{t_N}(1-U_N)$ 的极限；[先去格距的系数](../convex/residue.md#结论)与之仍是不同次序。
