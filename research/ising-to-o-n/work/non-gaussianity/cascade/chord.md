# 在振幅盒里保留一个递增函数，终局是一条有序的弦

**研究推导，待复核。** 用[按线性方差分配精度](../discovery/budget.md)的对角阵，再扣去一份固定方向的秩一阵。与[带白噪声的直线](secant.md#有限图上保留一个带噪声的磁窗)相比，这里直接以振幅为未知量，允许非线性的保留目标，方向非负。额外的两点是相对响应按一次响应作权的方差公式，以及终局沿弦所加负二次项的精确积分。结论对每张有限图成立，没有证明这些弦在尺度极限中仍有连续密度。

## 设置和结论

令 $x\in[0,1]^m$，先验关于 Lebesgue 测度的密度为
$$
             p(x)=g(x)\prod_i x_i^{\alpha_i-1}(1-x_i)^{\beta_i-1},
             \qquad 0<\alpha_i,\beta_i\le1 .
$$
$g$ 在闭盒连续且严格正，$p$ 在开盒满足 FKG 格条件。取确定 $a_i>0$，置 $H=a\cdot x$。对连续函数 $P=P(x)$ 要求存在常数 $0<l\le L$，使得 $P-lH,\ LH-P$ 都逐坐标递增。这里递增允许取等。常数只需在每份有限问题中存在。

存在一份连续时间观测，给定截至 $t$ 的历史用帽号或下标 $t$ 表示条件矩。记
$$
         v_i=\operatorname{Cov}_t(P,x_i),\qquad
         V=a\cdot v,\qquad c_i^B=\operatorname{Cov}_t(B,x_i).
$$
$B$ 是原图上的平方可积读数，可以依赖未报告的其它原图变量。任何有限时间，后验仍满足格条件，$v_i>0$。整个过程中
$$
 \boxed{\begin{aligned}
    \widehat P_t&=\mathbb E P,\qquad v_i\ \text{是非负鞅},\\
    \frac{d[\widehat B]_t}{dt}
      &=\sum_i a_i v_i
          \left(\frac{c_i^B}{v_i}
                  -\frac{\operatorname{Cov}_t(B,H)}{V}\right)^2
                 \le \frac1l\operatorname{Var}_t B .
 \end{aligned}}                                                       \tag{1}
$$
这里 $[\widehat B]$ 是连续鞅的二次变差。特别在 $P=H$ 时，只用一次响应 $a_i v_i$ 作权，右边是相对响应的加权离差平方和。

无限时终局几乎必有 $V_\infty>0$。取 $d=v_\infty/V_\infty$，故 $d\ge0,\ a\cdot d=1$。则 $x$ 的终局条件律在一条与 $d$ 平行的直线上，取该线任一内点 $z$，写 $x=z+rd$。给定历史后，全开弦上的密度为
$$
 \boxed{\qquad
      \mathrm{const}\cdot p(z+rd)
                  \exp\{h r-\tfrac12\xi r^2\},\qquad
      \xi=\int_0^\infty\sum_i
               \frac{a_i}{v_i(t)}
               \left(d_i-\frac{v_i(t)}{V(t)}\right)^2\,dt<\infty .
          \qquad}                                                    \tag{2}
$$
$h$ 为有限实数，方向和积分都可依赖历史。终局任取两份条件独立样本 $x,x'$，它们几乎必逐坐标可比，且 $x-x'=d(H-H')$。

## 对角精度减去固定方向

令
$$
    K=\operatorname{diag}(a_i/v_i)-aa^{\mathsf T}/V,\qquad
       dD_t=K_t^{1/2} x\,dt+dW_t
$$
其中 $W$ 是独立标准布朗运动。因 $K$ 是对角阵在相应内积下去掉方向 $v$，有 $K\succeq0$ 且 $K v=0$。在任一有界参数区间按高斯似然，
$$
 \begin{aligned}
    U_t&=\int_0^t K_s^{1/2}dD_s,\qquad
    R_t=\int_0^t K_s\,ds
         =\operatorname{diag}(r_i(t))-b(t)aa^{\mathsf T},\\
    r_i(t)&=\int_0^t a_i/v_i(s)\,ds,\qquad
            b(t)=\int_0^t 1/V(s)\,ds,\\
    p_t(x)&\propto p(x)
        \exp\{U_t\cdot x-\tfrac12\sum_i r_i(t)x_i^2
                                       +\tfrac12 b(t) H^2\}.
 \end{aligned}                                                        \tag{3}
$$
后验满足格条件，因为逐点因子不改变格条件，$H^2$ 的异点混合导数为正。因此
$$
      v_i\ge l\operatorname{Cov}_t(H,x_i)
             \ge l a_i\operatorname{Var}_t x_i>0,\qquad
          V\ge L^{-1}\operatorname{Var}_t P.
$$
将 (3) 代入系数即可局部解方程。确实在参数紧集内 $v_i$ 有严格正下界，且依赖光滑。$K$ 只有一个零特征值，其余特征值有正下界，故平方根也局部光滑。可止于逐个扩大的紧集，在此以前使用有界系数的似然。

创新表示给 $\widehat B$ 的扩散系数 $(c^B)^{\mathsf T}K^{1/2}$。于是 $\widehat P$ 恒定，$v_i=\widehat{(P-\mathbb E P)x_i}$ 是鞅，且 (1) 的等号成立。对不等号，令 $C=\operatorname{Cov}_t x$，由 $C_{ij}\ge0$，
$$
  C\preceq\operatorname{diag}((C a)_i/a_i)
    \preceq l^{-1}\operatorname{diag}(v_i/a_i).
$$
第一步的二次型差是 $\tfrac12\sum_{ij}C_{ij}a_i a_j(y_i/a_i-y_j/a_j)^2$。对 $B$ 与线性量的后验协方差用 Cauchy 和这份上界作对偶即得。

## 不会在有限时间发散

设局部解停于可能的最大寿命 $\sigma$。取局部化的停时列趋于 $\sigma$，条件矩均由有界鞅收敛，极限是截至 $\sigma$ 前全部历史的条件矩。这里对 $P,P^2$ 等有界读数使用。先验有密度，且 $P$ 在每个坐标上严格递增，故 $\Pr(P=\mathbb E P)=0$。若终端条件方差为零，则该事件上 $P=\mathbb E P$ 几乎必然，故终端条件方差几乎必为正。于是 $V$ 沿任何这样的路径在终点附近有正下界，由连续性在此前紧段也有正下界。

在 $\sigma<\infty$ 的事件上 $b(t)$ 有界。若某 $r_i(t)\to\infty$，由 (3) 及观测定义，
$$
     U_i(t)=r_i(t)x_i-b(t)a_i H+M_i(t),\qquad
                     [M_i]_t=r_i(t)-b(t)a_i^2 ,
$$
右侧 $x,H$ 为真实样本，$M_i$ 在包含真实样本的滤过下是连续局部鞅。鞅大数律给 $U_i(t)/r_i(t)\to x_i\in(0,1)$。由 (3)，此时后验相对独立逐点律
$$
       \prod_j\mathrm{const}_j\,
              s_j^{\alpha_j-1}(1-s_j)^{\beta_j-1}
                     \exp\{U_j(t)s_j-r_j(t)s_j^2/2\}\,ds_j
$$
的密度比双向有界，常数可依赖路径。独立律在第 $i$ 个坐标的方差至少为 $c/r_i(t)$。事实上以 $U_i/r_i$ 为中心，距离分别在一至两个高斯尺度的左右两个区间各有固定正质量。中心离端点有正距离，区间外接近端点的可积奇性乘指数小量，不影响该下界。由方差的最小二乘表述，后验方差也有相同量级下界。故在终点附近 $r_i'=a_i/v_i\le C r_i$，与有限时发散冲突。

既然所有 $r_i$ 有界，$M_i$ 也有有限极限，从而 $U$ 有界，局部解可以延拓。这排除了 $\sigma<\infty$。

## 终局的支持和弦测度

上节关于 $P$ 的论证也给出 $V_\infty>0$。后验概率测度几乎必弱收敛于终局条件律 $\pi_\infty$，这是在紧盒上对连续函数的可数稠密表用鞅收敛。特别 $C_t$ 有极限 $C_\infty$。由 (1) 或直接用 $\widehat x$ 的二次变差，
$$
          \mathbb E\int_0^\infty \operatorname{tr}(C_t K_t C_t)\,dt
                                          \le \mathbb E|x|^2 .
$$
因 $v_i$ 上界确定，$K_t$ 在 $v(t)^\perp$ 上有一致严格正下界。确实对任意列 $y$，
$$
      y^{\mathsf T} K y
          =\min_u \sum_i(a_i/v_i)(y_i-u v_i)^2
             \ge \min_i(a_i/v_i)\operatorname{dist}(y,\mathbb R v)^2 .
$$
所以 $C_\infty$ 的列都平行于 $d$。由 $V_\infty>0$，它不是零阵。故 $\pi_\infty$ 确实支在一条直线上，且不是点质量。

为确定沿线密度，令 $Q_t=(I+R_t)^{-1}$，$m_t=Q_t U_t$。对 $p_t$ 乘上
$$
                     h_0(x)=e^{-|x|^2/2}/p(x)
$$
再归一，所得 $\nu_t$ 是 $\mathcal N(m_t,Q_t)$ 限制到盒内后的条件概率。因 $\alpha_i,\beta_i\le1$，$h_0$ 在闭盒有连续有界延拓。终局分布几乎必不给边界质量，由该事件的先验概率为零即可。因此 $\nu_t$ 弱收敛到 $h_0\pi_\infty$ 归一后的 $\nu_\infty$，并与 $\pi_\infty$ 在内部等价。

这一步需要排除未截断高斯远离盒子。取一个闭包在内部且 $\nu_\infty$ 赋正质量的开球 $B$。于是 $\nu_t(B)$ 最终有正下界。若 $|m_t|$ 沿子列趋于无穷，取 $\epsilon_t=\delta/|m_t|$，其中 $\delta>0$ 足够小。把球内每点 $y$ 送至 $(1-\epsilon_t)y+\epsilon_t m_t$，仍在盒内，Jacobi 行列式趋于一。高斯对数密度增加
$$
       (\epsilon_t-\epsilon_t^2/2)
                  (y-m_t)^{\mathsf T}Q_t^{-1}(y-m_t)
                            \ge c\delta |m_t|
$$
因为 $Q_t\preceq I$。这与归一化矛盾。因此 $m_t$ 有界。

现沿子列 $m_t\to m_*$，而 $Q_t\downarrow Q$。在同一球上用固定充分小的正 $\epsilon$ 作上述变换可知
$$
       \inf_{y\in B}(y-m_t)^{\mathsf T}Q_t^{-1}(y-m_t)
$$
有界。写近极小点为 $m_t+Q_t^{1/2}h_t$，$h_t$ 有界，抽取极限即见 $m_*+\operatorname{Ran} Q$ 与开盒相交。故 $\mathcal N(m_*,Q)$ 给开盒正质量，给边界零质量。于是可以对未截断高斯取弱极限以后再截断。由 $\nu_\infty$ 的支持，$Q$ 恰为秩一，写为 $\gamma e e^{\mathsf T}$，$e=d/|d|,\ 0<\gamma\le1$。除去 $h_0$ 得 (2) 的密度形式，暂有 $\xi=|d|^2(\gamma^{-1}-1)$。

最后说明
$$
        1+\lim_t e^{\mathsf T}R_t e=\gamma^{-1}.
$$
一边是 $e^{\mathsf T}Q_t e\ge 1/(1+e^{\mathsf T}R_t e)$ 后取极限。另一边固定 $s$，对 $t\ge s$ 有
$$
    (Q_t e)^{\mathsf T}(I+R_s)(Q_t e)
                  \le e^{\mathsf T}Q_t e .
$$
先送 $t$，得 $\gamma^2(1+e^{\mathsf T}R_s e)\le\gamma$，再送 $s$。所以 $\xi=\lim_t d^{\mathsf T}R_t d$，代入 $K$ 即为 (2) 的积分。

## 有限铁磁球面的使用

三、四分量的有限零场铁磁单位球面，按 $N=d_1+d_2$ 分块且各块维数不超过二，令 $x_i$ 是第一块的平方振幅。则 $\alpha_i=d_1/2,\ \beta_i=d_2/2$，$g$ 是条件角度配分的乘积再归一，[振幅格条件](../../os/vector/cluster.md#振幅单调差与正链权)给出本页假设。可以只在预定位置取振幅，其余位置积分掉。对任一递增 Lipschitz 目标加上任意小正倍数的 $H$，便满足所需的双侧斜率。特别可先对 $P$ 取第一块普通磁平方的条件角均值再加此线性项。

任一读数 $B$，因为 $\widehat P$ 恒定，
$$
   \mathbb E\operatorname{Cov}_\infty(P,B)
        =\operatorname{Cov}(P,B).
$$
取 $B$ 为递增振幅函数，左侧被积量非负。特别可以取第二块普通磁平方的条件角均值的相反数。若两者的原图协方差趋零，则弦上两份条件独立样本满足
$$
               \mathbb E\big[|P-P'|\,|B-B'|\big]\to0 .
$$
这是逐坐标可比后将两差乘积改为绝对值。上述结论不需要无限格或临界点。
