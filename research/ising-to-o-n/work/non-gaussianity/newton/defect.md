# 保留内窗的条件亏损可越过二荷纪录指数二

**研究推导，待复核。** 在[分开两个角平面](../arrival/planes.md)的比较中，用第一平面同号四点的**亏损矩阵**投影。它既受普通二点逐项控制，又受朝内窗的两枚普通腿的乘积控制。这样能同时保留近点对求和的改进与远点对的两访，不产生两桥各访一次的项。代价是只控制一访中带这份条件亏损的部分。

## 结论

三维最近邻零场铁磁单位球面模型，任意固定有限 $N\ge4$。在[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 先取周期热力学极限。用 $z=s^1+\mathrm i s^2$，$g_l=\langle z_0\bar z_{le_1}\rangle$，$b_l^2=\langle z_0^2\bar z_{le_1}^2\rangle$，$X_l=\sum_{i\in Q_l}\langle z_0\bar z_i\rangle$。设 $r\le s$ 是充分大的二进半径，$s/r$ 足够大，且
$$
 b_l\le C_0(r/l)^\rho b_r\quad(1\le l\le r),\qquad
 X_s\le C_1s^3g_s,\qquad 3/2<\rho<12/5 .
$$
置 $u=g_s/g_r$、$v=b_s/b_r$。取[内外磁窗](../arrival/distant.md#内外磁窗)，$\lambda$ 为 $Q_r$ 上的均匀概率，$F$ 为 $Q_{Cr}$ 上均匀概率除以 $\sqrt{g_r}$，$W$ 为 $3s e_1+Q_{\delta s}$ 上均匀概率除以 $\sqrt{g_s}$。$C$ 充分大，$\delta$ 固定充分小。

在大偶周期图上给定两个正交角平面 $A,B$ 各点的半径和余轴，条件角图独立。每块实际复读数为该块两个实坐标的复组合，实色读数另乘 $\sqrt2$。写 $G_A,G_B$ 为条件普通核，$L_A=G_A(F,F)$，$L_B=G_B(W,W)$，$P_i=\lambda_iG_B(i,W)$。定义
$$
 K^A_{ij}=G_A(i,F)G_A(j,F)-\tfrac12\langle z_i z_j\bar z_F^2\rangle_A ,
$$
其中括号只对 $A$ 积分。对每个足够大的固定整数 $p$，置 $\theta=(p-2)/(p-1)$。有
$$
 \boxed{\quad
   \limsup_{\rm vol}\mathbb E\frac{K^A(P,P)}{(1+L_A)(1+L_B)}
                        \lesssim_p b_r^2 v^{\theta/2}.
 \quad}                                                           \tag{1}
$$
还可把 $F$ 换成按已给资料选出的 $0\le F'\le F$，分母仍用原窗。以下所有隐常数可依赖固定的纪录常数、指数、模型和窗参数，均不依赖半径。

左侧的含义可用一访解释。令
$$
  \Delta_i=
  1-\frac{\langle z_i\bar z_F|z_F|^2\rangle_A}
           {2G_A(i,F)L_A},\qquad 0\le\Delta_i\le1 ,
$$
分母零时取零。则
$$
 \begin{aligned}
   &\lim_{\rm vol}\mathbb E G_A(P,F)
           =\int T(\lambda)\,d\mu_{FW}\gtrsim b_r\sqrt u,\\
   &\limsup_{\rm vol}\mathbb E\sum_i P_i G_A(i,F)L_A\Delta_i
                       \lesssim_p b_r v^{\theta/4}.                \tag{2}
 \end{aligned}
$$
第一行桥质量按有限图一访式取极限。若第二行左侧至少是第一行的固定正比例，即得 $b_s\gtrsim_p b_r(g_s/g_r)^{2/\theta}$，可令 $2/\theta$ 任意接近二。反过来，若某列有 $v=o(u^{2+\eta})$，$\eta>0$，则在按 $P_i G_A(i,F)$ 联合加权的振幅和位置下，$L_A\Delta_i$ 的均值必须趋零。这里的 $\Delta_i$ 是给定半径的混合亏损，物理图的四点 Wick 条件没有直接给出这种结论。

## 确定角图的两个上界

在固定半径的零场铁磁 XY 图中，省略 $A$ 下标。对任意非负窗 $F$ 有
$$
   K\succeq0,\qquad
   0\le K_{ij}\le \min\{G(i,j)G(F,F),\ G(i,F)G(j,F)\}.                \tag{3}
$$
半正定性由[一访矩阵](../traceaxis/active.md#一访的矩阵)以 $F$ 作固定反号源。最后一个上界由角矩非负。另两项可在[双定向数的四外腿恒等式 (2)–(3)](../../switch/identity.md#四个外腿)中同时读出。取四枚标签为 $i,j,k,l$，$P=ij|kl$，另两配对为 $Q,R$，则
$$
  0\le G_{ik}G_{jl}+G_{il}G_{jk}-\langle z_i z_j\bar z_k\bar z_l\rangle
      =2[n_P W_P]\le2[n_Q n_R]=2G_{ij}G_{kl}.
$$
式中定向数两项另乘共同的四腿半径积。中间的不等式逐图成立，因为
$n_P W_P=(W_Q+W_R)W_P\le (W_P+W_R)(W_P+W_Q)$。乘 $F_k F_l/2$ 求和得 (3)，也给 $K$ 对 $F$ 逐项单调。所有位置允许重合。

## 两平面的交叉使用

令
$$
 d^A_{ij}=G_A(i,F)G_A(j,F)-K^A_{ij},\qquad
 d^B_{ij}=\tfrac12\langle z_i z_j\bar z_W^2\rangle_B .
$$
按[一条桥的两处切口](../arrival/planes.md#有限图)，
$$
 \begin{aligned}
 B_{ij}&=\mathbb E G_A(i,j) G_B(i,j)=\tfrac12\langle z_i^2\bar z_j^2\rangle,\\
 D^F_{ij}&=\mathbb E d^A_{ij}G_B(i,j)=\tfrac12\int T_iT_j\,d\mu_{FF},\\
 D^W_{ij}&=\mathbb E G_A(i,j)d^B_{ij}=\tfrac12\int T_iT_j\,d\mu_{WW}.
 \end{aligned}
$$
记 $H_{ij}=K^A_{ij}/(1+L_A)$。由 (3) 和[双角度逐点比较](../arrival/apart.md#有限图上保留位置对)，
$$
 0\le H_{ij}\le G_A(i,j),\qquad
 H_{ij}\le\sqrt{2d^A_{ij}G_A(i,j)}+2d^A_{ij}.
$$
故 $\mathbb E H_{ij}d^B_{ij}\le D^W_{ij}$，且
$\mathbb E H_{ij}G_B(i,j)\le\sqrt{2D^F_{ij}B_{ij}}+2D^F_{ij}$。将同一双角比较用于 $G_B(i,W)G_B(j,W)/(1+L_B)$，对任何点对集 $E$ 写 $\Sigma$ 表按 $\lambda_i\lambda_j$ 在 $E$ 上求和。两次 Cauchy 后得
$$
 \Sigma\,\mathbb E\frac{H_{ij}G_B(i,W)G_B(j,W)}{1+L_B}
    \lesssim (\Sigma D^W)^{1/2}
       \{(\Sigma D^F\,\Sigma B)^{1/4}+(\Sigma D^F)^{1/2}\}
                +\Sigma D^W .                                    \tag{4}
$$
$F'$ 的版本直接按 (3) 后的单调性。

## 距离合计

取 $E$ 为 $l\le1\vee |i-j|_\infty<2l$ 的二进壳，$t=l/r$，$\sigma=3-\rho-3/p$。由[外桥和内桥的胞时间高矩](../arrival/planes.md#内外尺度)及[轴向上界](../arrival/apart.md#按距离合计)，取热力学上极限后
$$
 \Sigma B\lesssim b_r^2 t^{3-2\rho},\qquad
 \Sigma D^F\lesssim_p b_r^2 t^\sigma,\qquad
 \Sigma D^W\lesssim_p b_r^2 v^\theta t^\sigma.
$$
这些上界在双平面比较引入 $v\le u$ 或两桥项以前就成立。代入 (4) 后最小的距离幂为
$$
             (3\sigma+3-2\rho)/4=3-5\rho/4-9/(4p).
$$
它在 $p$ 充分大时严格为正。按距离合计，用 $v\le1$ 即得 (1)。

(2) 第一行由按实色拼接的一访和[内外一访下界](../arrival/apart.md#从外窗出发后在内盒的访问矩)。第二行的非负和就是 $K^A(P,F)$。按 (3) 作 Cauchy，$K^A(F,F)\le L_A^2$。于是只需 $\mathbb E(1+L_A)(1+L_B)L_A^2$ 有界，由条件 Jensen 及原磁窗固定高矩可得。

尚缺 (2) 的正比例下界。若直接以 $G_A(i,F)G_A(j,F)$ 代替 $K^A_{ij}$，则 (3) 的普通二点上界可能失效，例如两点在两个不连通分量而窗在两分量均有正权。这正是 (4) 中保留 $D^W$ 的一步。
