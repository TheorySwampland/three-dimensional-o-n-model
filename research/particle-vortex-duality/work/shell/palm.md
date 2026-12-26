# 单臂磁化控制双端簇的第一矩

**有限图推导，待复核。** 在[整路换色](colour.md)中，先取一条不换色的贯穿就能吸收余项。由此去掉指数小的加项，包括测试窗和端场的混合本身小过任意指数的情形。

## 不带加项的比较

有限铁磁 XY 图，两端任意非负纵场 $u,v$，$h=u+v$。所有读数和作用可含预定的点振幅。给定 $r_i=|Y_i|$，抽横向零场 Ising 的 FK 簇。每个簇上各读数 $U_C,V_C,H_C,F_C$ 为 $r_i$ 分别按 $u,v,h,f$ 在簇中加权求和，$f$ 为任意非负表。置
$$
     T=K_h(u,v)=\mathbb E\sum_C U_C V_C,\quad
     m_f=K_h(h,f)=\mathbb E\sum_C H_C F_C.
$$
有
$$
 \boxed{\quad
     \mathbb E\sum_C U_C V_C F_C
           \le \sqrt{1+2T}\left(1+\frac1{2T}\right)^T m_f
           \le \sqrt{e(1+2T)}\,m_f .
 \quad}                                                             \tag{1}
$$
$T=0$ 时左侧为零。尤其当 $T\ge1$，对按 $U_A V_A/T$ 抽取的一枚真实横向 FK 簇 $A$，
$$
                  \boxed{\quad
                     \mathbb E_{uv} F_A\le C m_f/\sqrt T .
                         \quad}                                    \tag{2}
$$
每个单点可分别使用，不要求归一后的端点支持有下界，也不要求图有对称性。

## 删除另一条不换色的贯穿

在任意平方振幅 $0\le q\le q^0$ 的图上取[同一张实色配对表](colour.md#一张表上的连续换色)，$q^0$ 为初始振幅平方。记
$$
       B(q)=\mathbb E_q\sum_{\gamma\in\mathscr C} F^\gamma
           =\mathbb E_q\sum_C U_C V_C F_C,\qquad
                    B_*=\sup_{0\le q\le q^0} B(q),
$$
$F^\gamma$ 为只把这条 $X$ 色贯穿换成 $Y$ 色后，包含它的开簇质量。第二个等号见[单条换色 (4)](colour.md#只换一条真正贯穿)。所有 $B(q)$ 有共同上界，由有限图和振幅读数有界即可。对 $N=|\mathscr C|$ 有精确关系
$$
 \boxed{\quad
    \mathbb E_q\left[(N-1)\sum_{\gamma\in\mathscr C}F^\gamma\right]
          =\int B\big(q-T(\eta)\big)\,d\mu^q_{uv,h}(\eta)
          \le T B_* .
 \quad}                                                             \tag{3}
$$
其中 $T(\eta)$ 是绝对时间向量，曲率 $T$ 始终指初始图。证明在左侧额外标出一条 $\eta\ne\gamma$ 的贯穿，**保留 $\eta$ 的 $X$ 色**，先按[不同开路删减](../../../ising-to-o-n/work/xy-cft/arm/distinct.md#有限图)抽去它。删去的全部时间都从第一色扣除，故按余图的原始 $Y$ 绝对值、$Y$ 边副本、补开均匀数求和，和删前一致。再把尚未指定的一条 $\gamma$ 换成 $Y$ 色时，它用的绝对时间也没有变化。因此单条换色后的所有 $Y$ 振幅和开边均完全相同，内层求和就是余图上的 $B$。最后用[两端相位单调性](../../../ising-to-o-n/work/lee/phase/rayleigh.md#标签相位与重定向)，$\mu^q_{uv,h}(1)\le T$。

## 吸收

由[激活 (5)](colour.md#只换一条真正贯穿)，任取 $0<p<1$，
$$
       \mathbb E_q\left[(1-p)^{N-1}
                              \sum_{\gamma\in\mathscr C}F^\gamma\right]
                    \le m_f(q)/\sqrt p\le m_f/\sqrt p .             \tag{4}
$$
后一比较为 Ginibre。若 $B(q)>0$，按 $\sum_\gamma F^\gamma/B(q)$ 改权，$N\ge1$。由 (3) 和 Jensen，
$$
      B(q)(1-p)^{T B_*/B(q)}
             \le \mathbb E_q\left[(1-p)^{N-1}\sum_\gamma F^\gamma\right].
$$
$B_*=0$ 时结论已成立，否则让 $B(q)\uparrow B_*$，得到
$B_*\le (1-p)^{-T}m_f/\sqrt p$。取 $p=1/(1+2T)$ 得 (1)。较粗的常数也可在 (4) 使用 $(1-p)^{N-1}\ge1-p(N-1)$ 再吸收 $p T B_*$。

迭代 (3) 同样给所有整数 $k\ge0$ 及 $t\ge0$，
$$
 \begin{aligned}
   \mathbb E_q\left[(N-1)_k\sum_\gamma F^\gamma\right]&\le T^k B_*,\\
   \mathbb E_q\left[e^{t(N-1)}\sum_\gamma F^\gamma\right]
                            &\le e^{T(e^t-1)} B_*.
 \end{aligned}
$$
这些加权矩均在同一张有编号配对表上读取。没有将 $N$ 和 $S_{uv}$ 作逐图比较。

## 全部预定探针的推论

在[无界纪录的临界柱](colour.md#无界纪录的后果)，对离两端至少 $cR$ 的任意非负概率 $f$，
$$
            \mathbb E_{uv} F_A/a_R\le C_c T^{\theta-1/2}.
$$
不再需要 $G(f,f)\lesssim a_R^2$。任意预先给定的探针族可按非负系数求和。给定抽出的贯穿及余振幅后再选探针时，仍须控制这族的总费用。
