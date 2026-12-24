# 共同停时以前的三条大协方差边

**研究推导，待复核。** 用[远处未读点对](separated.md)的 $\theta,\epsilon,\eta$、两枚磁开关试验与二荷纪录。此处的结论只检验振幅。在共同停时以前，必须有一段更早的测量对两枚目标同时作出大响应。该响应不能只发生在两枚目标的协方差还很小时。

## 三点检验

用 $B_j=\overline A_j$ 表[法向档 $v$ 的浅点绝对权平均](common.md#定义)，写
$$
       F_{jl}=\operatorname{Cov}_s(B_j,B_l),\qquad
       c_{jk}^+=\operatorname{Cov}_s(B_j,q_k),\qquad
       K_{jlk}=\operatorname{cum}_s(B_j,B_l,q_k).
$$
这些量均是[开关先验](switch.md#两个相反方向的开关)下的后验量。以下省略其法向档与时间标号。取
$$
        t=v^{1-2\epsilon},\quad
        H=b^2 v^{-1+\epsilon},\quad
        H'=b^2 v^{-1+10\epsilon},\quad
        H''=b^3 v^{-2+10\epsilon}.
$$
对 $j,l\in I$ 和活跃点 $k$，同时要求
$$
 \begin{gathered}
   |j_1-l_1|\le 3vR,\qquad |j'-l'|_\infty>R v^\theta,\\
   vR\le \min(j_1,l_1)-k_1,\qquad
             \max(j_1,l_1)-k_1\le 5tR,\\
        F_{jl}\ge H/2,\qquad c_{jk}^+,c_{lk}^+\ge H',
                             \qquad |K_{jlk}|\ge H'' .
 \end{gathered}                                                       \tag{1}
$$
先固定 $0<\beta<4/127$，按它再把 $\eta$ 取得足够小，只用 $vR>R^\beta$。设
$$
    \mathcal V_v=\frac1{Y^2}\mathbb E_\nu\int\sum_{k\in J_s}\lambda_k
                   \sum_{j,l:\,\text{满足 (1)}} |K_{jlk}|^2\,ds .
$$
若 $D/\tau\to0,\ \tau\to0$，则任意固定 $v_0>0$ 都有
$$
           \boxed{\qquad
           \liminf\, \tau^4
                \sum_{\substack{v\le v_0\\vR>R^\beta}}
                              v^{-2\epsilon}\mathcal V_v>0 .
                \qquad}                                              \tag{2}
$$
同一枚 $k$ 在 (1) 中必定离至少一枚目标切向超过 $R v^\theta/2$。这里没有要求它也远离另一枚目标。三条边的阈值与三阶量的阈值可在同一时刻使用，但仍未排除这种三点结构。

## 先限制每个目标能带多少条边

记 $R_j(s)=\sum_{l:\, |j_1-l_1|\le 3vR} F_{jl}(s)$。所有绝对权均非负，故它是非负超鞅，初值至多 $C Y v^{1-2\eta}$，由[先验的薄层行和](exchange.md#合并)及两份平移平均。对每枚目标，在 $R_j(s)$ 首次达到 $Y v^{1-\epsilon}$ 时起令[选取条件 (2)](separated.md#删去每次过密的方格)失效，然后照旧挑选方格。被删去任何一次的目标期望比例至多 $C\sum_{v\le v_0}v^{\epsilon-2\eta}$，故[上一页的 (1)](separated.md#两枚目标均在前方)仍成立。以下 $h_{jl},H_v$ 均指这样修改后的共同停时及协方差费用。若 $h_{jl}<\infty$，两枚目标在该时刻以前的行和都没有超过阈值。

在行和达阈值以前，只要 $F_{jl}\ge H/2$，每枚 $j$ 的可能 $l$ 数逐路径至多
$$
                \frac{2Y v^{1-\epsilon}}{H}=2n v^{2-2\epsilon}.      \tag{3}
$$
同样适用于固定 $l$ 的另一行。

## 在协方差抬高以后才计费

固定一对满足[共同停时几何](separated.md#两枚目标均在前方)的 $j,l$。记 $s_0$ 为第 $\min(j_1,l_1)-\lceil 2tR\rceil$ 面的结束时刻，负面号时取零。对于任意固定 $p\ge2$，
$$
                \|F_{jl}(s_0)\|_p\lesssim_p H v^{\epsilon/2}.
                                                                    \tag{4}
$$
若 $s_0>0$，用[到较早一枚点以前的估计 (1)](../discovery/tilt/delay.md#一份后验)于组成 $B_j,B_l$ 的各对位置，法向空带至少 $tR$，切向分离至少 $R v^\theta/2$。开关混合先验可直接用该证明。两份有序副本中的真实自旋过去各自再给出开关后，向前的预测仍是零场预测。各切片的固定阶密度界及开关联合格条件给该证明所需的高矩和无序对非负性。取该页的 $\sigma=5\eta$，所得上界为
$$
       C_p b^2\left(v^{-2\theta\rho}
                            +\tau t^{-\rho-5\eta}\right)
                       \lesssim_p H v^{\epsilon/2}.
$$
最后一步用 $2\theta<1-4\epsilon$ 及 $t=v^{1-2\epsilon}$。若 $s_0=0$ 只用第一项。

以 $h_{jl}$、两行首次达到阈值、最后可能的共同时间段末端四者取最早者，若早于 $s_0$ 则用 $s_0$，所得停时记为 $s_1$。在 $h_{jl}<\infty$ 时 $s_1=h_{jl}$。对非负超鞅 $F_{jl}$ 在 $[s_0,s_1]$ 作 $(F_{jl}-H/2)_+^2$ 的 Itô 公式，漂移中的一次微分项非正，此函数一阶导连续，可由光滑逼近得到。由 (4) 取充分高阶，得
$$
 \begin{aligned}
   \tfrac14 H\,\mathbb E[
         F_{jl}(h_{jl})\mathbf1_{\{h_{jl}<\infty,\ F_{jl}(h_{jl})\ge H\}}]
     &\le C_\epsilon b^4 v^{10}\\
     &\quad+\mathbb E\int_{s_0}^{s_1}
               \sum_k\lambda_k\mathbf1_{\{F_{jl}\ge H/2\}}
                                             |K_{jlk}|^2\,ds .
 \end{aligned}                                                       \tag{5}
$$
左边在 $F\ge H$ 时用 $(F-H/2)^2\ge HF/4$。对两份开关和所有点对相加，左边为 $Y^2 v^\epsilon H_v/4$。右边的积分已经在 (1) 的位置范围内，且有 (3)。若 $s_0=0$，上界 $5tR$ 由该面号尚未开始及 $|j_1-l_1|\le 3vR$ 同样得到。

## 另一条边不能很小

由[截断一枚未来点 (9)](response.md#截断一枚未来点)，在右边的各时间段均有
$$
    |K_{jlk}|\le C b v^{-1-4\eta} c_{jk}^+ + |e_{jlk}|,
                      \qquad
      \mathbb E\int_{s_0}^{s_1}\sum_k\lambda_k |e_{jlk}|^2\,ds
                          \lesssim_\eta\tau b^4 v^{10} .
                                                                    \tag{6}
$$
这里两枚读数都是同档的固定平均，不用跨法向距离的双点预测。截断证明只需两者的各阶矩 $O_p(bv^{-1-3\eta})$，在 (5) 的较长区间可用长 $O(tR)$ 的时钟上界，仍不超过 $C\tau$。交换 $j,l$ 也成立。

对每枚活跃 $k$，[时钟分母](switch.md#一份时钟)给出
$$
       \omega_k^{1/8}
            \sum_{j:\, |j_1-k_1|\le5tR} c_{jk}^+
                                  \lesssim Y t^\gamma .             \tag{7}
$$
确实把平移不变的绝对权核加起来，只须将薄层再加宽固定倍数。此处只看足够小的 $v$，可在时钟分母取相邻较大的二进档。用 (3)、(6)，在 $c_{jk}^+<H'$ 部分，除截断误差外，固定 $k$ 的平方和乘上 $\omega_k$ 至多
$$
  C b^2 v^{-2-8\eta}\ n v^{2-2\epsilon}\ H'\,Y t^\gamma
                       \lesssim C n^2 b^6 v^{6\epsilon-11\eta}.
$$
因为 $t^\gamma\le v^{1-2\epsilon-3\eta}$。另一条边也同样。最后在 $c_{jk}^+\ge H'$ 时，可能的 $j$ 数至多 $C\omega_k^{-1/8}n v^{2-12\epsilon-3\eta}$，由 (7)。再用 (3)，若 $|K_{jlk}|<H''$，固定 $k$ 的平方和乘 $\omega_k$ 同样至多
$$
        C n^2 v^{4-14\epsilon-3\eta}(H'')^2
                          \le C n^2 b^6 v^{6\epsilon-3\eta}.
$$
故对 (5) 求和后使用每个 $k$ 只启用一个单位时段，除以 $Y^2$，有
$$
              v^\epsilon H_v
                   \lesssim_\eta v^{10}
                        +\tau v^{6\epsilon-11\eta}+\mathcal V_v .
$$
乘以 $\tau^4 v^{-2\epsilon}$，前两项求和后都趋于零，由[上一页的下界](separated.md#两枚目标均在前方)即得 (2)。
