# 给定振幅后的两端减弱和偶压强

**有限图推导，待复核。** [同振幅双后验](../erasure/common.md)中，实场比较会遇到一段无场环在给定全振幅后几乎完全传号。下文给出该情形的两个必要条件。两端各自降到任意固定比例仍须近乎完全传号。另一方面，在两端不读号的偶权下条件偶压强的尾已经有两倍的一臂幂。两项可用同一份振幅。这里不把偶压强直接当作两端传号率的平方。

## 有限图上的两类量

先取零场铁磁 Ising 自旋 $\sigma$，配分为 $Z(h)$，场为任意实向量 $h$，零场平均用尖括号。给定两组非负场 $h,k$，可重叠。定义
$$
  \begin{aligned}
    D(h,k)&=\log Z(h+k)-\log Z(h-k),\\
    T(h,k)&=\frac{\langle\sinh(h\cdot\sigma)\sinh(k\cdot\sigma)\rangle}
                       {\langle\cosh(h\cdot\sigma)\cosh(k\cdot\sigma)\rangle}
                  =\tanh(D(h,k)/2),\\
    H(h,k)&=\frac{\langle\cosh(h\cdot\sigma)\cosh(k\cdot\sigma)\rangle}
                      {\langle\cosh(h\cdot\sigma)\rangle
                       \langle\cosh(k\cdot\sigma)\rangle}-1 .
  \end{aligned}
