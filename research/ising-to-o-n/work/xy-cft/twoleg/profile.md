# 坏纪录迫使每个高荷在临界费用附近出现夹角损失

**原格推导，待复核。** 取三维最近邻自由 XY 在 $\beta_\chi$、W、H。用[双腿插入](insert.md)和[夹角估计](angle.md)。只在假定 $\Lambda_L$ 无界时构造下列轮廓。它们是同一格距、同一镜距上的子列极限。这里不要求任一阶具有联合主幂。

## 同一张表上的轮廓

记 $N_j(h,t)$ 如[宽度比较](width.md#两团的后果)，
$$
                R_j(h,t)=a_hN_{j-1}(h,t)/N_j(h,t).
$$
若 $\Lambda_L$ 无界，固定任意充分大的 $L$，可取
$$
 M=\Lambda_L(s)=\Lambda_{\le s}\longrightarrow\infty,\qquad
 h/s\to0,\quad\log_M(s/h)\to0 .
$$
对 $0<\alpha<1/8$，置 $t_\alpha=\lfloor s M^{-\alpha}\rfloor$。沿同一列同时有
$$
 \begin{aligned}
 f_j(\alpha)&=\lim -\log_M\left(N_j(h,t_\alpha)/a_h^j\right),
            \qquad f_0=0,\\
 \mu_j(\alpha)&=\lim\log_M R_j(h,t_\alpha)
                              = f_j(\alpha)-f_{j-1}(\alpha) .
 \end{aligned}                                                      \tag{1}
$$
每个固定 $j$ 的收敛在 $\alpha$ 的紧子区间上一致。$f_j$ 不减且 Lipschitz，$f_j(0)=0$ 用连续延拓。令 $p_j$ 为[先取磁极限的主幂](../multiplication/exponent.md)，$\lambda_j$ 为[硬角谐波一致指数](../smoothing/ladder.md)。则
$$
 \begin{aligned}
   &0\le\mu_j\le\mu_{j+1},\qquad
                  \mu_j(\alpha)\ge(\lambda_j/j-\Delta)\alpha,\\
   &(\lambda_j-j\Delta)\alpha\le f_j(\alpha)
                    \le (p_j-j\Delta)\alpha .
 \end{aligned}                                                      \tag{2}
$$
下面的**接触结论只用左侧下界**，右侧上界单列以供与磁极限比较。

取任意 $j\ge1$ 和 $0<\beta<\alpha<1/8$，满足
$$
 \begin{aligned}
      \mu_j(\alpha)+\mu_j(\beta)&<1-5\alpha ,\\
      \mu_{j+1}(\alpha)+\mu_{j+2}(\alpha)
                              &>1+6(2-q)\alpha,\qquad q=2\Delta .
 \end{aligned}                                                      \tag{3}
$$
则
$$
 \boxed{\qquad
    \min_{\beta\le t\le\alpha}\big(\mu_{j+1}(t)-\mu_j(t)\big)=0 .
 \qquad}                                                            \tag{4}
$$
因此若 (3) 在一个区间的两个端点成立，阶 $j$ 的增量和下一阶的增量必在其中某个宽度相等。这里只说对数主阶的相等。

## 先确定清单，再调镜距

由[纪录上界](../fractal/series.md#小盒接触及两阶接线)，$M$ 至多为 $\log(2+s)$ 的某个固定次幂。先在一个有限清单上操作。取有限多个 $j$、有理数 $\alpha,\beta$，及有理 $b$ 满足
$$
                   0<\beta\le\alpha<1/8,\qquad b>6\alpha .
$$
用 $K=\lceil M^b\rceil$ 作为插入参数，$r=\lfloor s/K\rfloor$。对清单中任意一对宽度，选 $\eta_0<1/6$ 稍大于 $\alpha/b$、$\tau_0>0$ 稍小于 $\beta/b$。所需的[镜距界 (1)](height.md#选择镜距)可在
$$
                        s M^{-\omega}\le h\le s M^{-\omega/2}
$$
同时取得，$\omega>0$ 小于清单中全部宽度指数 $\beta$。具体将该引理的二进表取到 $sM^{-\omega}$，只从 $\omega\log_2 M/2+1$ 至 $\omega\log_2 M-1$ 的整数段选取区间起点。此段长度仍是 $\log M$ 的固定正倍。每张表的全部非负增量之和为 $O(\log M)$，故原来的不交区间论证不变。第二式所需起始半径及任意大幂分别按各清单取。这样所有常数只依赖有限清单和 $\omega$。

清单内固定 $j,\alpha,\beta,b$，当两宽度上的 $\rho_j\ge1/2$ 时，[插入 (1)](insert.md#数据和结论)对上述 $K$ 成立。用其证明中的留盒界，误差与两范数之积相比只付 $C(Ls/h)^{-2\gamma}$，故 $L$ 只须固定到几何所需下限，再取 $M$ 大即可。取递增有限清单遍历全部这样的有理参数和正整数 $j$，同时让 $\omega\downarrow0$、插入损失中的 $\epsilon\downarrow0$。每份清单处理时取纪录 $M$ 大到所有留盒误差小于 $1/4$，公式中固定常数均至多为 $M^{o(1)}$。严格说，在第 $n$ 份清单中要求这些常数至多 $M^{1/n}$，选定 $\omega,\epsilon$ 后总能做到。由于 $b$ 在这一步固定，$s\ge2K$ 也可同时要求。

现在按[逐腿换宽 (2)–(4)](width.md#两团的后果)，对每个固定 $j$，式 (1) 中 $f_j$ 所用的量有界，且在紧子区间中两点的差的绝对值至多
$$
                   C_j|\alpha-\beta|+C_j/\log M .
$$
这是逐个二进倍率使用宽度可比性，不减方向用覆盖任意宽度比的 (3)。对有理数提取子列并延拓，再用有限网格即得 (1)，而且 $0\le f_j(\alpha)\le C_j\alpha$。由[相邻阶约束 (3)](angle.md#两项无条件的形状约束)及 $\mu_1=0$ 得 (2) 的前面各项。其末项用[原格单端下界](../multiplication/lower.md) $N_j(h,t)/a_t^j\gtrsim_{\epsilon}(t/h)^{p_j+\epsilon}$ 和 $a_t/a_h=(h/t)^{\Delta+o(1)}$，再令 $\epsilon\downarrow0$。

## 排除整段严格间隙

先设 $\alpha,\beta$ 有理。在 (3) 下可把有理 $b>6\alpha$ 取到使第二式右侧改成 $1+(2-q)b$ 后仍严格。若无穷多次有 $\rho_j(t_\alpha,t_\beta)\ge1/2$，在这些纪录上把[插入 (1)](insert.md#数据和结论)除以 $M$。第一项的 $M$ 对数上极限至多
$$
        2\alpha+3\beta+\mu_j(\alpha)+\mu_j(\beta)-1<0 .
$$
第二项中的 $\Lambda_L(r)\le M$，$g_h/g_r=M^{-qb+o(1)}$。这一项的对数上极限至多
$$
           1+(2-q)b-\mu_{j+1}(\alpha)-\mu_{j+2}(\alpha)<0 .
$$
两项都消失，矛盾。故大纪录上 $\rho_j<1/2$。

如果 $[\beta,\alpha]$ 上 $\mu_{j+1}-\mu_j$ 始终严格为正，由紧性有固定正下界。在此段从 $\alpha$ 向 $\beta$ 取足够细的固定有限分割，$\mu_j$ 的逐步变化小于该正下界的一半。由[累积夹角 (2)](angle.md#夹角)，$\rho_j\to1$，又矛盾。端点非有理时，若间隙严格，选靠内的有理端点保持两项严格即得同样矛盾。$\beta=\alpha$ 的有理情形则两式 (3) 本身不可能同时成立。

在有理端点上还可把分割加密到每步宽度比至多二，总步数 $O(\log M)$。由[宽度 (2)](width.md#两团的后果)控制相邻步的 $R_{j+1}$ 比值，再用 $\rho_j<1/2$ 和累积夹角，至少有一个整数宽度 $t\in[t_\alpha,t_\beta]$ 满足
$$
                     \frac{R_{j+1}(h,t)}{R_j(h,t)}
                                  \le C_j\log M.                   \tag{5}
$$
这次是未取对数的原格结论。

## 每个大阶都要遇到接触

设 $d_j=\lambda_j/j-\Delta$。取 $j$ 足够大，$a_j=1/d_j<1/100$。由 (2)，$\mu_j(a_j)\ge1$ 且 $\mu_j(0)=0$。取 $\alpha_j$ 为在 $[0,a_j]$ 首次到达 $1/2+4a_j$ 的宽度指数，$\beta_j$ 为其前最后一次达到 $1/2-10a_j$ 的宽度指数。连续性保证这些选择，且
$$
        1/2-10a_j\le \mu_j(t)\le 1/2+4a_j
                                  \quad(\beta_j\le t\le\alpha_j).
$$
两端有 (3)，因 $q>1$ 而 $8>6(2-q)$。因此存在 $t_j\in[\beta_j,\alpha_j]$ 使
$$
      \mu_j(t_j)=\mu_{j+1}(t_j)=1/2+O(a_j),\qquad t_j\to0 .
$$
在这段中过去和未来两个阈值有同样次序的每次穿越，也有同样结论。取充分近的有理端点还能同时得到 (5)，将上下两界放宽 $a_j$ 即可。

特别，若只对**一个**满足 $d_j>100$ 的固定阶证明
$$
           R_{j+1}(h,t)/R_j(h,t)\ \gtrsim\ (h/t)^\delta
$$
于联合大尺度、某个固定 $\delta>0$ 下成立，则 $\Lambda_L$ 已有一致界。无需 $j-1$ 或 $j+1$ 的主幂存在。由 (5)，甚至把右侧换成增长严格快于 $\log(h/t)$ 的函数也够，因为固定 $j$ 后上述区间满足 $\beta_j>0$。本页尚未证明这种单阶增长，也没有在所有阶同时接触时排除角度损失。
