# 两枚未来点必须已拥有许多共同的异常测量点

**研究推导，待复核。** 用[两个磁开关](switch.md)给出的单份振幅后验。本页把对单条边的必要条件推进到两条边同时发生的停时。在该时刻，两枚未读点自身的平滑协方差也要很大。这里还没有排除这样的局部结构。

## 定义

取[开关实验 (2)](switch.md#一份时钟)的 $p=8$。模型为三维最近邻零场铁磁 $O(N)$，三、四分量取偶周期磁化率端点 $\beta_*$，XY 可用自由磁化率阈值 $\beta_\chi$。固定 $0<\theta<1/2$ 和 $0<\varepsilon<1/20$，再取 $\eta>0$ 充分小，下文可要求
$$
              \eta<\min(10^{-6},\theta/100,\varepsilon/1000).
$$
$R$ 为 $1+\eta$ 的二荷纪录，$n=R^3,\ b=b_R,\ Y=nb^2$。$P,Q$ 仍是两个磁开关。以下每个二进法向距离档 $v$ 单独使用自己的浅点平均 $A_j$，尺度为 $v^{1+\eta}R$ 的小固定倍，取[消矩平均](response.md#两枚未来点)中满足[开关替换](switch.md#深点换成一个开关)的阶数。$\overline A_j$ 表将系数取绝对值所得的读数。

对未来点 $j\in I$ 和当前活跃点 $k$，令 $I_{jk}(s)=1$ 表示同时满足
$$
 \begin{gathered}
      k_1\le j_1,\quad vR\le 1\vee(j_1-k_1)<2vR,\quad
                     |j'-k'|_\infty>R v^\theta,\\
      C_{jk}(s)\ge b^2 v^{-1+1/100},\\
      \max_{T=P,Q}\sup_{r\le s}
                  \operatorname{Cov}_r(T,\overline A_j)
                                 \le b v^{-1/100}.
 \end{gathered}                                                      \tag{1}
$$
否则取零。可预测性由后验矩的连续性得到。写 $\omega_k=Y\lambda_k/\tau$，对有序的 $j,l\in I$ 定义
$$
     N_{jl}(s)=
        \int_0^s \sum_{k\in J_y}
                \omega_k(y)^{3/4} I_{jk}(y) I_{lk}(y)\,dy ,
       \qquad
     h_{jl}=\inf\{s:N_{jl}(s)\ge n v^{2+1/8}\}.
$$
若未达到阈值则 $h_{jl}=\infty$。用 $C^+_{jl}(s)=\operatorname{Cov}_s(\overline A_j,\overline A_l)$，只保留通过以下检验的停时，
$$
       B_{jl}=\{ h_{jl}<\infty,\quad
                          C^+_{jl}(h_{jl})\ge b^2 v^{-2/3}\}.
$$
置
$$
       H_v=\frac1{n^2 b^2 v}\sum_{j,l}
                   \mathbb E_\nu\left[\mathbf1_{B_{jl}}
                                              C^+_{jl}(h_{jl})\right].
                                                                   \tag{2}
$$
无穷停时的项一律取零。两未来点可能重合，未预设 $j,l$ 的切向距离。这里的 $C^+_{jl}$ 包括每个平均邻域中的真实点对协方差，不是把后验本身换成平滑模型。

## 结论

若 $D/\tau\to0,\ \tau\to0$，则对每个固定 $v_0>0$，
$$
     \boxed{\quad
      \liminf\ \tau^4\sum_{v\le v_0} v^{-\varepsilon} H_v
                                     \ge c>0 .
            \quad}                                                  \tag{3}
$$
另一方面，对每档 $v$ 有
$$
       \#\{(j,l):h_{jl}<\infty\}
                    \le C n^2 v^{1+4/5}\quad\text{逐路径},\qquad
                     H_v\lesssim v^{-2\eta}.                         \tag{4}
$$
第一项可与可能有交的 $O(n^2v)$ 对比较。因而若在这样的实验中，仅对发生共同测量的那些停止对，能以任意固定正幂改进 (4) 的第二个界，一致于充分小的 $\eta$，便排除 W 与时间上增长指数二共存。更准确地说，改善后的指数只须严格超过 (3) 中的 $\varepsilon$，此参数可事先任意小。

## 共同测量点的计数

对每个 $k$，
$$
     \omega_k^{1/8} \sum_j I_{jk}
        \le b^{-2}v^{1-1/100} \omega_k^{1/8}
                 \sum_{|j_1-k_1|\le 2vR} C_{jk}
        \le n v^{\gamma+1-1/100},
$$
直接用[分母中的薄层行和](switch.md#一份时钟)。故 $\sum_{jl}N_{jl}(\mathrm{end})\lesssim n^3v^{2\gamma+2-2/100}$。每个测量点只启用一个单位时段，由此得到 (4) 的第一式。只需考虑 $D(j,v)\cap D(l,v)$ 非空的对。两点的第一坐标至多相差 $2vR$，故[薄层的初值求和](exchange.md#合并)给
$$
              \sum_{j,l} C^+_{jl}(0)
                           \lesssim n^2 b^2 v^{1-2\eta} .
$$
以后此处对 $(j,l)$ 的求和均限于该几何范围。停时用非负超鞅即得 (4) 第二式。去掉 (2) 中的协方差阈值，所得量记为 $H'_v$。由 (4) 第一式
$$
                  H'_v-H_v\lesssim v^{4/5-2/3}.                    \tag{5}
$$

## 在同一对浅点上拆成前后两段

固定开关 $T=P$ 或 $Q$。对于一档 $v$，考虑
$$
        J_v=\sum_{j,l}\mathbb E_\nu\int\sum_{k\in J_s}
              \omega_k^{7/8} I_{jk}I_{lk}\,
                          |\mathcal T(T,q_k;A_j,A_l)|\,ds ,
$$
其中 $\mathcal T$ 是[四阶量 (2)](exchange.md#交换量)，改记号以区别磁开关。对每对 $j,l$，在 $h_{jl}$ 截断。停时以前的系数 $x_k=\omega_k^{7/8} I_{jk} I_{lk}$ 满足
$$
        \int\sum_k x_k^2/\lambda_k
               \le (Y/\tau)n v^{2+1/8}= n^2 b^2 v^{2+1/8}/\tau .
$$
故可用[稀疏积分 (1)](sparse.md#两种限制)。在达到阈值的事件上，(1) 的末行在停时对 $j,l$ 均成立，因为连续的累计量从下方达到阈值，增量只能来自同时入选的点，后验协方差连续。因此停时以后可用[停后积分 (2)](sparse.md#两种限制)。将两界求和，注意 $M=n b v^{1-\eta}$ 及 $u\lesssim\tau v^\gamma$，得
$$
 \begin{aligned}
      J_v
       &\lesssim_\eta n^3 b^3 v^{2-44\eta}
          \left[
                \tau^{-1/16}v^{1/128}
                  + H'_v+\sqrt{H'_v}
                  + v^{-1/200+(4/5)/4} + v^2+u
          \right]\\
       &\lesssim_\eta n^3 b^3 v^{2-46\eta}
                    \left[\tau^{-1/16}v^{1/128}+\sqrt{H_v}\right].
 \end{aligned}                                                       \tag{6}
$$
第一行中根号项按 $O(n^2 v)$ 个位置对用 Cauchy。四分之一次幂项用 (4) 第一式对停时出现的概率求和再作 Hölder。最后用 (5) 及 $H_v\lesssim v^{-2\eta}$。

## 回到磁创新

对每一枚活跃点 $k$，[交换后的 Cauchy (4)](exchange.md#交换量)允许在浅点集合内只取当前 (1) 选出的位置。再将 $\omega_k^{7/8}$ 配到两边各一份，由 (6) 和第一矩 $\mathbb E\int\sum_k c_{Tk}\,ds\lesssim n b$ 得
$$
      \mathbb E\int\sum_{j,k}\omega_k^{7/8} I_{jk}
                             |K_{T A_j k}|\,ds
          \lesssim_\eta n^2 b^2 v^{1-23\eta}
                    \left[\tau^{-1/32}v^{1/256}+H_v^{1/4}\right].
$$
按[浅点截断 (9)](response.md#截断一枚未来点)的开关版本，在截断误差以外，
$$
       \lambda_k |K_{T A_j k}|
        \lesssim b v^{-\rho-3\eta}\lambda_k c_{Tk}
        \lesssim (\tau b^2/Y)\,v^{-1-4\eta}\omega_k^{7/8}.
$$
此处用[精度分母的八次幂](switch.md#一份时钟)。乘上上式的绝对和、加回误差并把浅点换回 $q_j$，每个 $j$ 的误差平方积分只付 $C\tau b^2 v^{10}$。所以
$$
      \frac1Y\mathbb E\int\sum_{j,k}\lambda_k I_{jk}
                         |K_{T q_j k}|^2\,ds
            \lesssim_\eta \tau v^{-30\eta}
               \left[\tau^{-1/32} v^{1/256}+H_v^{1/4}\right].         \tag{7}
$$

在[每个目标的费用下界 (3)](switch.md#一份时钟)中，本页 (1) 的末行是唯一的额外限制。对任一 $j$，存在 $v\le v_0$ 使此行曾经失败的概率至多 $C\sum_{v\le v_0} v^{1/100}$，由初始响应和非负超鞅最大值界。故先取足够小的固定 $v_0$，(7) 左边按两份开关及 $v\le v_0$ 求和仍有与 $v_0$ 无关的正下界。右边不含 $H_v$ 的项之和趋零。余项用 Hölder，
$$
       \tau\sum_{v\le v_0} v^{-30\eta} H_v^{1/4}
       \le \left(\tau^4\sum_{v\le v_0}v^{-\varepsilon}H_v\right)^{1/4}
           \left(\sum_{v\le v_0}
                    v^{(\varepsilon/4-30\eta)4/3}\right)^{3/4}.
$$
由 $\eta$ 的选择，第二因子有界，证得 (3)。对较大的固定 $v_0$ 用非负性。这里还没有得到对 $H_v$ 的正幂上界。
