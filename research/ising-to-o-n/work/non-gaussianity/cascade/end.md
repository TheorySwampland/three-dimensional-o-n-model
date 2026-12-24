# 每段只比较两端，把局部对数矩降到三阶以上

**研究推导，待复核。** 在[立方体次序](cube.md)中，每个目标只在每级有固定多个较早兄弟块。因此对替换误差只要比较这些时段两端的开关协方差，一次绝对矩即够。保留真正的平均 $A_j$ 的四阶费用。由此[单盒条件 (1)](cube.md#结论)中的 $p>6$ 可降为
$$
                              \boxed{p>3.}
$$
其余假设与结论均不变。这里仍未证明所需的局部信息上界。

## 末值的一次估计

采用[逐级反射](fold.md#设置)的 $p,\theta,\kappa,\sigma,\epsilon,\eta,\rho,k,\delta$，其中参数条件改为
$$
 \begin{gathered}
       0<\kappa<\theta<1/2,\qquad
           0<\sigma<1,\qquad 0<\epsilon<1,\qquad
         \delta=3/k<(1-\sigma)(\theta-\kappa),\\
       a_*=\sigma p(1-\epsilon)-\rho>0,\qquad
                     a_*(\theta-\kappa)>(1+\kappa)\rho .
 \end{gathered}                                                       \tag{1}
$$
先让 $\sigma$ 接近一，$\theta$ 接近 $1/2$，$\epsilon,\kappa,\eta$ 充分小，再取 $k$ 充分大即可。取 $\eta$ 时同时满足[立方体的两条指数约束 (2)](cube.md#统一剂量和几何)。

记 $z=z_m,\ h=h_z,\ l=l_z\ge1$。对[逐级反射](fold.md#一份读数和末次的八点)的 $V=U_r/M_r$，用同一切片及截断 $L=(h/r)^\sigma$。给定开关和各已选格盒的确定剂量报告，记此域为 $\mathcal G$。截断成功处的条件均值一次范数至多为
$$
                        C\exp(C N_m L-c z^\delta h/r).
$$
确实按该文[式 (5)](fold.md#逐次移开较早的块)，在每张开关切片上，对报告积分直接用参考乘积概率作 Cauchy 并开根即可。一次范数中真实报告密度恰好消掉，无需另截断小密度。

相反，在任一局部截断失败的部分，一次范数至多
$$
                            C_\epsilon (N_m L^{-p})^{1-\epsilon}.
$$
这是因为原图和报告下失败概率至多 $C N_m L^{-p}$，$V$ 及开关切片的权都有任意固定高阶矩。由 (1) 第一行及 $N_m\le C(1+m)^C$，上一个指数项可并入本项。乘回 $M_r=b(R/r)^\rho$，对 $r=l,\lfloor l/2\rfloor,\ldots$ 依次求和，得
$$
       \|\mathbb E_\nu[q_j-A_{j,l}\mid\mathcal G]\|_1
          \lesssim (1+m)^C b(R/h)^\rho(l/h)^{a_*}
          \lesssim b(c_1/c_0)^{a_*} z^c                           \tag{2}
$$
其中 $c>0$，最后用 (1) 第二行。常数在 $c_1$ 充分小时一致。

## 较早的兄弟块

固定目标 $j$ 和开关 $T$。用 $\mathcal F_s$ 表[立方体时钟](cube.md#立方体时钟)的历史，$c_{T X}(s)=\operatorname{Cov}(T,X\mid\mathcal F_s)$。在第 $m$ 级取一枚较早的兄弟块 $B$，其时段记为 $[u,v]$，$A_j=A_{j,l_z}$。若 $l_z=0$，则 $A_j=q_j$。对 $s=u,v$ 都有
$$
          \mathbb E_\nu|c_{T q_j}(s)-c_{T A_j}(s)|
           \le 2 \|\mathbb E_\nu[q_j-A_j\mid\mathcal F_s,P,Q]\|_1
           \lesssim b(c_1/c_0)^{a_*} z^c .                          \tag{3}
$$
第一步只用 $T$ 为开关。第二步由[模拟确定剂量](leakage.md#用确定报告控制可预测时钟)及 (2)，因为到 $B$ 结束时的历史由该级的 $\mathcal G$ 加独立种子生成。实际时钟不读取局部截断事件。每级对每个目标只有至多 $2^{3k}-1$ 个这样的块，故 (3) 在全部较早兄弟块上可和。

对 $c_{T A_j}$ 本身，用其后验创新分解。该段漂移绝对积分的期望至多为
$$
          \frac{\tau b}{Y}\sum_{k'\in B\cap I_*}
                         \operatorname{Cov}_\nu(\overline A_j,q_{k'})
                            \lesssim \tau b z^{3-2\rho}.
$$
确实 $\lambda_{k'}c_{T k'}\le\tau b/Y$，绝对系数读数的后验协方差非负且是超鞅。$B$ 的先验最大行和界对任一固定位置都成立，$\overline A_j$ 的系数和有固定上界。

该段鞅增量记为 $M_{jB}$。按[立方体四阶费用](cube.md#立方体的四阶费用)，对某 $d>0$ 有
$$
              \sum_{j,B}\mathbb E|M_{jB}|^2
                                \lesssim \tau n b^2 z^d
$$
在每一级成立。此处求和依旧对该级的所有目标与对应较早兄弟块，$d$ 可取 $4$ 和 $3-(5/2+\theta)\rho-\eta$ 中的较小者。故该级的 $\sum_{j,B}\mathbb E |M_{jB}|$ 至多为 $C n b\sqrt\tau\, z^{d/2}$。同样可和。最后目标自己的活跃时段内用原点，按同页的单点末级费用及 Doob，最大鞅增量的一次均值总和也至多为 $C n b\sqrt\tau$，漂移仍按上式。

## 相加

所有较早兄弟块的时段无重叠，按时间拼接为直到目标自身启用的整段历史。逐段将 $c_{T q_j}$ 的变化写成 $c_{T A_j}$ 的变化和两端的 (3)，由上面各项得
$$
  \frac1{nb}\sum_{j\in I_*}
        \mathbb E_\nu\sup_{s\text{ 在 }j\text{ 活跃时段}}
                      |c_{T q_j}(s)-c_{T q_j}(0)|
          \le C(c_1/c_0)^{a_*}+C_{c_1}(\tau+\sqrt\tau).
$$
不要求在所有早期时段的内部也有最大值上界。先取 $c_1$ 小，再取固定小 $\tau$，由[收回两枚开关](corner.md#收回两枚开关)即得正下界。此处只用各时段的端点控制替换，不能从 (2) 单独推出整段替换误差的二次变差控制。
