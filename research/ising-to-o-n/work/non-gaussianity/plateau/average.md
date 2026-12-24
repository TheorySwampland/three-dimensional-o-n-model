# 固定一枚真空圈再平均普通桥的接触

**研究推导，待复核。** 用[一次缝合](seam.md)及[给定整桥的接触预测](spoke.md)的 W、三维周期磁化率端点 $\beta_*$、固定有限 $N\ge3$、可积二荷纪录、牛顿平台。设 $b_R/g_R\to\zeta>0$。[全部单线系数](../paint/star.md#结论)使 $D_1=0$，由[自返归约](return.md)有 $M=\vartheta J$。本页只在最后把接触换回普通桥质量时需要 $\vartheta>0$。

取非零非负光滑紧支窗 $f$，$G(f,f)=1$，$p=Gf$，所有普通桥的两端均用 $f_R$ 和实腿 $\sqrt2 s^1$。按[一枚真空圈的单位](seam.md#抽样与结论)记 $d\Omega_0(\lambda)$ 为原图指定一枚圈的测度，含 $\theta=N/2$，不先加时间权。随后在扣除该圈的平方半径 $q_\lambda$ 上开 $k$ 条共图普通桥，记

$$
        d\Omega_k=d\Omega_0(\lambda)d\Pi_k^{q_\lambda}.
$$

也可先开这 $k$ 条桥，再在剩余平方半径上抽无色圈表并对其中每个编号求和。沿用单圈时间 $x_\lambda(v)=m_R^{-1}\sum_i v(i/R)T_i^\lambda$ 及相遇量

$$
       C_a(w)=Y_R^{-1}\sum_i w(i/R)T_i^\lambda T_i^a,\quad
       V(w)=\vartheta\alpha x_\lambda(w p^2),\quad
       \overline C_k(w)=k^{-1}\sum_{a=1}^k C_a(w).
$$

$w$ 可取任意非负光滑紧支窗。选固定非负光滑紧支 $u$ 在 $\operatorname{supp}w$ 的邻域至少为一。置 $E_\epsilon=\{x_\lambda(u)>\epsilon\}$。

## 结论

有

$$
 \boxed{\quad
       \lim_{\epsilon\downarrow0}\limsup_{k\to\infty}\limsup_R
          \int_{E_\epsilon}|\overline C_k(w)-V(w)|^2\,d\Omega_k=0 .
        \quad}                                                       \tag{1}
$$

这里 $R$ 极限先取热力学。先固定 $k$，无需格距误差对桥数一致。特别在给定旧圈后记

$$
 \begin{aligned}
     W_R(\lambda;w)&=\int C_1(w)\,d\Pi_1^{q_\lambda},\\
     m_{k,R}(\lambda)&=\|\Pi_k^{q_\lambda}\|
          =\frac{\langle X(f)^{2k}\rangle_{q_\lambda}}{(2k-1)!!}
 \end{aligned}
$$

其中 $X$ 是在该半径上读的实际单轴磁场，仍按原图定标。对任意非负光滑紧支 $v$，

$$
 \boxed{\quad
    \lim_{\epsilon\downarrow0}\limsup_{k\to\infty}\limsup_R
       \int_{E_\epsilon} x_\lambda(v)
              |W_R(\lambda;w)-V(w)m_{k,R}(\lambda)|\,d\Omega_0=0 .
       \quad}                                                        \tag{2}
$$

下一页用[实根矩的极限](center.md)消去 $m_{k,R}$。

## 一条桥与同一枚圈的两次接触

对每个固定整数 $d\ge1$，有

$$
           \int x_\lambda(u) C_1(w)^d\,d\Omega_1\lesssim_d1 .         \tag{3}
$$

先在第一处相遇按[自返公式 (2)](seam.md#将圈插回一条路)拼回一条路。剩余 $d-1$ 个接触中的每一处，都在自返段内取一次时间、自返段外取一次时间，限制这两次的位置相同。另有一枚 $u$ 标记在自返段内。对所得全部时刻排序，每种次序有 $d$ 个重复的形式位置及一个只用一次的标记，共 $2d+1$ 个时刻。首个重复位置的两次出现包住 $u$，每个其余重复位置的两次出现之间必有首个重复位置的一次出现。故没有同编号自边。

任取 $s$ 个形式位置，其间的内边仍至多为 $2(s-1)$。若含 $u$ 则时刻数至多 $2s-1$。否则要有 $2s-1$ 条内边，必须所有选中位置的全部时刻构成一个连续段。若含首个重复位置，则必含 $u$，若不含首个，则不能同时包含其它任一重复位置的两次出现。两者都矛盾。

因此[自返矩 (4)、(5)](seam.md#有中间标记的同点自返矩)的逐图上界及最小生成树求和给格点总费用至多

$$
          C_d\,\frac{n^{d+1}g^{2d+1}}{Y_R^d m_R}
                         =C_d(g/b)^{2d+1}.
$$

这就给出 (3)，包括不同编号的标记落在同一格点的情形。$x_\lambda(u)$ 或 $C_1(w)$ 的任意固定额外幂次都可以放在 $x_\lambda(u)C_1(w)$ 偏置下读，因更多的时间因子由缝合后整路时间上控，用同一逐图论证或 Hölder 及[缝合以后的一致时间矩](seam.md#有中间标记的同点自返矩)即可。

特别对每个固定 $k$，在 $E_\epsilon$ 上涉及 $C_1(w)$ 或 $C_1(w)^2$ 的积分，可在读完圈和桥 $1$ 后撤去其余 $k-1$ 条未用的桥，格距误差趋零。确实新桥的质量是最后余图的一个固定磁矩，按[缝合后的余图强集中 (1)](seam.md#抽样与结论)在 $x_\lambda(u)C_1(w)$ 偏置下收敛到一，$E_\epsilon$ 允许除去时间权。可以同时乘额外的固定次普通时间、圈时间以及只读已有历史的有界筛选。若有两次不同编号的接触 $C_1(w)C_2(w)$，在 $E_\epsilon$ 下也能撤去其余未用桥。此时用同一集中定理保留桥 $2$，所乘的 $C_2(w)$ 的高矩由 (3) 和 Hölder 控制。具体在 $d\Omega_2$ 上先按上述单桥结论用高矩支配各自的固定次数，再用 Cauchy。这里仅对 $k$ 固定撤桥。

## 异编号交叉矩

记 $d\Lambda=\theta\mathcal L_*$ 为参考圈强度，$V_*(w)=\vartheta\alpha L(wp^2)$。写

$$
          I(w,z)=\int V_*(w)V_*(z)\,d\Lambda
               = \theta\vartheta^2\alpha^4
                    \iint w(x)p(x)^2 G(x-y)^2 p(y)^2z(y)\,dx\,dy .
$$

有

$$
                 \int C_1(w)C_2(z)\,d\Omega_2\ \longrightarrow\ I(w,z)
                                                                    \tag{4}
$$

对任意非负光滑紧支 $w,z$ 成立。对非对角的格点对，正是[交叉接触式 (3)](../paint/noise.md#用一枚真空圈连接两条桥)及 $M=\vartheta J$。在格点对角，读完两条桥后用 $\sum_\lambda (T_i^\lambda)^2\le1$ 即可，总代价至多

$$
             C Y_R^{-2}\int\sum_{i\in Q_{CR}} T_i^1T_i^2\,d\Pi_2
                                      \lesssim Y_R^{-1}\to0.
$$

两桥的接触二次测度没有极限对角质量，由[接触矩](../paint/density.md#极限的尖锐局部矩)或同图对角尾。

对混合项需要下界

$$
       \lim_{\epsilon\downarrow0}\liminf_R
               \int_{E_\epsilon} C_1(w)V(w)\,d\Omega_1
                    \ge I(w,w).                                     \tag{5}
$$

先把左侧第二个 $w$ 改成 $z$，两窗有正距，均支于 $u\ge1$ 的内区。用[自返段截断](return.md#自返段的截断)同一证明，取 $0\le\chi_\epsilon\le1$ 在 $[0,\epsilon]$ 为零，在 $[2\epsilon,\infty)$ 为一。则 (4) 加 $\chi_\epsilon(x_\lambda(u))$ 后，在先格距再送 $\epsilon\downarrow0$ 的极限仍是 $I(w,z)$。事实上标记间的两段有固定空间距离，轨迹紧性及接触的高矩足以截去时间过小部分。对固定 $\epsilon$，按[替换第二次相遇](return.md#只替换第二次相遇)先把桥 $1$ 与圈拼接，利用整桥给定的时段预测，再拆开，得

$$
   \int \chi_\epsilon(x_\lambda(u)) C_1(w) C_2(z)\,d\Omega_2
       =\int \chi_\epsilon(x_\lambda(u)) C_1(w)V(z)\,d\Omega_1+o(1).
$$

此处已知 $D_1=0$，没有用 $f$ 的支撑与两窗可分，所引文对端窗的分离只用于另一项的一次均值。放大 $\chi_\epsilon$ 至 $\mathbf1_{E_\epsilon}$ 即得分离窗的下界。将 $w$ 从下分成有限个支撑互离的非负光滑小窗，取互异窗的有序对相加，再用 $I$ 的局部可积密度穷竭对角以外的区域，得 (5)。

## 平均的二阶误差

将 (1) 展开。对固定 $\epsilon$，同编号项用 (3) 及撤桥，在格距上极限至多 $C/(\epsilon k)$。不同编号项用撤桥和 (4)，上极限至多 $(1-1/k)I(w,w)$。混合项在撤桥后用 (5) 取下界。纯 $V^2$ 不必先在给定圈后撤桥，只需放开截断，用[指定真空表的二访公式](../saturation/loop/palm.md#指定真空表)及额外桥质量趋一，得上极限至多 $I(w,w)$。于是送 $k\to\infty$ 再送 $\epsilon\downarrow0$，各项正好相消。

最后用任意 $|H_R(\lambda)|\le1$ 在 (1) 的平方前的差上配 $x_\lambda(v)H_R(\lambda)$。此因子的二阶范数由同一指定真空表公式上控，格距上极限不依赖固定的 $k$。含一次接触时可在 $E_\epsilon$ 上撤去未用的桥，后者的一次误差对 $H_R$ 一致。纯 $V$ 项须保留 $m_{k,R}$。选取条件差的符号便得 (2)。