$$
$T$ 是把两端各接为一枚公平号后的关联，$H$ 则由零场 Griffiths 不等式非负。$D$ 分别对两组参数递增、凹，且在任一组为零时为零。特别 $0\le\lambda,\mu\le1$ 时
$$
   \boxed{\qquad
     D(\lambda h,\mu k)\ge\lambda\mu D(h,k),\qquad
     D(h+h',k)\le D(h,k)+D(h',k)\quad (h'\ge0).
          \qquad}                                                   \tag{1}
$$
确实，对 $h$ 的梯度为 $m(h+k)-m(h-k)\ge0$，Hessian 为 $C(h+k)-C(h-k)$，$m,C$ 表 Ising 均值和协方差。由[绝对场比较](../../continuity/scalar-phase/positive.md)它负半定且逐项非正。沿 $h'$ 积分即得次可加性。全局翻号说明 $D$ 对称，再分别用凹性得到第一式。另有 $H$ 逐坐标递增。以对 $h_i$ 的导数为例，$\partial_{h_i}\log(1+H)$ 是有、无第二枚端号时第一端号与 $\sigma_i$ 的二点差。加入第二枚端号即补一组非负边，故差非负。

现在将有限零场自由 XY 图上一轴写成 $Y_i=r_i\sigma_i$，$0\le r_i\le1$。给定 $r$ 后取该轴的符号 Ising 图。设 $u,v$ 是确定非负端权，写
$$
      T_r=T(ru,rv),\qquad H_r=H(ru,rv),\qquad
       L=u^{\mathsf T}\langle XX^{\mathsf T}\rangle_{u+v}v ,
$$
$X$ 为另一轴，最后的期望在原 XY 图上加 $Y_{u+v}$ 场，$L$ 为相对角曲率。以 $P$ 表未加场的真实振幅律，以 $Q$ 表给它乘
$$
  A_r B_r=\langle\cosh(Y_u)\rangle_r\langle\cosh(Y_v)\rangle_r
$$
再归一的律，尖括号下标表示固定振幅。则
$$
  \boxed{\qquad
       E_P T_r\le \tanh\!\left(\tfrac12\log\frac{F(1)}{F(-1)}\right),
       \qquad E_Q H_r\le \frac{F(1)+F(-1)}{2F(0)}-1
                                 \le\cosh(2L)-1 .
         \qquad}                                                    \tag{2}
$$
这里 $F(\cos\theta)$ 是两组端权在 XY 上定相差 $\theta$ 的配分。第二式使用下述加权形式，因 $H_r$ 随内边改变未必递增。

由[振幅正关联](../../switch/observation.md#振幅的偏序)，$A_r,B_r$ 各自随 $r$ 递增，且 $E_P A_r B_r\ge E_P A_r E_P B_r$。$T_r$ 也是递增函数，故 $E_P T_r\le E_Q T_r$。再给 $P$ 乘
$$
        W_r=\langle\cosh(Y_u)\cosh(Y_v)\rangle_r
                         =A_r B_r(1+H_r)
$$
并归一，记为 $Q_2$。此时
$$
      E_P T_r\le E_{Q_2}T_r=\frac{F(1)-F(-1)}{F(1)+F(-1)},\qquad
      E_Q H_r=\frac{E_P W_r}{E_P A_r B_r}-1 .
$$
$W_r$ 由正展开递增。由[两源相对角压强](../../lee/phase/angle.md#定理)，$F(0)/Z(0)\le E_P A_r E_P B_r$，此处 $Z(0)$ 表原 XY 零场配分。再用[相对角零点乘积](../../lee/phase/angle.md#相对转角的零点)，$F(t)/F(0)$ 是 $\prod_j(1+a_j t)$ 的极限，$a_j\ge0$ 且 $\limsup\sum a_j\le2L$。只保留偶次即得 (2) 的末项。

特别，给定 $0<\lambda_0,\mu_0,\eta<1$，取 $t\in(0,1)$，$d_0=2\lambda_0\mu_0\operatorname{artanh}t$。按 $Q_2$ 抽取一份振幅，有
$$
 \begin{aligned}
 P(T_r>t)&\le Q_2(T_r>t)\\
    &\le (1+\eta^{-1})(\cosh(2L)-1)\\
    &\quad+ Q_2\left(
       \begin{array}{c}
          \text{对所有 }\lambda\in[\lambda_0,1],\ \mu\in[\mu_0,1],\\
          D(\lambda ru,\mu rv)>d_0,\quad H(\lambda ru,\mu rv)\le\eta
       \end{array}\right).
 \end{aligned}                                                       \tag{3}
$$
第一步仍用 $W_r$ 递增。第二步用 $Q_2(H_r>\eta)\le(1+\eta^{-1})E_Q H_r$，再用 (1) 和 $H$ 只对端场的单调性。若只要控制一个方向，$Q_2$ 还可以换成把两端都钉在正 $Y$ 轴的振幅律 $Q_{++}$，因为后者是给 $Q_2$ 乘 $1+T_r$ 再归一，所以偶项代价至多多一倍，且 $Q_{++}(T_r>t)\ge Q_2(T_r>t)$。用 $Q_{++}$ 时，(3) 的第一项仍可上盖真实振幅中外沿边界不齐的情形，详见下节。

## 环中只需排除一类记录

取[共同实场比较](../erasure/ratio.md#给定真实外号的振幅)使用的完整环 $Q_v\setminus Q_{u-1}$，$v\ge8u$。暂以 $u,v$ 表半径，两沿最外一格均不计入以下内部图。把内沿跨边和外沿跨边在内部各点的耦合和分别记作 $h,k$。令 $(D_r,T_r,H_r)$ 用内图和端权 $h,k$。由最外一格的全正 $Y=1$ 产生的内图振幅律正是 $Q_{++}$。给定环外和两沿的全部振幅、允许外面的真实 $Y$ 号已知时，实际的内图振幅律仍被 $Q_{++}$ 随机支配。这里不预先固定外部 $X$ 号。证明见[全正参考律比较 (5)](../erasure/ratio.md#给定真实外号的振幅)。两沿振幅升至一只增大端权，原来固定振幅下两沿各自合并后的符号关联 $\tau(u,v)$ 至多为 $T_r$。所以对 (3) 左侧可以直接取这一条件下的 $\Pr(\tau(u,v)>t)$，右侧取 $Q_{++}$ 的版本。若有[标准柱曲率界](../../os/vector/twist.md#把三维环带压到一个标准柱体)，按[小接线](../smoothing/pin.md)有 $L\le C(u/v)^\gamma$，$\gamma>1/2$，右侧偶项为 $O_\eta((u/v)^{2\gamma})$。尤其这项已严格胜过一次。

有一种只检验**固定比例**的充分条件可以不付各层的偶项。仍假设标准柱曲率界。令 $c\ge8$ 为整数，每个 $u$ 只取 $v=cu$。若 $Q_{++}$ 下 $D_r$ 随 $u$ 一致紧，则对每个 $p>0$，有 $C_p<\infty$，使对每个 $b\ge8$，
$$
     \boxed{\quad
        E[\tau(u,\lfloor bu\rfloor)^{k_p}\mid
                    \text{环外及两沿振幅}]\le C_p b^{-p}
             \quad}                                                \tag{4}
$$
其中 $k_p$ 为某个固定正整数。条件可包括外侧的真实 $Y$ 号。这里的一致紧性也只需用固定的 $\lambda_0,\mu_0>0$ 计算降低后的 $D(\lambda_0 rh,\mu_0 rk)$，仍按未降低的 $Q_{++}$ 抽样，等价性由 (1) 及单调性得到。

事实上由一致紧性，
$$
        \sup_u E_{Q_{++}}T_r^l\longrightarrow0\qquad(l\to\infty).
$$
先在 $D_r\le M$ 上用 $\tanh(M/2)^l$，再送 $M\to\infty$。取 $k_p$ 使上式至多 $(2c)^{-p}$。在大环内取内半径 $(2c)^j u$ 的互不交子环，各取比例 $c$，可取至少 $\lfloor\log_{2c} b\rfloor$ 个。由[交比的串接](../channel/sign.md#从单色两端到接线关联)，大环 $\tau$ 不超过全部子环 $\tau$ 的乘积。每次给出一只子环以外及该环两沿的振幅，以上述 $Q_{++}$ 上界消去这一因子，逐个消去即得 (4)。用 Markov 可同样上界 $\Pr(\tau>1/2)$，只多 $2^{k_p}$。

## 只读振幅的相对熵

令 $Q_{+-}$ 是同一环的两沿分别钉 $Y=1,-1$，内图振幅边缘。若 $F$ 按上节的内图及端权，则
$$
      \log\frac{dQ_{++}}{dQ_{+-}}(r)
                   =D_r-\log\frac{F(1)}{F(-1)} .
$$
这是积分两色符号的直接结果。每个固定比例环上，末项由[反向相位估计](../../walsh/finite/opposite.md)及柱曲率界一致有界。故 (4) 的紧性条件等价于 $Q_{++}$ 相对 $Q_{+-}$ 的一致绝对连续性，即任意序列事件在 $Q_{+-}$ 下概率趋零时，在 $Q_{++}$ 下概率也趋零。确实在密度比不超过 $M$ 的部分只乘 $M$，而密度比大于 $M$ 的集合在 $Q_{+-}$ 下概率不超过 $1/M$。更强的一阶矩有精确式
$$
           E_{Q_{++}}D_r
                =\log\frac{F(1)}{F(-1)}
                           +D_{\rm KL}(Q_{++}\Vert Q_{+-}).
$$
这里没有证明振幅律的一致绝对连续性。若只用 $E_{Q_{++}} e^{-D_r}=F(-1)/F(1)$ 的下界，不能排除 $D_r$ 以正概率发散。

## 两个分区同时传号

固定一张无场 Ising 图和两组非负端权 $h,k$。独立抽取两份符号 $\sigma,\tau$，令 $U,V$ 分别为一致和分歧点。写 $a=(\sigma+\tau)/2,\ d=(\sigma-\tau)/2$。给定分区后，$a,d$ 分别在 $U,V$ 上为独立的双倍边强 Ising。给这张无标分区再加权
$$
   \left\langle\cosh(h\cdot a)\cosh(k\cdot a)\mid U,V\right\rangle
   \left\langle\cosh(h\cdot d)\cosh(k\cdot d)\mid U,V\right\rangle .
$$
两层各加两枚独立公平端号，分别用 $h,k$ 接入，条件分区给定后按加权的模型取 FK 开闭。则
$$
       \boxed{\quad
         \Pr(\text{两个分区中各自的两枚端号均连通})
                           =\frac{H(h,k)}{2+H(h,k)} .
       \quad}                                                       \tag{5}
$$
确实，给定分区后两份条件连接率分别是 $T_U,T_V$，其权恰是各自分母。分子平均为
$$
 E\big[\sinh(h\cdot a)\sinh(k\cdot a)
        \sinh(h\cdot d)\sinh(k\cdot d)\big]
      =\tfrac12\operatorname{Cov}(\cosh(h\cdot\sigma),\cosh(k\cdot\sigma)).
$$
这是两枚差相乘，用 $\cosh(h\cdot\sigma)-\cosh(h\cdot\tau)=2\sinh(h\cdot a)\sinh(h\cdot d)$。分母用两枚和相乘，得 $\langle\cosh(h\cdot\sigma)\rangle\langle\cosh(k\cdot\sigma)\rangle (1+H/2)$。此加权分区等价于在两份独立样本中，每端先独立选择一份，在该份加这端的 $\cosh$ 权，再统一归一。并非先固定选择后分别归一再平均。

在 XY 中按 $Q_2$ 再抽上述试验，由 (2) 有
$$
      E_{Q_2}\frac{H_r}{2+H_r}
               \le E_Q H_r\le\cosh(2L)-1.
$$
按 $Q_{++}$ 抽时仍只多一倍。故两端都用降低后的 $h,k$ 计算 (5)，但抽振幅时沿用未降低的 $Q_{++}$，仍有这一上界。尚未去掉 (5) 的分区权。

对未改的无场符号律，设 $A,B$ 为两端，$|f_1|,|f_2|,|g_1|,|g_2|\le1$，$f_i$ 只读 $A$，$g_i$ 只读 $B$，都对各自全部符号反号为奇。则
$$
 \left|\det\left(\langle f_i g_j\rangle\right)_{i,j=1}^2\right|
      \le 2\Pr\left(
           \begin{array}{c}
          U,V\text{ 的无场双倍边强 FK 图中}\\
          \text{各有一条从 }A\text{ 到 }B\text{ 的路}
           \end{array}\right).
$$
行列式等于两倍样本下
$$
 \tfrac12 E\big[(f_1(\sigma)f_2(\tau)-f_2(\sigma)f_1(\tau))
                (g_1(\sigma)g_2(\tau)-g_2(\sigma)g_1(\tau))\big] .
$$
每个差因子在单独对 $V$ 反号时变号，这是交换两份。在单独对 $U$ 反号时也变号，这是交换后两份同时反号。故若有一色无路，在其中只翻碰第一端的簇号即消去条件平均，余下模至多二。此处条件符号律已知时，四个函数可以看过该律再选。对奇号词还有[不用分区改权的界](minor.md#同一符号图的子式)。
