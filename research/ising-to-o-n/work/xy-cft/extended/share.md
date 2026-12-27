# 两条实链的同一稀有环带及条件后验

**研究推导，待复核。** 取共同的[实际报告规则](../analytic/cover.md)和[长环带](glass.md)，两份真实字母律记 $p_i,\tilde p_i$。当前层 $i=0$，相应原格步为 $r,\tilde r$。允许这两次访问相距任意远，同趋于一个伸缩不动磁场 $P$，有任意额外物理荷。记 $p,\tilde p$ 为各自原格实现，$q=q_P$ 为不动律。取 $1<\rho<\infty,\ a\ge4,\ d\downarrow0,\ L=\log(e/d)$。每个固定偏移 $i$ 的[混合距离](../analytic/duality.md)有 $d_{\rho,a}(i)\le C_i d$。两端前向至少有任意预定小倍数的 $L$ 步，另加固定余量，均趋于 $P$。私有数给定真角分别在各链自身取样。

## 结论

在 $p$ 侧给任意壁读数 $X$，即使它不从报告字母得到，只须有
$$
        m_r(X)\le1,\qquad
                    \|X\|_\infty\le d^{-\rho/2+\eta},
                        \qquad 0<\eta<\rho/2 .
$$
若在某个实际极限有 $\chi\ne1$ 的[球面分量](filter.md#厚壁插入和外端梯度)非零，可沿该极限取子列。存在 $z,c>0$，对于任意预定的 $M>0$，可用一套固定的环带字母函数 $F$，起始偏移 $i_0$ 固定，取长度 $n\asymp L$，得到一份[乘积](glass.md#带任意精度的估计) $0\le\Psi\le1$。它只读从 $i_0$ 层半宽 $d^{-z}$ 以内起始的报告及同一补读，环带针对 $\chi$ 的对称轨道。此时
$$
 \boxed{\begin{aligned}
          q(\Psi)&\le d^M,\\
       p(\Psi),\,\tilde p(\Psi)&\ge d^{\rho-\eta},\\
       \sup_{|H|\le1}\left|
            p(\Psi H)-\tilde p(\Psi H)\right|
                  &\le d^c\big(p(\Psi)+\tilde p(\Psi)\big).
 \end{aligned}}                                                      \tag{1}
$$
可令 $z$ 任意小，$z,c$ 在 $M$ 以前确定。末式允许在整个起始盒上作任意共同后处理 $H$，包括所用补读历史的函数。故以 $\Psi$ 加权后，两份完整盒及共同后处理的条件概率总变差为 $O(d^c)$。以单枚独立均匀数作是否通过 $\Psi$ 的检验，可以把此句解作普通条件概率。

若第一端高度仅 $d^{-o(1)}$，同一结论中间一行还可改成同时至少 $d^\delta$，其中 $\delta>0$ 任意预定，$z,c$ 可依赖 $\delta$。没有假定这两份实际概率本身与不动概率可比。

## 配对及转移

先用[非负拆分和正底判定](dim.md#全部非磁扇区)。对至少一份非负输入，$\chi$ 在本壁的径向正底系数严格正。先沿所取极限固定正下界，再把[行精度](glass.md#带任意精度的估计)选好，使在子列上 $|l_t X|-\epsilon m_r(X)$ 有正下界，仍把这份非负输入记为 $X$。$K$ 和 $D$ 如该页，其中 $D=d_\chi$。选 $0<x<z$ 使
$$
                 2(2D+1)x<\eta/4,\qquad a\rho z<\eta/4 .
$$
还可要求 $2xL/\log b$ 小于两端所留步数。取 $n=\lceil xL/\log K\rceil$，令 $\sigma$ 足够小使 $\sigma^n\le d^M$，选定相应的 $F,m$。于是 $i_0=\log_b(S/m)$，全部所需初层盒的半宽只有 $O_{S,m}(K^n)=o(d^{-z})$。在[长环带不等式 (1)](glass.md#带任意精度的估计)中取 $(A-2D-1)x>\rho$，得到
$$
       p(\Psi)\ge c_0 d^{\rho-2\eta} K^{-2(2D+1)n}
                            \ge d^{\rho-3\eta/2}.
$$
若高度次于每个幂，则直接在首个下界将 $d^{\rho-2\eta}$ 换为 $d^{o(1)}$。在 $0<\delta<\rho$ 时取 $2(2D+1)x<\delta/4$、$a\rho z<(\rho-\delta)/4$，即得 $p(\Psi)\ge d^{\delta/2}$。更大的 $\delta$ 可从更小者推出。

令 $\mu=(p_{i_0}+\tilde p_{i_0})/2$ 局限在半宽 $\lfloor d^{-z}\rfloor$ 的起始盒，附相同私有程序。其比值 $g=(p_{i_0}-\tilde p_{i_0})/(p_{i_0}+\tilde p_{i_0})$ 只在起始盒读取。由 Hölder，
$$
 \frac{|p(\Psi H)-\tilde p(\Psi H)|}{p(\Psi)+\tilde p(\Psi)}
     \le\frac{\|g\|_{\rho,\mu}}{\mu(\Psi)^{1/\rho}}
     \le C d^{1-az}\,p(\Psi)^{-1/\rho}.
$$
两种参数选择都给固定正幂，取 $H=1$ 也得两概率之比接近一。第一行由[真磁不动律 (2)](optic.md#结论)。以上论证在交换 $p,\tilde p$ 后逐字成立。共同观测仅含报告及共同私有程序，没有比较两条链的未观测原角后验。
