# 低剂量下全部磁轴的条件历史矩

**研究推导，待复核。** 取[实际历史测试](history.md)的条件及记号，不要求 $K_0=0$。令 $L=\sum_i x_i$ 为删圈总量，$Y$ 为末图的全体 $N$ 轴磁场。写 $m=N+1$ 及
$$
       \Delta_{\mathbf r}
        =\mathbb E[C_{\mathbf r}\mid Y]-\mathbb E C_{\mathbf r},
         \qquad C_{(m)}=\sum_i x_i^m/(1-e^{-a x_i}).
$$
对充分小 $a>0$，在格距极限中有
$$
 \boxed{\begin{aligned}
    &\mathbb E[L^r\mid Y]-\mathbb E L^r\\
    &\quad=-\frac{r!\,\Delta_{(m)}}{N(m-1)!}
            [z^r t^m]\left(\frac{(1-zt)(1+at)}
                                       {1+(a-z)t}\right)^N
                            + O_v(a^{m+1-r}),\qquad 1\le r\le N .
 \end{aligned}}                                                     \tag{1}
$$
$\|\Delta_{(m)}\|_\infty\le C_v$，余项同样为本质上确界。特别
$$
       \mathbb E[L\mid Y]-\mathbb E L
               =\frac{a(-a)^{N-1}}{N!}\Delta_{(N+1)}
                                       + O_v(a^{N+1}).
$$
与[只给定部分磁轴](../../exceptional/moment.md)相比，本页给出全部磁场后仍有 $O_v(a^N)$ 的一次矩误差。若 $K_0=0$，[实际过程](process.md)对任意剂量已给出零误差。

## 首个不能逐项消去的次数

以 $p_j$ 表形式幂和变量，$p_1=0$。记
$$
        P_n(p)=\sum_{|\mathbf r|=n}
           \frac{\Delta_{\mathbf r}}{\prod_j m_j!}
                   \prod_i\frac{p_{r_i}}{N r_i!}
$$
按无序列表求和，$m_j$ 是重数。[历史测试 (1)](history.md#所有无迹方向都可单独选取)表明，每个 $P_n$ 在 $N$ 个和为零的实数的幂和上为零。$n\le N$ 时各项系数全为零。$n=m$ 时恰有
$$
        P_m(p)=-\frac{\Delta_{(m)}}{N(m-1)!}
                     [t^m]\exp\left(-\sum_{j=2}^m p_j t^j/j\right).
                                                                    \tag{2}
$$
事实上右端在这些幂和上为零，因为指数在该阶等于 $\det(I-tT)$ 的相应系数。两边的 $p_m$ 项相同，余下由低阶幂和的代数独立性唯一确定。条件等式可先对可数稠密的对角矩阵取公共满概率集。

## 一致的正项支配

取 $T=\operatorname{diag}(1,-1,0,\ldots)$，选固定充分小 $b>0$。虽然[历史测试](history.md)将实指数求和时先固定了 $a$，但此 $T$ 的全体系数非负。由固定阶等式及单调收敛，在每个 $a$ 的极限上都有
$$
      \mathbb E\left[
          \prod_i\left(1+\frac{2(\cosh(b x_i)-1)}
                                  {N(1-e^{-a x_i})}\right)
                              \,\biggm|\,Y\right]=M(bT)<\infty .      \tag{3}
$$
零处质量仍按历史测度的连续定义处理。右边为原始张量的指数矩，与 $a$ 无关。这立刻给出 $\Delta_{(m)}$ 的界。

对 $|z|\le a$ 展开 $e^{zL}$，对应的单圈因子是
$$
  1+\frac{(1-e^{-ax})(e^{zx}-1)}{1-e^{-ax}}
        =1+\sum_{j\ge2}\frac{p_j x^j}{N j!(1-e^{-ax})},
    \qquad p_j=N\big(z^j-(z-a)^j+(-a)^j\big).
$$
故其条件均值与无条件均值之差逐阶为 $P_n(p)$。为上控 $n\ge m+1$ 的余项，先选固定小 $a_0$，把分子的绝对系数用
$(e^{a_0 x}-1)^2$ 上控。取 $a_0$ 足够小使此式在 $x\ge0$ 上不超过 $2(\cosh(bx)-1)/N$，用二阶余项和大 $x$ 的指数比较即可。分母保留原来的 $a$。在总次数至少 $m+1$ 的项上整体再乘 $(a/a_0)^{m+1}$，由 (3) 得总余项一致 $O_v(a^{m+1})$。这些乘积在零处有质量的情形按[历史测度的互异编号展开](history.md#从系数到历史)理解，同一正项比较仍适用。

将 $p_j$ 代入 (2)，指数正是 (1) 中的有理式。对 $|z|=a$ 用 Cauchy 估计余项并逐阶微分，得 (1)。
