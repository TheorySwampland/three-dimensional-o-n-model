# 固定全部投影长度后的实场增益

研究推导，待复核。沿用[同时更新所有角度](refresh.md)的图、分组 $a$ 和 $[b,B]$。设图有 $V$ 个点。取非负表 $H_i$，实单位内轴 $n$，各点同向场 $h H_i n$。写
$$
    A_t(r,h)=K_{a,t}\exp\left(h\sum_i H_i n\cdot s_i\right),
          \qquad p_t(r,h)=\log A_t(r,h).
$$
也允许对**整个图同一根** $n$ 按任意固定概率在定义 $A_t$ 时取平均，然后再取对数。$r$ 是全部分组半径的给定记录，$K_{a,t}$ 为该记录下重新按逆温度 $t$ 取所有方向的核。$A_t$ 用归一化的方向律。记
$$
   R_t(h)=\mu_t\exp\left(h\sum_i H_i n\cdot s_i\right)
             =\lambda_{a,t} A_t(r,h),\qquad
   \lambda_{a,t}^{h}(dr)=A_t(r,h)\lambda_{a,t}(dr)/R_t(h) .
$$
真实 $R_t$ 不依赖 $n$，半径表上的 $\lambda_{a,t}^{h}$ 一般依赖选择的轴或平均方式。

## 逐表比较

固定 $h_*>0$，令
$$
    c_0=\exp[-2(BD+h_*\max_i H_i)],\qquad \kappa=c_0/2 .
$$
其中 $D$ 为原图每点总边强的上界，未乘 $t$。对任意 $t\in[b,B]$、$0\le h\le h_*$，
$$
 \boxed{\qquad
    t\partial_t p_t(r,h)\ge
                   \kappa h\partial_h p_t(r,h)-\frac{h^2}2\sum_i H_i^2 .
            \qquad}                                                \tag{1}
$$
由此，$b\le\beta\le\theta\le B$，$h'=h(\theta/\beta)^\kappa\le h_*$ 时，
$$
   \boxed{\quad
      p_\theta(r,h)\ge p_\beta(r,h')
                      -\frac{(h')^2}2\log(\theta/\beta)\sum_i H_i^2 .
         \quad}                                                    \tag{2}
$$
这里 $r$ 逐点固定，真实变温还要改变 $\lambda_{a,t}$。误差按体积计是二次场，本页不把这两种改变合并成无条件的热单调性。

先固定 $n$。在每张方向图中，局部场强度是 $h d_i$，其中 $d_i=H_i r_i^\alpha |P_\alpha n|$，$P_\alpha$ 是该组内轴投影。把场连到一个共同顶点，令 $m_i$ 为此方向图在该场下、沿该轴的一点均值。对 $i$ 的**全部**入射边作一次对数强度导数，由[端点增益](refresh.md#统一的端点增益)至少为 $c_0 m_i$。其中 $i$ 通到共同顶点的一条场边贡献
$h d_i\operatorname{Var}(X_i)\le h d_i$，因为 $X_i$ 是单位方向的一根坐标。其余普通边的放大给出非负项。于是
$$
                        t\partial_t m_i\ge c_0 m_i-h d_i.
$$
乘 $d_i$、逐点逐组求和、把场从零积至 $h$。用 $\sum_\alpha d_i^2\le H_i^2$ 得
$$
         t\partial_t p_t(r,h)\ge c_0 p_t(r,h)-\tfrac12 h^2\sum_i H_i^2 .
$$
在固定 $n,r$ 时各组的 $\log$ 配分增量关于 $h^2$ 凹，故 $2p_t\ge h\partial_h p_t$。圆周可用[两荷源的 Lee–Yang 乘积](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)，Ising 用普通铁磁 Lee–Yang 乘积。这样得到 (1)。在对 $n$ 取平均的版本中，先把 (1) 乘回 $A_t$ 再作平均即可，不需要对轴平均所得的配分另证 Lee–Yang 性。最后在 $[\beta,\theta]$ 上用场 $h(\theta/t)^\kappa$，沿 $\log t$ 积分得 (2)。

## 真实记录的差额

令 $g_{a,t}=K_{a,t} U$，只用普通边权。则
$$
 \boxed{\quad
      t\partial_t\log R_t(h)
         \ge \kappa h\partial_h\log R_t(h)-\tfrac12 h^2\sum_i H_i^2
                  +t(\lambda_{a,t}^{h}-\lambda_{a,t})g_{a,t}.
         \quad}                                                     \tag{3}
$$
因半径表的真实对数密度导数恰为 $g_{a,t}-\mu_t U$。对两温度有
$$
 \begin{aligned}
  \log R_\theta(h)-\log R_\beta(h')
    &\ge -\tfrac12(h')^2\log(\theta/\beta)\sum_i H_i^2
                         +\log\lambda_{a,\beta}^{h'}e^{S},\\
      S&=\log(d\lambda_{a,\theta}/d\lambda_{a,\beta}).
 \end{aligned}                                                       \tag{4}
$$
这是把 (2) 指数化后按 $\lambda_{a,\theta}$ 积分得到。右端最后一项也就是
$$
       \log\lambda_{a,\beta}
                     \!\left[R_\beta(h')^{-1} A_\beta(r,h')e^S\right].
$$
保留指数平均很重要，因为对数密度本身的期望可包含与同面场无关的体积项。

例如在周期立方盒，$H_i=1$，取 $\beta$ 有序，$\theta>\beta$ 的 $m_*(\theta)=0$。令 $\Gamma$ 为 (4) 最后一项，则
$$
       \limsup_{h\downarrow0}\limsup_{V\to\infty}
                   \frac{\Gamma}{V h}\le
                               -(\theta/\beta)^\kappa m_*(\beta).
$$
若只是 $\beta\in\mathcal D_N$ 而 $\theta\notin\mathcal D_N$，则由[弱场增压下界](../disorder/average.md)及 $\theta$ 处的有限行和上界，有
$$
              \limsup_{V\to\infty}\Gamma/V\le -c h^{16/11}
$$
于一切充分小正场。两个估计都适用于每个分组和每种共同方向平均，且不要求发散集为区间。
