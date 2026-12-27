# 真实热响应在同一壳上的共同项和方向差

研究推导，待复核。三维最近邻单位球面，固定有限 $N\ge2$，$0\le h\le1$ 为齐次场，逆温在正紧集。沿用[半空间预测到两腿](crossing.md)的 $G,a_r$，写 $X_r=r^3a_r$。令 $E_e=s_i\cdot s_j$，取
$$
 \begin{aligned}
     b_e(x,y)&=\partial_{J_e}\langle s_x\cdot s_y\rangle
                     =\operatorname{Cov}(s_x\cdot s_y,E_e),\\
     u_z(x,y)&=\tfrac14\sum_{e\subset z+[0,1]^3} b_e(x,y),\\
     b^0_e(x,y)&=b_e(x,y)-
                 \tfrac1{12}\sum_{z:\ e\subset z+[0,1]^3}u_z(x,y).
 \end{aligned}
$$
这是局部改一条真键的导数。以 $r\le R$ 为 $x,y$ 到该键的两个最大范数距离各加一，$d=1+|x-y|_\infty$。

## 保留平方和的逐点估计

在 $d\ge\gamma r$ 时，有
$$
 \boxed{\begin{aligned}
         |b^0_e(x,y)|&\le C_\gamma\sqrt{a_r a_R}\, r^{-5/2},\\
         |b_e(x,y)|&\le C_\gamma\sqrt{a_r a_R}\, B(r),
                         \qquad B(r)\lesssim r^{-13/24}.
 \end{aligned}}                                                     \tag{1}
$$
$B$ 可取逐二进区间常值，独立于点、方向及 $\gamma$。同一份 $B$ 满足
$$
  \sum_{s=1,2,4,\ldots} s^3 B(s)^2
      \lesssim
        \begin{cases}
          1+p_{\beta\beta}(\beta,h)&h>0,\\
          1+H_0(\beta)&h=0 .
        \end{cases}                                                \tag{2}
$$
$H_0$ 是[零场立方能量的方差上确界](../pressure/remainder.md#结论)，零场允许右边无穷。特别对几乎每个零场温度，(1) 中真键的尺度因子是 $o(r^{-3/2})$。同尺度时两根腿之外保留的是本格上实际能量的衰减，不需要 $\beta=\beta_*$ 时比热有界。

确实，取[真键去标量后的读数](../pressure/trace.md#结论) $D_e$。整面反射给预测的二范数平方，即原读数与镜像的期望。镜像仍是同类读数。[方向差及混合误差](../pressure/gradient.md#有号键表)给 $D_e$ 的预测至多 $C t^{-5/2}$，$E_e^\circ$ 的预测至多 $C t^{-13/24}$。用[全位置 (1) 和保留真实值 (5)](crossing.md)给出 (1)，$B$ 取有限多类 $E_e^\circ$ 的 $B_D$ 最大值，$\sigma=3$，在每个二进区间内取上确界。$r$ 有界时，对远磁腿单独反射给 $O(\sqrt{a_R})$，因此可调常数。用 $r,R$ 的固定倍数或加减固定步时，$a$ 至多改变固定倍数，由 $X$ 不减及[盒和比较](rectangle.md#可分离时)即可。

为证 (2)，对 $E_e^\circ$ 写成 $D_e$ 和四个 $U^\circ$ 的组合。$D_e$ 的幂已经足够。对 $U^\circ$ 的镜像协方差用最大格轴在中间再反射，得到
$$
      \Pi_{U^\circ}(t)^2\le C\operatorname{Cov}
              (U_0,U_{\lfloor c t\rfloor e_1})\qquad (t\ge C).
$$
此处整数面取整损失由轴向谱不增吸收。正场应用[可和谱密度的轴向估计](../../../ising-to-o-n/work/phase-diagram/shell.md#可和谱密度的轴向估计)，得到右边乘 $t^3$ 后的二进和至多为比热的常数倍。零场若 $H_0<\infty$，按[有界标量谱](../pressure/trace.md#虚键上直接保留角矩本身)有谱密度至多 $4 H_0$，同一结论也可直接得到。说明一个不依赖绝对可和性的写法。在固定横动量 $p$，沿第一轴转移的正谱测度记为 $\nu_p$，从正时间第一层开始记。具体地，正时间第一层测度的横动量边缘有密度，因它是整个有界谱密度 $S$ 的时间一次 Fourier 系数。分解后 $C_n(p)=\int e^{-(n-1)E}d\nu_p$ 逐个 $n\ge1$ 成立。$S$ 随每个坐标的绝对值本质不增。事实上把时间 Fourier 系数乘 $z^{|n|}$，$0<z<1$，按宽一核直接求和，令 $z\uparrow1$ 取几乎处处极限。每个轴都可作同一操作。

对充分大的二进 $s$，设 $q=1/s$，取谱层 $I_q=\{q/2\le1-e^{-E}\le q\}$。按[低谱层的核差](../pressure/plaquette.md#从频带回到格点)，当 $q\le k_1\le2q$ 时第一坐标加倍造成的谱下降至少为 $c s\nu_p(I_q)$，其它谱层非负。令
$$
         A(q)=\operatorname{avg}_{[-C_1 q,C_1 q]^3} S,
$$
其中 $C_1$ 充分大且固定。逐坐标单调给 $A(q)\ge A(2q)$。在共同参数 $k\in[-C_1 q,C_1 q]^3$ 中，$S(k)-S(2k)$ 至少为只将第一坐标加倍的下降量。对上述 $k_1$ 区间积分，长度为 $q$。故
$$
       s^3\int \nu_p\{q/2\le1-e^{-E}\le q\}\,dp
                     \lesssim A(q)-A(2q).
$$
谱锥使左边不漏掉 $|p|>C_1 q$ 的质量。有限个大 $q$ 档可按总质量处理。望远镜得 $\int_{E\le1} E^{-3}\,d\nu\lesssim1+H_0$，零能原子因锥及有界谱密度不存在。按 $\sum_s s^3 e^{-csE}\lesssim E^{-3}$ 得所需轴向和。该论证同样适用于正场，且只用标量谱上界。最后从 $\Pi_D$ 到 $B$ 时，二进上界的平方乘 $s^3$ 后仅卷积可和的因子 $2^{-(2\sigma-3)j}$。这证明 (2)。

## 在磁腿之间求绝对值和

对所有 $r\le C d$ 的真键，有
$$
 \boxed{\quad
     \sum_{r\le C d}|b_e(x,y)|
       \lesssim_C \sqrt{a_d}\sum_{s\le C'd}
                                   \sqrt{X_s}\,s^{3/2}B(s)
       \lesssim_C a_d d^{59/24}.
       \quad}                                                       \tag{3}
$$
和式中的 $s$ 仍为二幂。第一步按近端点的距离分壳，该壳有 $O(s^3)$ 枚键，远端点距离与 $d$ 可比。第二步用 $X_s\lesssim_C X_d$ 及 $3/2-13/24=23/24$。

在 (2) 右端有限的固定点，若一列距离 $d\to\infty$ 满足
$$
               X_s\le C_*(s/d)^\delta X_d
                    \qquad(1\le s\le d),\qquad\delta>0 ,
$$
则 (3) 末项改进为 $o(a_d d^{3/2})$。确实先固定末端的有限个二进档，这些档的 $s^{3/2} B(s)$ 趋于零。再用相对增长界求较小尺度的几何尾和即可。两项都包括磁点附近所有键；尚未估计 $r/d$ 无界的真键总和。这些都是绝对值上界，没有给出开启有序相所需的有号下界。
