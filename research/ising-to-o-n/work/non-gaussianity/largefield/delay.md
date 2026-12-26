# 随密度推迟端点的揭示，只用行重叠的分割检验

**研究推导，待复核。** 取[独立追加整对端点](append.md)的三维临界假设。下面在真实的指定桥联合测度上直接打乱伙伴，不需把发散条数的整批桥同时换成独立样本。在任意固定有限分量，把[端点转移的第一组条件](../continuation/hidden/mix.md#两个检验)中的密度条件降为 $\tau\,\kappa\to0$，这个较弱条件已有证明。仍须通过行重叠的分割检验。本页只推标签换位，未把高分量标签换位认作双层压力的充分条件。

## 设定及结论

固定有限 $N\ge3$，三维最近邻铁磁球面零场、偶周期磁化率端点 $\beta_*$ 与该温度的偶周期热力学极限。假设 W 和可积二荷纪录，按[单对端点](append.md#结论)选有限图对角列、主窗 $U$、$\tau=\sqrt d\to0$、强场桥律 $\mathcal B_s$，保留所有旧桥路径及实际时间，$s>0$ 对应沿单实轴的磁场强度 $\sqrt{s/\tau}$。在实际余表上，令 $\gamma=\gamma^a$ 为新的一对有序 $U\to U$ 端点的概率，$r$ 为其边缘，$\pi$ 为初图相应边缘，$\xi=\pi\otimes\pi$。写
$$
       H(y,z)=\sum_w\min\{\gamma(w,y)/r_y,\gamma(w,z)/r_z\},
       \qquad W(y,z)=r_y r_z H(y,z).
$$
零边缘处取零。下文的 $W(y,z)$ 是有限表，区别于四点假设 W。对每个固定正紧区间 $J$ 先均匀取 $s\in J$ 再抽 $\mathcal B_s$。唯一附加假设是对每个 $0<\epsilon<1/2$，
$$
  \boxed{\qquad
    \lim_{\delta\downarrow0}\limsup_R
       \Pr\{\exists S:\ \epsilon\le r(S)\le1-\epsilon,\
                                      W(S,S^c)<\delta\}=0 .
  \qquad}                                                         \tag{1}
$$
这与[原行重叠检验](../continuation/hidden/mix.md#两个检验)相同。并未假设 $\gamma/(r\otimes r)$ 紧。

取[多组标签](append.md#用于多组标签)，块是互相正交的平面或实轴，单层实际带计数的标签律记作 $P_x$。在每个类别预定任意固定个槽位，$L$ 为指定总数，$\sigma$ 为这些槽位的任意置换，允许不同块、正负荷及实色间互换位置。槽数不足时取恒等。则对任一正紧矩形 $J'$，
$$
       \boxed{\qquad
         \int_{J'}\|P_x-\sigma P_x\|_1\,dx\to0 .
          \qquad}                                                 \tag{2}
$$
这里取绝对质量。在 $N=3,4$ 的[双层极点假设](../continuation/hidden/label.md#观测和判据)下，交换一对相反荷已足以给出精确压力。对本页的三维 $N=3,4$，另有[更强的密度紧性](../overlap/density.md)可直接用于原论证。

## 按数量取平均

沿用[固定总数下的预测律](append.md#固定总数下的预测律)。对 $0<c<C<\infty$，在 $I_R=[c/\tau,C/\tau]$ 的整数 $m$ 上以 $\tau\sum_m$ 取平均，区间两端可稍放宽。分成长度 $B$ 的块，稍后选 $B\to\infty,\ B\tau\to0$。在每块右端 $M$ 固定总数，取 $\mathcal P_M$ 下按序读路的过滤 $\mathcal F_l$。以 $Y_j$ 记第 $j$ 对有向端点，写
$$
             p_l(e)=\Pr(Y_M=e\mid\mathcal F_l),\qquad
             u_l(y)=\sum_w p_l(w,y),\qquad l<M .
$$
端点中任一坐标可作为第二坐标，因每条桥独立允许反向。$p_l$ 是所有尚未揭示的单对的预测律，为概率值鞅。$\mathcal F_l$ 包含完整的路径和停留时间。对对称概率表 $p$ 及其边缘 $u$，记 $W_p(y,z)=\sum_w\min\{u_y p(w,z),u_z p(w,y)\}$。

同一块内，$l$ 条路径的前缀律与 $\mathcal P_l$ 在总变差相差 $o(1)$，且 $p_l$ 到当前余表的 $\gamma^{a_l}$ 的平均绝对质量差是 $o(1)$，均对相应 $l,M$ 一致，见[前缀比较 (4)–(6)](append.md#固定总数下的预测律)。那些式子只用 $B\tau\to0$。由 Poisson 与 Gamma 权的[混合传递 (3)](append.md#固定总数下的预测律)，(1) 在 $m$ 的上述平均下对 $p_m,u_m,W_{p_m}$ 同样成立。确实
$$
 \|u-u'\|_1\le\|p-p'\|_1,\qquad
                 \|W_p-W_{p'}\|_1\le4\|p-p'\|_1 ,
$$
用乘积概率的变差界即可。按相同传递，[单端边缘上界](../overlap/margin.md#开着少量余场的行)和[单对小集界 (2)](append.md#端点落在小集合上的概率)给出
$$
 \begin{aligned}
   &\lim_{K\to\infty}\limsup_R
          \tau\sum_m\mathbb E\,u_m\{u_m>K\pi\}=0 ,\\
   &\tau\sum_m\mathbb E\,p_m\{p_m>b\,\xi/\tau\}\to0
                                    \qquad(b>0).
 \end{aligned}                                                     \tag{3}
$$
这里及以后略去不在同块内或未定义的下标，$\mathbb E$ 指相应块内的 $\mathcal P_M$。

选二进值 $T_{\max}\to\infty$ 满足 $T_{\max}\tau\to0$，且 (3) 的第二项把门槛改为 $T_{\max}\xi$ 仍成立。先对余表 $\gamma$ 选取，再经前缀比较传给 $p_m$，故无需预知 $B$。取偶整数 $A\to\infty$ 足够慢，再选 $B$，使
$$
    n_T=A T,\qquad T=1,2,4,\ldots,T_{\max},
       \qquad n_*=A T_{\max}=o(B),\qquad B=o(1/\tau).
$$
可以只对所用的有限组区间作这些选择。每个块起头 $n_*+2L+2$ 个及末尾 $2L+2$ 个计数的总权趋零，以下跳过这些计数。

## 分开每种密度的揭示时刻

在 $[0,\infty)$ 上取非负分片线性函数 $\psi_T$，在二进节点上取 $\psi_T(S)=\mathbf1_{S=T}$，在 $[0,1]$ 上取常数。在 $2T_{\max}$ 加一枚各函数为零的节点，其后全部为零。在 $[0,T_{\max}]$ 上和为一。写
$$
      p^T=p_{m-n_T},\qquad
      Q^T(e)=p^T(e)\psi_T(p^T(e)/\xi_e) .
$$
以下在 $\xi$ 的支撑计算。每个 $Q^T\le2T\xi$，且
$$
       \tau\sum_m\mathbb E\sum_T
       \|Q^T-p_m\psi_T(p_m/\xi)\|_1\longrightarrow0 .              \tag{4}
$$
证明如下。令 $h_T(x)$ 在 $0\le x\le2T$ 为 $x^2/2$，之后沿切线延伸。对 $x,y\ge0$，
$$
   h_T(x)-h_T(y)-h_T'(y)(x-y)
              \ge\tfrac12|(x\wedge 2T)-(y\wedge2T)|^2 .
$$
函数 $x\psi_T(x)$ 在 $2T$ 以后为零，Lipschitz 常数一致，故其差的平方由上式左边的常数倍控制。令 $x=p_m/\xi,\ y=p^T/\xi$，乘 $\xi$ 求和及期望，一次项由鞅性消失，得到的上界为
$$
          C\,[\mathbb E\mathcal H_T(p_m)-\mathbb E\mathcal H_T(p^T)],
       \qquad \mathcal H_T(p)=\sum_e \xi_e h_T(p(e)/\xi_e)\le2T.
$$
对 $T>1$，差只在 $x$ 或 $y$ 属于 $[T/2,2T]$ 时出现，故这些位置的 $\xi$ 质量至多 $2/T$ 乘对应两份概率在此区间的质量之和。$T=1$ 时直接用一。用 Cauchy，(4) 左边平方至多为常数乘以下两项的乘积。第一项为上述区间概率之和及 $T=1$ 的一，按 $m,T$ 平均求和。每个 $T$ 把 $m-n_T$ 改为求和下标，区间只有限重叠，故此项有界。第二项是
$$
      \tau\sum_{m,T}T^{-1}
             [\mathbb E\mathcal H_T(p_m)-\mathbb E\mathcal H_T(p^T)]
                       \lesssim\sum_T n_T/B\lesssim n_*/B\to0 ,
$$
因为每块作差至多留下末尾 $n_T$ 个增量长度对应的项。结合 (3)，就可以用 $\sum_T Q^T$ 替换 $p_m$。每份 $Q^T$ 只能看到相应的早期资料。

## 低密度边的共同集合

固定常数 $K>1$。对 $p^T(e)>0$ 定义
$$
  \theta_T(e)=\frac{\mathbb E[\,|p_{m-1}(e)-p^T(e)|\mid
                              \mathcal F_{m-n_T}\,]}{p^T(e)} ,
$$
零处置零。低密度边上有
$$
   \tau\sum_{m,T}\mathbb E
       \sum_{p^T(e)\le K\xi_e} p^T(e)\theta_T(e)\to0 .             \tag{5}
$$
确实仍用上节的 $h_K$。当 $y\le K$ 时，其切线差在 $x\le2K$ 时等于 $(x-y)^2/2$，在 $x>2K$ 时至少为 $K(x-y)/2$。取 $x=p_{m-1}/\xi,\ y=p^T/\xi$，于是 (5) 左边按每个 $T$ 先求 $m$ 后至多为 $C_K(\sqrt{n_T/B}+n_T/B)$。二进和仍趋零。同法将 $m-1$ 改为 $m$，不限制 $p^T$ 时也有
$$
  \tau\sum_{m,T}\mathbb E
       \|(p^T\wedge K\xi)-(p_m\wedge K\xi)\|_1\to0 .                \tag{6}
$$
后一式直接用截断平方差，边缘鞅 $u_l$ 对基准 $\pi$ 有同样结论。还得到
$$
     \tau\sum_m\mathbb E
          \sup_{m-n_*-L\le l\le m}\|u_l-u_m\|_1\to0 .               \tag{7}
$$
为证，对每个 $l$ 先截在 $K\pi$。对连续全部 $l$，可用 $u_l=\mathbb E[u_m\mid\mathcal F_l]$，将 $u_m$ 拆成 $u_m\wedge K\pi$ 及其余项。余项的条件均值总质量是非负鞅，最大值由 (3) 及最大不等式控制到依概率任意小。对第一项从 $l_0=m-n_*-L$ 到 $m$ 的条件均值鞅用二阶最大不等式，按 $\pi$ 加权，平方费用至多为
$$
   4\mathbb E\sum_y
       |(u_m(y)\wedge K\pi_y)-(u_{l_0}(y)\wedge K\pi_y)|^2/\pi_y ,
$$
因条件均值是最佳二阶逼近。其 $m$ 平均由同一切线差至多 $C_K(n_*+L)/B$。由变差有界得到 (7)。

给定固定的 $D_0,K_0>1$ 和 $0<\delta<1$，用全部 $\mathcal F_m$ 资料构造一张共同对称非负表 $W_*\le W_{p_m}$。保留 $\pi_y/D_0\le u_m(y)\le D_0\pi_y$ 的点，并在 $W_{p_m}(y,z)$ 的和中要求 $y,z,w$ 都保留。对参与的两条边 $e=(w,y),(w,z)$，再要求
$$
       p_m(e)\le K_0\xi_e,\qquad
       p_m(e)/2\le p^T(e)\le 2K_0\xi_e,\qquad
       \theta_T(e)\le\delta
                       \quad\text{对全部 }T .
$$
则 $\|W_{p_m}-W_*\|_1$ 在上述平均下可任意小。具体先取 $D_0$ 大，删点损失由三倍的相应 $u_m$ 质量和 (3) 控制。高密度边的损失至多 $2D_0^2/K_0$，因为当 $(w,y)$ 被删时，在最小值中取 $u_m(y)p_m(w,z)$，对 $z$ 求和就得 $u_m(y)u_m(w)$，而被删边的 $\xi$ 质量至多 $1/K_0$。再固定 $K_0,\delta$。在 $p_m\le K_0\xi$ 上若有一个 $T$ 违反第二个要求，相关 $p_m$ 质量至多 (6) 中取 $K=2K_0$ 的差之和的两倍。最后违反 $\theta_T$ 要求的 $p_m$ 质量用 (5) 乘 $2/\delta$ 支付。对这些边在最小值中取含被删边的项，就只需付各自的 $p_m$ 质量。这里的控制允许 $\delta$ 在固定 $D_0,K_0$ 后取得很小。

## 插入一枚伙伴的投影

先给一条桥指定首槽 $i$，另一端为伙伴 $y$，其余 $m$ 条桥暂按原编号。取任意绝对值至多一的测试 $F_{iy}$，对 $m$ 条桥只读端点，允许对前 $m-n_*$ 条再读全部资料。对每个 $T$，在指标段
$$
              m-n_T<j\le m-n_T/2
$$
中至少有 $c_0 n_T$ 个预定编号 $j$，其第二端 $z$ 与 $y$ 在测试中可交换，即在第 $j$ 对取值 $(w,z)$ 时，
$$
        F_{iy}(\ldots,(w,z),\ldots)=F_{iz}(\ldots,(w,y),\ldots).
$$
若需要可逐桥反向。以 $I_T$ 记这些编号，固定 $c_0>0$，各 $I_T$ 互不相交。全篇估计对测试和这些选择一致。

置 $F_{iy,l}=\mathbb E[F_{iy}\mid\mathcal F_l]$，
$f^T_i(y)=F_{iy,m-n_T}$。令 $D^T_{iy}$ 为表
$$
 p^T(e)D^T_{iy}(e)=\frac1{|I_T|}\sum_{j\in I_T}
   \mathbb E[\mathbf1_{\{Y_j=e\}}(F_{iy,j}-F_{iy,j-1})
                                         \mid\mathcal F_{m-n_T}] ,
$$
在零概率处置零。由条件 Cauchy，
$$
   \sum_e p^T(e)|D^T_{iy}(e)|^2
       \le\frac{C}{n_T} L^T_{iy},\quad
 L^T_{iy}=\sum_{j\in I_T}
       \mathbb E[(F_{iy,j}-F_{iy,j-1})^2\mid\mathcal F_{m-n_T}],
       \qquad
    L^T_{iy}\le1,\quad \sum_T\mathbb E L^T_{iy}\le1 .                \tag{8}
$$
后两式是鞅差的正交性。最后一式保留了不同延迟使用不交指标段这一点。

对 $p^T(w,y),p^T(w,z)>0$ 有
$$
 |f^T_i(y)-f^T_i(z)|
   \le |D^T_{iy}(w,z)|+|D^T_{iz}(w,y)|
                         +2\theta_T(w,z)+2\theta_T(w,y).             \tag{9}
$$
给出换位时保留真实路径依赖的细节。将第 $j$ 个位置直接设成 $e$，对其余各条桥按给定 $\mathcal F_{m-n_T}$ 后的联合边缘取测试期望，得 $G_{iy,j}(e)$。测试不读第 $j$ 条自身路径。若改为在原测试前乘 $\mathbf1_{\{Y_j=e\}}$，再按同一早期资料取期望，与 $p^T(e)G_{iy,j}(e)$ 的差至多为 $p^T(e)\theta_T(e)$。事实上给定其余 $m-1$ 条完整路径，第 $j$ 个端点对的条件律由交换性正是把这些路径按序先读所得的下一对预测律。给定早期资料后，其分布等于 $p_{m-1}$。对含 $F_{iy,j-1}$ 的项，以 $p^T$ 换掉 $p_{j-1}$ 的同类费用也至多 $p^T(e)\theta_T(e)$，由鞅性。于是 $D^T_{iy}(e)$ 与 $|I_T|^{-1}\sum_j G_{iy,j}(e)-f^T_i(y)$ 相差至多 $2\theta_T(e)$。因 $G_{iy,j}(w,z)=G_{iz,j}(w,y)$ 即得 (9)。没有假设给定一对端点以后剩余路径的律不变。

## 用行重叠消去伙伴

以下在 $p_m$ 的边缘 $u=u_m$ 的支撑上计算。令 $h_y=\sum_zW_*(y,z)/u_y$。由 (8)、(9) 及共同边的定义，
$$
 \begin{aligned}
     &\sum_{y,z}W_*(y,z)|f^T_i(y)-f^T_i(z)|^2\le C(n_T^{-1}+\delta^2),\\
     &h_y\,|f^T_i(y)-u f^T_i|^2
       \le C\left[n_T^{-1}+\delta^2+\operatorname{Var}_u f^T_i
                              +Z^T_i(y)/u_y\right],\\
     &Z^T_i(y)=
       \sum_{w,z\ {\rm 保留}}u_z p^T(w,y)|D^T_{iz}(w,y)|^2 .
 \end{aligned}                                                     \tag{10}
$$
确实按 $W_*$ 积分 (9) 的平方。第一项在固定 $y$ 时用最小值中的 $u_y p_m(w,z)$ 及 $p_m\le2p^T$，得到 $C u_y/n_T$。第二项则用 $u_z p_m(w,y)$，在固定 $y$ 时得 $C Z^T_i(y)$，对全部 $y$ 求和至多 $C/n_T$。替换 $f^T_i(z)$ 为 $u f^T_i$ 的费用用 $W_*(y,z)\le u_yu_z$ 即可。

由 (1) 和 $W_*$ 的构造，给定任意小的 $\epsilon>0$，可选 $a_0>0$、$D_0,K_0$ 充分大和 $\delta>0$ 充分小，使得除了平均概率至多 $\epsilon$ 的记录外，
$$
     u\{h_y<a_0\}<\epsilon,\qquad
                   \sup_{i,T}\operatorname{Var}_u f^T_i<\epsilon .
                                                                    \tag{11}
$$
具体按[转移重叠到自适应测试](../continuation/hidden/mix.md#从转移重叠到自适应测试)，先以 $\epsilon$ 控制一对独立取点处函数值的分离概率，选充分小的固定分割质量门槛。由 (1) 在去掉小例外后每个达门槛的分割有统一跨越下界。使 $W_*$ 的总损失小于该下界的一半。若低 $h_y$ 集合有质量至少 $\epsilon$，其中点的单点质量可以先限制在小于 $\epsilon/2$。确实由 (3) 及主窗 $\max\pi_i\lesssim R^{-3}$，$\max u_y$ 依概率趋零。于是可在该集合中取到质量介于 $\epsilon/2$ 和 $\epsilon$ 的子集，与跨越下界矛盾。若方差至少 $\epsilon$，在 $[-1,1]$ 中有一段长度下界仅依赖 $\epsilon$ 的门槛，两侧各有仅依赖 $\epsilon$ 的正质量。按门槛积分跨越量，与 (10) 第一式及 Cauchy 矛盾。$\delta$ 可在选好跨越下界后取小，且 $n_T\ge A\to\infty$。这些论证同时覆盖全部测试。

在 $h_y\ge a_0$ 上必有 $\pi_y/u_y\le D_0$。由 $Q^T(i,y)\le2T\pi_i\pi_y$ 及 (8)，
$$
 \begin{aligned}
  &\mathbb E\sum_T\sum_{i,y:h_y\ge a_0}
                 Q^T(i,y) Z^T_i(y)/u_y\\
       &\qquad\le C D_0^2\sum_T(T/n_T)\sum_{i,z}\pi_i\pi_z
                                             \mathbb E L^T_{iz}
            \le C D_0^2/A .                                        \tag{12}
 \end{aligned}
$$
这里一个 $D_0$ 用在 $y$，另一个用在 $Z$ 求和中保留的 $z$。若逐个密度级分别丢掉 $L^T_{iz}$，将会多付级数的总个数。

由 (4)、(3)，$\sum_T Q^T$ 在平均绝对质量趋近 $p_m$，故删去 (11) 的例外记录和低 $h_y$ 集合在总费用上只需 $2\epsilon+o(1)$。由 (10)–(12) 其余部分的误差也可以任意小。说明参数顺序的一点细节。先只使低 $h_y$ 集合和总例外小于所需，确定 $a_0$。再以远小于 $a_0$ 的任意方差门槛重复分割选择，可重新放大 $D_0,K_0$，缩小 $\delta$，使 (10) 中除 $Z^T_i(y)/u_y$ 外的项除以 $a_0$ 后任意小。最后 (12) 用 $A\to\infty$。一次误差由二次误差作 Cauchy。如此得到
$$
  \tau\sum_m\mathbb E\sum_{T,i,y}
           Q^T(i,y)|f^T_i(y)-u_{m-n_T} f^T_i|\to0 .                \tag{13}
$$
在末式中已用 (7) 把 $u_m$ 换为 $u_{m-n_T}$，乘子总质量在一次平均趋一。

## 换位

固定任一 $l_0$ 在 $[m-n_*-L,m-n_*]$ 内。按给定 $m$ 条桥再取一对 $Y_{m+1}=(i,y)$，测试为 $F_{iy}$。有
$$
  \boxed{\quad
  \tau\sum_m\left|
       \mathbb E F_{Y_{m+1}}-
       \mathbb E\sum_{i,y}u_{l_0}(i)u_{l_0}(y) F_{iy}
             \right|\to0 .
  \quad}                                                           \tag{14}
$$
确实先取 $p_m$ 预测，换成 $\sum_T Q^T$ 后按各自早期资料取期望，得 $f^T_i(y)$。按 (13) 把 $y$ 独立取成 $u_{m-n_T}$。由于 $Q^T$ 和该边缘都只依赖早期资料，此时可将 $f^T_i$ 换回原测试 $F_{i\cdot}$。再用 (7) 将该边缘换成 $u_{l_0}$，用 (4) 合回 $p_m$，对原有的伙伴位置求和后第一端边缘为 $u_m$，最后也换成 $u_{l_0}$。全程的估计对 $m$ 逐个所选的测试一致，因而也可在绝对值内先逐个取上确界。

回到带计数标签。由[标签计数](append.md#用于多组标签)，在 $J'$ 上除去一致趋零的概率，各块计数都至少 $c_1/\tau$，总计数 $q$ 在某个 $I_R$，且每个 $q$ 的积分权至多 $C_{J'}\tau$。后者由总强度 $s$ 的有界推前密度和 Poisson 积分。给定计数及块号，完整有向桥表仍是 $\mathcal P_q$。以趋一的概率，指定的 $L$ 个槽位来自 $L$ 条不同的真实桥，因为给定完整的桥表以后，同块的异类首槽来自同一对的概率为该块计数的倒数。同一实色块中两槽来自同一对的概率为该块端点数减一的倒数。同类复槽本来就来自不同对。

把这 $L$ 条排在最后，指定端各为该条第一端。在其余编号的最后 $n_*+2L$ 条中循环安排各需用的块，使每段长度至少 $A/2$ 的连续编号中各块都有固定正比例。各块计数充足，且编号可任意安排。对未指定槽位独立均匀插排后取测试期望，因而最后一条的伙伴与本块中同类的未指定槽位可交换。对平面块只须按伙伴的类别选择这些编号的方向，对实色块任定一端即可。

以[前缀比较 (4)](append.md#固定总数下的预测律)把 $\mathcal P_q$ 换为本块 $\mathcal P_M$ 的前 $q$ 条，依次对 $m=q-1,\dots,q-L$ 用 (14)，统一冻结在 $l_0=q-L-n_*$。换好的一对已经按 $u_{l_0}^{\otimes 2}$ 求和，只给测试增加早期资料，仍保留下一条所需的伙伴换位对称。对每一步用同一块的平均上界，所跳过的少数块边界按计数权舍去。所得 $2L$ 个端点在给定前 $q-L$ 条桥后按同一边缘独立取，指定位置可任意置换而不改律。由此得 (2)。

这一证明只在标签的最终读出上用置换，没有把 $n_*$ 条完整桥表换成独立桥。对 (1) 的实质要求也仍保留。若大量端点只向相对边缘极稀疏的集合转移，则行重叠可能很小，即使按原端点对概率检查的每个固定质量分割都有跨越下界。
