# 局部壳和外部壳的带权差分

**原格研究推导，待复核。** C177 用 [C176](mask.md#同一个细层的参数) 的同一批选取。记 $T_{q,s}=T_q(s,b)$，$b=\log B$。下文局部坐标原点取当前这枚点，外部坐标原点则为整组点的原点。记
$$
             \mathcal J_s(\psi;x_s)=
                \sum_{h\le D}\int\psi(z)\,\tau^*_{e^s z}
                                      W_h(s)x_{h,s}\,d^3z .
$$
若 $\psi$ 只依赖 $z$，$N_s(\psi)$ 的位置按所在坐标系取。所有恒等式先在共用同一份原格平移和同一套网的读数上计算，涉及系数的最终式可按 C176 对这两种平移及真格对称平均。用横杠表示这些平均。

## 局部接触项

取 [E44](../extended/base.md#单腿的两向解) 的 $L_c=3\chi_c+z\cdot\nabla\chi_c$，$\chi_c=1$ 在半径 $c$ 内，零在 $2c$ 外。令 $\varphi_c$ 为光滑截断，在半径 $20c$ 内为一，在 $30c$ 外为零，$c$ 固定充分小。在目标点放边长介于 $8c$ 和 $12c$ 的壳，归一到 $s$ 单位，读数 $F_s^\chi$。在 $P_\chi V_q$ 置
$$
              C_{q,s}=(1-F_s^\chi)
                   \big(1-N_s(\varphi_c-L_c/3)\big)W_q(s),
$$
再逐荷线性延拓，$C_{0,s}=0$。该读数在 $O(c)$ 的定比壁上有 $O(a d^{-\varepsilon/20})$ 上盖。对常数的一项用 [C165](band.md#结论) 及 [C167](gauge.md#结论)，对活动项先只给点留一张小壁，再舍去壳的模界即可。$q=0$ 的约定只用于无点的模板，不对此约定作下式的递推。

对 $q>0$，在 $s+b$ 单位的稍大壁上用 $\equiv_q$ 表示相差一枚同中心的 $W_q(s+b)$ 列。在这一意义下有
$$
 \boxed{\quad
     \overline C_{q,s+b}T_{q,s}
       \equiv_q B^q\left(\overline C_{q,s}
              +\tfrac13\mathcal J_s(L_{Bc}-L_c;x_s)W_q(s)\right)
                                      +O_{m,\diamond}.
       \quad}                                                       \tag{1}
$$
右边新源项在 $x_{3,s}$ 上取值时正是[一次接触源 (1)](../extended/green.md#一步恒等式)的相反数，包括 $B^q$。这对应完整体积项中被扣的 $L_c/3$。

确实先固定纯荷输入 $f$，用 $W_q(s+b)T_{q,s}=B^q W_q(s)$。若 $F_{s+b}^\chi$ 仍取旧荷的指示，会多出一枚本层项。新输入 $T_{q,s} f$ 的每一异荷分量为 $O(a)$，由 [C168 (1)](normal.md#结论)。若直接把 $F_{s+b}^\chi$ 作用在这个分量上，会多出它的主列。精确地，对任一真实 $\chi$ 输入，
$$
 \boxed{\begin{aligned}
   \overline C_{q,s+b}T_{q,s}
        &= B^q\left(\overline C_{q,s}
              +\tfrac13\mathcal J_s(L_{Bc}-L_c;x_s)W_q(s)\right)\\
        &\hspace{15mm}-W_q(s+b)T_{q,s}^{\perp}+O_{m,\diamond}.
 \end{aligned}}                                                     \tag{2}
$$
由此即可在扣除本层列后使用 (1)。这里及下文 $\perp$ 指逐荷补块。对于 $\psi\ne\chi$，把指示由 $F_{s+b}^\chi$ 换回 $F_{s+b}^\psi$ 的差是 $(F_{s+b}^\chi-F_{s+b}^\psi)$，在 $W_q(s+b)P_\psi$ 上为 $-W_q(s+b)P_\psi+O_m(a)$。附加的任何活动因子只多付 $O(a d^{-\varepsilon/20})$。乘回异荷系数得到 (2) 的本层项。这也是在下游只取异层解的理由。

以下对旧荷的指示做运算。先把第 $s$ 层的外截断 $\varphi_c$ 改成 $\varphi_{Bc}$，只在远离中心和第 $s$ 层壳的地方改变。这份差乘 $(1-F_s^\chi)W_q(s)f$，按分离两小壁只付 $O_{m,\diamond}$。记改后的权和新一层的权为 $N_1,N_2$，即
$$
        N_1=N_s(\varphi_{Bc}-L_c/3),\qquad
        N_2=N_s(\varphi_{Bc}-L_{Bc}/3).
$$
逐样本有
$$
   (1-F_{s+b}^\chi)(1-N_2)-(1-F_s^\chi)(1-N_1)
       =(F_s^\chi-F_{s+b}^\chi)(1-N_1)
                        +(1-F_{s+b}^\chi)(N_1-N_2).
$$
第一项按 [C176 (1)](mask.md#可反复使用的估计) 消去。第二项的活动支在新壳内且避开中心，按该处 (3) 可去掉 $F_{s+b}^\chi$，再按 (2) 读成积分，得本页 (2)。

## 外部接触项

在固定的足够大半径放外壳，记零荷指示为 $F_{*,s}^0$。其半宽可在 $[10R_*,12R_*]$ 内，$R_*$ 大到全部所问固定几何在其百分之一以内。取光滑径向权 $\Lambda$ 在 $30R_*$ 内为一，$40R_*$ 外为零，$\eta$ 在 $R_*$ 内为一，$2R_*$ 外为零。对内部读数 $X$ 置
$$
        A_s(X)=P\big[(1-F_{*,s}^0)
                       (1-N_s(\Lambda-\eta))X\big] .
$$
由 [C166 (1)](outside.md#真空的外测) 及 C176 首项有 $|A_s(X)|\le C a d^{-\varepsilon/20}m(X)$，用 $R_*/100$ 单位内的小壁读。令 $\Lambda_B(z)=\Lambda(z/B)$，则
$$
 \boxed{\quad
       \overline A_s(X)-\overline A_{s+b}(X)
            =P[X\,\mathcal J_s(\Lambda_B-\Lambda;x_s)]
                                      +O_\diamond m(X).
           \quad}                                                   \tag{3}
$$
这里 $X$ 是同一份原格读数，两处均在严格内部。不对 $X$ 作归一变动。

确实在 $s+b$ 层将 $\eta(z/B)$ 换为 $\eta(z)$。所改支撑在大壳内部且避开 $X$，故乘 $1-F_{*,s+b}^0$ 后用 C166 (1)，只付 $O_\diamond m(X)$。令 $N_1=N_s(\Lambda-\eta),N_2=N_s(\Lambda_B-\eta)$，则
$$
 (1-F_{*,s}^0)(1-N_1)-(1-F_{*,s+b}^0)(1-N_2)
  =(F_{*,s+b}^0-F_{*,s}^0)(1-N_2)
                          +(1-F_{*,s}^0)(N_2-N_1).
$$
第一项按 C176 (1) 消去。第二项的权变化位于小壳外，按 C176 (4) 可删 $F_{*,s}^0$，再取出积分即得 (3)。插入若有号，需要先在它的小壁作真条件预测，不能在该预测以前对 $X$ 取绝对值。
