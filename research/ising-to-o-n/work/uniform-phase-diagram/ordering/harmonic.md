# 从割上净荷读出固定半径的增益

在有限圆周图上给每条无向边非负强度 $J_l$，允许把某些点锁到角零。取整数表 $q$，写
$$
             R(q)=\Big\langle\cos\Big(\sum_i q_i\theta_i\Big)\Big\rangle .
$$
本页将[单点符号增益 (8)](../../phase-diagram/quantile.md#五　固定振幅时不能丢掉的严格增益)用于圆周全部谐波、任意割及有场压强。这里取实角的 Fourier 系数，与[偏移下的电荷密度](flux.md)不同。以下为研究证明，待复核。

## 一条割

设 $S$ 中没有锁定点。$B=\sum_{l\in\partial_E S}J_l$ 只计恰有一个端点在 $S$ 中的边。置 $m=|\sum_{i\in S}q_i|$。若 $m\ge1$，则
$$
 \boxed{\quad
 \sum_{l\in\partial_E S}J_l\partial_{J_l}R(q)
       \ \ge\ H_m(B)R(q),\qquad
 H_m(B)=\left[\int_0^1 u^{m-1}
          \frac{I_0(B)^2}{I_0(u B)^2}\,du\right]^{-1}.
       \quad}                                                     \tag{1}
$$
$I_k$ 为第一类修正 Bessel 函数。有 $H_m(B)\ge m H_1(B)\ge m/I_0(B)^2$。若为符号图则把 $m$ 改成总荷的奇偶余数，将 $I_0$ 改成 $\cosh$，得到相同的结论。

将跨割强度同时乘 $u$，以 $Z(u),R_u$ 表示配分与读数。$Z^2 R'_u$ 是非负系数幂级数。事实上每个导数的协方差乘上 $Z^2$ 后，按两角之和与差取变量 $\theta=w+v,\theta'=w-v$，Haar 测度可这样生成，锁点的两角都锁零。两份插入差的乘积为
$$
   4\sin(q\cdot w)\sin(\nabla_l w)
       \sin(q\cdot v)\sin(\nabla_l v) .
$$
两份作用相加给 $2\cos(\nabla_j w)\cos(\nabla_j v)$ 乘相应耦合，逐边展开积分后是实数的平方。符号图见前引的符号证明。又由 $S$ 内整体转动，$Z(u)R_u$ 中次数至少为 $m$，因为每条跨割副本只能给一个单位的净荷。因此 $Z^2 R'_u$ 的最低可能次数为 $m-1$，且 $R_0=0$。

固定除 $S$ 内共同角以外的变量，跨割指数对共同角积分得 $I_0(u b)$，其中 $0\le b\le B$。$I_0(b)/I_0(u b)$ 对 $b$ 非降，可用 $\log I_0$ 非降凸。正混合给 $Z(1)/Z(u)\le I_0(B)/I_0(u B)$。符号时同时翻转即可。故
$$
     R_1=\int_0^1 R'_u\,du
            \le R'_1\int_0^1 u^{m-1} I_0(B)^2/I_0(uB)^2\,du .
$$
这证明 (1)。密度 $m u^{m-1}$ 比均匀律偏向大端，给出 $H_m$ 的比较。还可将任意多条割各乘非负系数再相加，只须在左侧按边计入总系数。

## 磁化与外场

设 $J_l=s r_i r_j$，$0\le r_i\le1$，取[接线盒](wired.md)及任意平稳半径律 $\lambda$。圆周图用上面的 $H_1$，符号图用其 $\cosh$ 版本。记
$$
    u_{\alpha,t}=\int_\alpha^t H_1(6s)\frac{ds}{s},
                  \qquad 0<\alpha<t.
$$
只取一个内点为 $S$，$q$ 在此处为一，其它全零。对其它边用导数非负，沿 $s$ 积分，乘本点半径，平均后送到全格得
$$
             \boxed{\quad M_t(\lambda)\ge e^{u_{\alpha,t}}
                                             M_\alpha(\lambda).\quad} \tag{2}
$$
接线点的体积比例趋零。对任意 $q$，将所有内点的单点割各取一半，增益因子为
$\exp(u_{\alpha,t}\sum_{i\ {\rm 内点}}|q_i|/2)$，符号仍取各点的奇偶余数。若非零荷只在无相邻点的一组内点上，因子中的 $1/2$ 可删去。

令 $F(x)=I_0(x)$ 或 $\cosh x$，定义
$$
       \widehat G_s(h)=G_s(\lambda;0,h)-\mathbb E_\lambda\log F(hr_0).
$$
这只扣去各点独立时的对数增量。则
$$
       \boxed{\quad \widehat G_t(h)\ge
                 \widehat G_\alpha\!\left(e^{u_{\alpha,t}/2}h\right)
                       \qquad(h\ge0).\quad}                        \tag{3}
$$
在有限盒先不给接线点加场。其余点上把独立因子除去后，外场的 Fourier 系数为 $I_k(h r_i)/I_0(h r_i)$，符号非平凡系数为 $\tanh(h r_i)$。对 $a\ge1$ 和 $z\ge0$，
$$
           \frac{I_k(a z)}{I_0(a z)}
                       \le a^{|k|}\frac{I_k(z)}{I_0(z)} .
$$
对 $k\ge0$，$z^{-k} I_k(z)$ 与 $I_0(z)$ 按 $z^2$ 的系数比是 $2^{-k}j!/(j+k)!$，随次数 $j$ 不增，将比值求导后两两合并即可。负指标用对称性。符号时用 $\tanh$ 在非负轴的凹性。按 $a=e^{u_{\alpha,t}/2}$ 展开，逐项使用上面的多点增益即得 (3)。给接线点补场及扣除其独立项在体极限无影响。

对于任意有限 $N\ge2$ 的球面模型，将原纯态在 $\alpha$ 抽得的任意一维或二维投影半径代入 (2)，可直接保留该投影的磁化增益。若投影垂直于原磁化方向，可用前一段温差先按[平方振幅耦合](../../phase-diagram/rotation.md)转入非零投影，后一段再用 (2)。全部论证仍固定原半径的联合律。
