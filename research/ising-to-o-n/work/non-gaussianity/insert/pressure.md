# 只在一份纵场比较两种真空圈律

**研究推导，待复核。** 取[真空圈判据](palm.md)的 $N\ge3$、W 和可积纪录。固定 $p$，沿 $\Xi_p$ 质量有正极限的一列作归一化，记 $\pi_0=\Xi_p/\|\Xi_p\|$。质量趋零时该项检验自动成立。固定非负大窗 $H$，$G(H,H)=1$。写
$$
  P_q(s)=\langle e^{\sqrt{2s}Y(H)}\rangle_q,\qquad
  d\pi_s=\frac{P_q(s)}{\mathbb E_{\pi_0}P_q(s)}\,d\pi_0,\qquad
  V_q=\langle Y(H)^2\rangle_q,\quad d_q=V_q^2-\langle Y(H)^4\rangle_q/3 .
$$
$\pi_s$ 是在原图加这份纵场后再展开 $E^{2p}$ 的指定圈律，因为 $E$ 的两根轴都与 $Y$ 正交。所有下述场强先固定，再送格距。

## 一个固定的场强

对任一固定 $s>0$，下列条件等价。

1. [上冲检验 (2)](palm.md#一种带标记的真空抽样) 对这一份 $\Xi_p,H$ 成立。
2. $\|\pi_s-\pi_0\|_{\rm TV}\to0$。
3. $\operatorname{Ent}(\pi_0\mid\pi_s)\to0$。
4. $\mathbb E_{\pi_0}\partial_s\log P_q(s)\to1$。导数是这张有场余图上任一横轴的同窗二点，由共同旋转得知。

用[球面 Lee–Yang](../../continuity/cone-source.md#实铁磁图)和[单窗乘积估计](../spur/change.md#只用末态的证明)。写
$$
  P_q(s)=\prod_j(1+s b_j),\qquad \sum b_j=V_q,\quad
           \sum b_j^2=d_q,\qquad b_j\ge0 .
$$
这是有限图单窗整函数的虚轴零点对，$b_j$ 为相应倒平方的两倍。由[真空圈平均 (5)](palm.md#检验量的等价形式)，$\mathbb E_{\pi_0}V_q\to1$，$\mathbb E_{\pi_0}P_q(s)\to e^s$。于是
$$
 \begin{aligned}
   \operatorname{Ent}(\pi_0\mid\pi_s)
      &=\mathbb E_{\pi_0}\sum_j \big(s b_j-\log(1+s b_j)\big)+o(1),\\
    1-\mathbb E_{\pi_0}\partial_s\log P_q(s)
      &=\mathbb E_{\pi_0}\sum_j \frac{s b_j^2}{1+s b_j}+o(1).
 \end{aligned}                                                       \tag{1}
$$
两项的主部均为非负。第一项主部介于第二项主部的 $s/2$ 和 $s$ 倍之间，直接积分。第二项主部介于
$s\,\mathbb E_{\pi_0}[d_q/(1+s V_q)]$ 和 $s\,\mathbb E_{\pi_0}d_q$ 之间。用 $V_q$ 的固定高矩和[亏损等价式 (6)](palm.md#检验量的等价形式)，就得到第一、三、四项等价。相对熵控制总变差。反过来若总变差趋零，则 $P_q(s)\to e^s$ 依 $\pi_0$ 概率，且 $0\le\log P_q(s)\le sV_q$，故在期望中也有对数收敛。这证明全部等价。

因此还有一个远场版本
$$
     \liminf_{s\to\infty}\frac1s\limsup_R
                \operatorname{Ent}(\pi_0\mid\pi_s)=0 .               \tag{2}
$$
确实 (1) 第一项主部除以 $s$ 后逐图非降。若检验失败，沿子列有固定 $\epsilon,\delta>0$ 和只依赖 $q$ 的事件 $A_R=\{V_q\le1-\epsilon\}$，满足
$$
       \liminf_R\pi_0(A_R)\ge\delta,\qquad
       \limsup_R\pi_s(A_R)\le e^{-\epsilon s}
                                           \quad(s>0\text{ 固定}).    \tag{3}
$$
由二点平均趋一，上冲的平均不消失也就是下降的平均不消失，而下降幅度至多一。再用 $P_q(s)\le e^{s V_q}$ 即得。事件还可限制在[固定数量、大小与直径的圈](sample.md#真空圈的大小)上而保留较小的 $\delta$，用每圈二访及高矩去尾即可。特别在失败列上只将场强调到很大再回读真空图，可能漏掉固定的质量。

## 三、四分量中所有标记的位置已经不能区分

现在 $N=3,4$。在 (1) 的两份律上加同一读取。给定圈表，按 $r_i$ 在第 $i$ 枚圈上独立抽取标记位置，点 $x$ 的概率为 $v_x T^i_x/\ell_i$。把全部 $2p$ 枚标记作均匀随机排列，输出有编号的位置表 $M$，**不输出分组或顺序来源**。有
$$
       \|(\pi_s)_M-(\pi_0)_M\|_{\rm TV}\to0,\qquad
       \operatorname{Ent}((\pi_0)_M\mid(\pi_s)_M)\to0
                                             \quad(s>0\text{ 固定}). \tag{4}
$$
这不需上冲检验。

确实将 (1) 中的场权暂除以 $P_{\mathbf1}(s)$，不以 $\pi_0$ 上的均值归一。对给定位置 $x_1,\dots,x_{2p}$，两份未归一读数各为
$$
      \frac{\prod_i v_{x_i}}{(2p)!}
        \left\langle\prod_i \frac{X_{x_i}^2-Z_{x_i}^2}{2}
                                              \right\rangle_{\mathbf1,s}
$$
及相应的零场式，另有共同的 $\|\Xi_p\|^{-1}$。由[指定圈公式 (4)](palm.md#检验量的等价形式)逐点极化，均匀排列正好处理了重合位置的阶乘。给定 $X,Z$ 平面的逐点平方振幅后，该乘积的角均值非负递增。每枚是振幅乘二荷余弦，由 XY 的 Fourier 展开及 Ginibre 得知。另一块的条件磁指数组合随该平面振幅递减，因另一块是 Ising 或 XY，可沿非负纵场展开再用同样的单调性。按[两块振幅格条件](../../os/vector/cluster.md#振幅单调差与正链权)，有场读数逐位置不超过零场。总质量之差由 W 和[磁指数式 (5)](palm.md#检验量的等价形式)趋零，故恢复概率归一后得到 (4) 第一式。又 $P_q(s)\ge1$，因此真空对有场的位置密度比至多 $\mathbb E_{\pi_0}P_q(s)$，固定 $s$ 后一致有界，得第二式。

同样把纵源指数换成 $Y(H)^2$，得到
$$
          \mathbb E_{\pi_0}\left|
                 \mathbb E_{\pi_0}[V_q\mid M]-1\right|\to0 .
$$
所以若 (2) 失败，(1) 的相对熵主项全部留在给定标记位置后的条件圈律中，由相对熵的条件分解即知。$p=1$ 时已经知道两枚标记同圈，仍须区分该圈其余的轨迹和时间。
