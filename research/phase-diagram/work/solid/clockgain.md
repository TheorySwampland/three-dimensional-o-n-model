# 给定整张时钟后，真实净流的条件协方差平方由同一键的调温支付

研究推导，待复核。续[按时钟选边](clockmark.md)。下文改为一次只标记一条给定键，并保留很短角时间处的标记率。其增长足以支付条件净数的整个方差，因而得出不带时钟损失的逐键二次型比较。图可不齐次，常数与图大小及测试方向无关。

## 结论

有限无自环图，普通零场 XY，$a\le J_e\le B$，$a>0$。记 $I$ 为真空整数净流，$u_e=\exp(-\tau_e/2)$ 为与之联合的[桥时钟](holonomy.md#完整半径)，给定全图时钟 $u$ 的条件期望及方差分别写作 $\mathbb E_u,\operatorname{Var}_u$。取实边表 $w$，记 $W=w\cdot I$、$S=\operatorname{Var}(W)$。另取任意实相位 $A$，写 $X=e^{\mathrm i A\cdot I}$、$D_J=\mathbb E X>0$。复数方差用去均值后的模方。置
$$
                 L(t)=1+\frac{1+\log_+(1/t)}{t}.
$$
则对每条真键 $e$，
$$
 \boxed{\begin{aligned}
     \mathbb E\!\left[L(\tau_e)\operatorname{Var}_u
                     (\mathbb E_u[X\mid I_e])\right]
                              &\le C(-\partial_{J_e}D_J),\\
     \mathbb E\!\left[L(\tau_e)\operatorname{Var}_u
                     (\mathbb E_u[W\mid I_e])\right]
                              &\le C\partial_{J_e}S,\\
     \mathbb E\!\left[(1+\log_+(1/\tau_e))
                      |\operatorname{Cov}_u(W,I_e)|^2\right]
                              &\le C\partial_{J_e} S.
 \end{aligned}}                                                     \tag{1}
$$
$C$ 只依赖 $a,B$。末行也可换 $W$ 为 $X$，右侧用第一行的导数。特别令 $\mathcal C_u=\mathbb E_u II^{\mathsf T}$，$\mathcal C_J=\mathbb E II^{\mathsf T}$。对任意确定非负对角矩阵 $P$，
$$
          \mathbb E\,\mathcal C_u P\mathcal C_u
                       \preceq C\sum_e P_{ee}\partial_{J_e}\mathcal C_J.
                                                                    \tag{2}
$$
两个 $\mathcal C_u$ 用**同一份**时钟。此处没有把左侧换成平均后的矩阵乘积。

## 很短角时间的先验分离

固定 $J\in[a,B]$，$0<\delta\le\delta_0$ 充分小。取单边先验 $\rho_J$，令
$$
           R(u)=\frac{d\rho_J}{d\rho_{J-\delta}}(u),\qquad
              q_\delta(u)=1-e^{-C_0\delta}/R(u)
$$
其中 $C_0$ 取[公共部分 (4)](clockmark.md#单边先验的公共部分)所需常数再加一。这个标记率满足
$$
     q_\delta(u)\ge c\min(1,\delta L(-2\log u)).                     \tag{3}
$$
先看 $u=e^{-s}$，$s>0$ 很小。按[先验的定量分离](../xy/clockpower.md#两个温度之间的定量分离)，$R$ 不减。写 $a_n=I_n(J-\delta)/I_0(J-\delta)$，
$d\rho_n(v)=v^{n^2}d\rho_{J-\delta}(v)/a_n$。对所有充分大的整数 $n$，
$$
     \int (R-1)\,d\rho_n\ge c n\delta,\qquad
     \int(R-1)_+\,d\rho_{2n}\le C n\delta e^{C n\delta}.
$$
首项来自 $\partial_J\log(I_n/I_0)=n/J+O(1)$。次项只需再用 $(1-R)_+\le C\delta$，由公共部分的密度界得到。取
$$
                       n=\left\lfloor\frac{\log(1/s)}{10s}\right\rfloor .
$$
则
$$
 \int_{v>e^{-s}}(R-1)_+d\rho_n(v)
       \le e^{3n^2s}\frac{a_{2n}}{a_n}\, C n\delta e^{C n\delta}
                                        =o(n\delta).
$$
事实上由 Bessel 级数 $a_{2n}/a_n\le (C/n)^n$，且 $3ns\le(3/10)\log(1/s)$，故余项对 $\delta$ 一致。余下区间 $R(v)\le R(e^{-s})$，给出 $R(e^{-s})\ge1+c n\delta$。这就得到 (3) 的短时间部分。其余时间只须 $q_\delta\ge1-e^{-\delta}$。

## 一条真实键的增加信息

固定全体 $u$。记 $D_u=\mathbb E_u X$，$D_{u,-e}$ 为删去 $e$ 的条件图相位比。给定 $I_e$ 后，余图为指定散度的整数高斯流，故由[实偏移比较 (3)](gaussian.md#整数高斯流的实偏移)
$$
     |\mathbb E_u[X\mid I_e]|\le D_{u,-e},\qquad
     \operatorname{Var}_u(\mathbb E_u[X\mid I_e])
                     \le D_{u,-e}^2-D_u^2\le2(D_{u,-e}-D_u).          \tag{4}
$$
只标记 $e$，给定时钟后按概率 $q_\delta(u_e)$ 标记，入选时删去，其它边都保留。由[给定入选表](clockmark.md#给定入选表)中 $m=1$ 的比较，仅将该键的 $J_e$ 调成 $J_e-\delta$，得到
$$
       \mathbb E[q_\delta(u_e)(D_{u,-e}-D_u)]
                     \le D_{J-C'\delta\mathbf1_e}-D_J .             \tag{5}
$$
具体地，未选时该键先验换成 $\rho_{J_e-\delta}$，其余未动。入选时删图的相位比均值至多为原强度删图的值。入选率至多 $C\delta$，所以对 $D_{J-\delta\mathbf1_e}$ 使用[单键的随机删除](../secondaxis/thinning.md#将硬删除换成小幅降温)即可。这里其它所有耦合保持原值。

结合 (3) 至 (5) 后除以 $\delta$，令 $\delta\downarrow0$ 用 Fatou 得第一行。取 $A=t w$，对 $t^2$ 归一后令 $t\to0$。有限图各阶矩有限，给定时钟后 $(e^{\mathrm i t W}-1)/t$ 在二次均值下收敛到 $\mathrm i W$，右侧有 $-\partial_{J_e}D_J(tw)=t^2\partial_{J_e} S/2+O(t^4)$。再次用 Fatou 即得第二行。

最后 $\mu_e(u)=\mathbb E_u I_e^2\le1/\tau_e$。可在固定散度零的流上对净数 $I_e$ 加实偏移 $t$，配方后余下的整数高斯和以无偏移时最大。更直接地，对 $e$ 的热核角变量 $v$，
$$
       \left|\sum_n e^{-\tau_e n^2/2+t n+\mathrm i n v}\right|
                        \le e^{t^2/(2\tau_e)}
                                \sum_n e^{-\tau_e n^2/2+\mathrm i n v}.
$$
将两端写成圆周上周期化的实高斯密度，左侧相当于代入 $v-\mathrm i t$ 后取模即可。乘其余正热核积分再在零处比较二阶项，得所需界。因此由条件 Cauchy，
$$
      |\operatorname{Cov}_u(W,I_e)|^2
               \le \tau_e^{-1}\operatorname{Var}_u
                                    (\mathbb E_u[W\mid I_e]).
$$
这证明 (1) 第三行及 (2)。

## 厚环上的转移

取[实际绕孔试验](../secondaxis/circulation.md#两种取样)的厚环 $V_r$、绕数 $W$、闭边表 $w$、方差 $S$ 及温带内紧区间。给出全图所有时钟后，可以任意选择依赖这些时钟的实边表 $h(u)$，只须对每一份表有
$$
             h(u)\cdot n=w\cdot n\qquad(\partial n=0).
$$
定义电导
$$
          C_*(u)=\min_{h}\sum_e
                  \frac{h_e^2}{1+\log_+(1/\tau_e)} .
$$
其中最小化在上述约束下取。由
$S=\mathbb E\sum_e h_e(u)\operatorname{Cov}_u(W,I_e)$
及 (1)，齐次温度下有 $S^2\le C(\mathbb E C_*)\partial_\beta S$。另一种权取 $\mu_e(u)/L(\tau_e)$ 也成立，因为在最后一次 Cauchy 中可保留精确的 $\mu_e(u)$。与[合计表电导 (6)](../secondaxis/circulation.md#绕孔问题的一个充分条件)同样，积分倒数给温带内一致预算。该电导在每键都有正权，本页未证明它随 $r$ 趋零。
