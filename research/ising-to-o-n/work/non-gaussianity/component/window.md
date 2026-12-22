# 半径小于分量数平方根的临界磁窗

**研究推导，待复核。** 取[全格 Gram 涨落](radial.md)的两个端点 $\beta_*,\beta_{\rm ord}$ 和其中的态。各窗均为固定实光滑紧支函数按 $R^{-5/2} f(i/R)$ 取样，$F$ 如[局部收缩](contraction.md#读数及主项)。沿用该页全部记号。令 $N\to\infty$，则
$$
 \boxed{\qquad
     1\le R=o(\sqrt N)
      \quad\Longrightarrow\quad
     \mathbb E[D(f,h) F]=L^F(f,h)+o(1).
          \qquad}                                                    \tag{1}
$$
也就是说，Gram 表的协方差与高斯极限有[投影公式 (1)](radial.md#结论)。再要求 $R\to\infty$ 时，[单窗的四点亏损及概率律之差](coefficient.md#结论)有该文给出的严格 $1/N$ 首项。这里不涉及固定 $N$ 后取格距极限。

## 只加热一行

对 $H=F$ 取[行方程 (4)](contraction.md#两层估计)，写 $L=b_0\mathcal L$，
$$
       U=A^F-(b_0/b)L^F,\qquad
       L_i U_{ij}=-a_i K_{ij}+E_{ij},\qquad
       a=(b_0/b)(\theta^F-z^F).
$$
由[局部收缩 (6)](contraction.md#一份点窗乘中心化磁窗)，对任意[许可窗](contraction.md) $v$，
$$
 \begin{aligned}
       |E(i,v)|&\le e+h_*\|v\|_1,\\
       e&=C\epsilon\{R^{-2}+\Lambda^5 N^{-4/5}+\epsilon M\},\\
       h_*&=C\rho(\|a\|_\infty+R^{-2}).
 \end{aligned}                                                       \tag{2}
$$
确实非线性项就是 $-\epsilon \theta_i^T$，取 $T=D(i,v)F^\circ$。$\frac{1-\delta}N A^F$ 付 $\epsilon^2 M$，平滑窗微分只需[原来的梯度界 (6)](second.md#梯度误差)中第二行。$|U(w,v)|\lesssim\sigma(w)\sigma(v)$ 对所有有限实窗成立。

对 $1\le A\le\sqrt N$ 用[对角测试 (1)](local.md)，再取更简单的单行积分，有
$$
 \begin{aligned}
    \|a\|_\infty&\lesssim A^{-2}+e\sqrt A+h_* A,\\
    \sup_{i,v}|U(i,v)|&\lesssim A^{-1/2}+
       A^{3/2}\|a\|_\infty+A^2(e+N^{1/4} h_*).
 \end{aligned}                                                       \tag{3}
$$
第二行上确界取许可窗。将 $U(p_t^i,v)$ 从 $0$ 积到 $A^2$，其中 $p_t^i=e^{-tL}\mathbf1_i$。终值用 $\sigma(p_{A^2}^i)\lesssim A^{-1/2}$。由 $K$ 的正性及与磁范数核的比较，
$$
          \sum_j p_t^i(j)|(Kv)_j|\lesssim
             \sigma(p_t^i)\sigma(v)\lesssim (1+t)^{-1/4} .
$$
故 $a$ 项付 $C A^{3/2}\|a\|_\infty$，余下用 (2)，得 (3)。

还需主项满足
$$
                 \sup_{i,v}|L^F(i,v)|\lesssim R^{-1/2}.               \tag{4}
$$
同一积分取 $A=R$，对[投影项的行方程](second.md#近邻的投影项)用 $|m_i^{fh}|\lesssim R^{-2}$，其余源为 $f_i K(h,v)$ 与交换项，各至多 $CR^{-5/2}$，即得。

## 以原行响应控制收缩

由 $\rho A=o(1)$，(3) 第一行可以吸收 $h_*$ 中的 $\|a\|_\infty$。先取 $A=R$，则
$$
        \|a\|_\infty\lesssim R^{-2}+e\sqrt R,\qquad
          M\lesssim R^{-1/2}+R^2 e .
$$
第二项估计用了 (3) 第二行、(4) 及 $\rho N^{1/4}\sqrt R=o(1)$。由 (2)，
$$
  R^{5/2} e\lesssim \sqrt{R/N}
       +\Lambda^5 R^{5/2} N^{-13/10}+\frac{R^2}{N}\sqrt R M .
$$
前两项趋零，最后一项可以吸收，所以
$$
               M\lesssim R^{-1/2},\qquad R^{5/2} e=o(1).
$$
再令 $A/R$ 充分慢地趋向无穷，仍使 $A\le\sqrt N$。具体只需
$$
             (A/R)^3\left[R^{5/2} e+\rho N^{1/4}\sqrt R\right]=o(1).
$$
由 (3) 依次得 $A^2\|a\|_\infty=O(1)$ 及
$\sqrt R\,\sup_{i,v}|U(i,v)|=o(1)$。对 $v$ 可取光滑窗除以固定常数，另一窗的一次范数至多 $C\sqrt R$。结合 $b_0/b\to1$ 就是 (1)。

一阶有界测试给出极限中的高斯分部积分，线性测试给出协方差收敛，两者合用即给出[单窗展开](coefficient.md#概率律的一阶项)所需的一致可积性。该页的二点替换仅需 $R\rho\to0$。上述证明在 $R$ 与 $\sqrt N$ 同阶时留下的费用是 (2) 中的 $\epsilon^2 M$。它来自原方程的线性项和三因子响应的局部收缩。当前估计将两项分别取了绝对值。
