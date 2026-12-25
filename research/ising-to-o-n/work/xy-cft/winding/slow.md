# 普通周期环面的慢角流

**研究推导，待复核。** 固定三维最近邻铁磁 XY 的零场 $L\times L\times L$ 环面，$L$ 是充分大的偶数。下文在**普通周期自旋律**上工作，不加固定端、随机角标或外部观测。写
$$
   T=1+\max_{1\le d\le L}\mathcal T_d,\qquad
   Y=\operatorname{Var} W_L ,\qquad
   \mathcal D(g)=\sum_i\mathbb E |\partial_{\theta_i} g|^2 ,
$$
$\mathcal T_d$ 为[标准柱曲率](../../lee/spectrum.md)。令 $j_{ab},v(r)$ 如[时间弧得分](angle.md#任意两层间的得分)。各层编号在 $\mathbb Z/L$ 中，$q=L/2$。

## 两个区域相对转动

设 $0\le k<L/4$，$A_k,B_k$ 是距时间 $0,q$ 分别至多 $k$ 格步的两个闭带，$\mathcal G_k$ 为两带联合自旋。记
$$
     h_k=j_{k,q-k}-j_{q+k,L-k},\qquad
     b_k=2v(q-2k)+2Y .
$$
$h_k$ 只读四个沿面，是后一个带相对于前一个带的角得分，约定对**密度的自变量**作转动。确实，两带内部作用不变，两段空隙积分分别贡献 $K^{q-2k}(s_k,s_{q-k})$ 和 $K^{q-2k}(s_{q+k},s_{L-k})$。由[时间弧的条件期望和两段乘积](angle.md#任意两层间的得分)，
$$
   \mathbb E[h_l\mid\mathcal G_k]=h_k\quad(k\le l),\qquad
   \mathbb E h_k^2=b_k,\qquad b_0=4Y .                               \tag{1}
$$
由[任意固定角的曲率上界](angle.md#与固定端曲率比较)，$b_k\le C T$ 对 $k\le L/8$ 成立。这里的角响应允许两段空隙的实际端角不恒定。

## 撤去活动切口

对任意整数 $0\le p<p+m=l\le L/8$ 有一个光滑实函数 $g$，只读
$(A_l\setminus A_{p-1})\cup(B_l\setminus B_{p-1})$，负下标表示空集。它在全部自旋同时转角下不变，在角度整体反号下变号，并满足
$$
  \boxed{\begin{aligned}
    \mathbb E[g\mid\mathcal G_p]&=h_p, &
         b_p\le\mathbb E g^2&\le b_l,\\
    \mathbb E|g-h_l|^2&\le b_l-b_p, &
         \mathcal D(g)&\le C_\beta(b_l-b_p)/m^2 .
  \end{aligned}}                                                     \tag{2}
$$
单点热浴能量也满足最后一项。没有用临界输入。

为证 (2)，在 $A_k,B_k$ 的四个外沿分别与向外再走一格的相邻层之间取完整割，$p\le k<l$。每条割边 $e$ 的远离中心一端自旋称为 $s_e^+$，另一端为 $s_e^-$。在这些割上读
$$
   R_e=\sqrt{\beta\alpha}\,s_e^+
            +\sqrt{\beta/\alpha}\,s_e^- + N_e,
         \qquad 1\le\alpha\le 2 ,
$$
$N_e$ 为独立标准二维高斯。所有割同时消边，条件于 $R$ 后 $\mathcal G_k$ 与 $h_l$ 独立。另一方面给定 $\mathcal G_{k+1}$ 后 $R$ 与 $h_l$ 独立，因为噪声独立。置 $f_\alpha(R)=\mathbb E[h_l\mid R]$，
$Q_k(\alpha)=\mathbb E f_\alpha(R)^2$，则由 (1) 及条件收缩，
$$
       b_k\le Q_k(\alpha)\le b_{k+1},\qquad
     \mathbb E[f_\alpha(R)\mid\mathcal G_k]=h_k .                     \tag{3}
$$
用[活动切口恒等式 (4)](../pressure/diffusion.md#二活动切口的精确能量)，得
$$
        \int_1^2\mathbb E\|\nabla f_\alpha(R)\|^2 d\alpha
                                      \le 2(b_{k+1}-b_k).
$$
确实 $h_l$ 由割外侧读取，故其与各 $s_e^-$ 的条件协方差为零。公式中 $Q_k'(\alpha)=\mathbb E\|\nabla f_\alpha\|^2/\alpha$。这里每个固定体积上 $h_l$ 为有界函数。

令 $g_k$ 是将 $f_\alpha(R)$ 对辅助高斯及 $1\le\alpha\le2$ 作均匀平均后的自旋函数，再置 $g=m^{-1}\sum_{p\le k<l}g_k$。由 (3) 得 (2) 第一行。又
$$
  \mathbb E|g_k-h_l|^2\le\int_1^2[b_l-Q_k(\alpha)]d\alpha
                       \le b_l-b_k .
$$
第二行首项由 Jensen。求角导数时，对给定 $k$ 每个点最多出现在两条割边上，每点也至多属于相邻两个 $k$。故链式法则和上述梯度估计给
$$
             \mathcal D(g)\le\frac{C_\beta}{m^2}
                         \sum_{k=p}^{l-1}(b_{k+1}-b_k),
$$
这就证明 (2)。单点条件密度对 Haar 有只依赖 $\beta$ 的双边界，圆周 Poincaré 给相同热浴估计。函数的对称性由报告通道及各 $h_l$ 的对称性保持。

## 真报告的预测

现在取 $\beta=\beta_\chi$，增加[非零全格距极限](../normalization.md)的假设。仍按同一周期图抽样。在 $A_l$ 允许给出全部真角，在 $B_l$ 给出单点独立高斯报告 $\sqrt{t/Z_3}\,s_i+N_i$，$Z_3=L^3 a_L^2$，$a_L^2$ 为全格自由态轴向单分量二点。两组资料的并记作 $\mathcal Y$。对 $0\le t\le t_0$ 有
$$
    \boxed{\qquad
      \|\mathbb E[g\mid\mathcal Y]\|_2\le
         C_{t_0}\sqrt{tT^{1-\delta}+t^4}+\sqrt{b_l-b_p}.
      \qquad}                                                       \tag{4}
$$
$\delta>0$ 由[大场折扣](../charge/soft.md)确定。因为 $h_l$ 是两带相对转动得分，通道与转动相容，给出 $\mathcal Y$ 后的预测平方恰为报告的旋转 Fisher 信息。[一侧全部真角的比较](../charge/mixed.md#定理)用 $d=3$ 即给首项。再用 (2) 及条件收缩得 (4)。也可将给出真角的一侧换成独立的低精度报告。

例如把从 $0$ 到 $\lfloor L/8\rfloor$ 分成 $N$ 个等宽至多差一的区间，$1\le N\le L/16$。其中一段 $b_l-b_p\le CT/N$，对应的 $g$ 满足
$$
   4Y\le\mathbb E g^2\le C T,\qquad
   L^2\mathcal D(g)\le C N T,\qquad
   \|\mathbb E[g\mid\mathcal Y]\|_2^2
               \le C_{t_0}(tT^{1-\delta}+t^4+T/N).
$$
若有 $Y\ge cT\to\infty$ 的列，取 $N$ 充分大而固定，右侧预测平方只占总方差的任意小比例，标准化函数的能量仍为 $O(L^{-2})$。还可用 $\log b_k$ 的增量来选区间，此时有
$$
    b_l/b_p\le (C T/(4Y))^{1/N}.
$$
这免去在方差比中把所有较短弧的得分都放大到 $T$。这里没有证明 $Y$ 与 $T$ 同阶，亦未排除上述慢函数。单有控制所有刻度的磁窗，仍然需要排除与未接线环面上两带相对角度有关的其余低频方向。
