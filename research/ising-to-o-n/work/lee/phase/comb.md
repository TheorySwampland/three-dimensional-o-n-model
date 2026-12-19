# 等距弱增强的一个标量变分问题

取三维最近邻铁磁 XY。记 $p(h)$ 为全格齐次第一分量场 $h$ 的单位体积增压。对每隔 $l$ 层施加统一场 $v$ 的阵列，记 $p_l(v)$ 为每层每面积增压，即[多层比较](stack.md)中的 $p_l^v$。本页给出与齐次体场及任意有限块内弱增强的比较，所有场取非负。

## 等距层与均匀场

有
$$
 0\le p_l(v)-l p(v/l)
 \le \frac{l-l^{-1}}{24\beta}v^2 .                                  \tag{1}
$$
先在偶边长、时间长度为 $l$ 倍数的环面上证明。平均时间平移，凸性给出左式。右式在齐次背景 $h=v/l$ 下用高斯支配
$$
 \log \langle e^{\sum f_x X_x}\rangle_h
 \le (2\beta)^{-1}\langle f,(-\Delta)^{-1}f\rangle,\qquad
 \sum_x f_x=0.
$$
这里 $-\Delta$ 的二次型是每条无向边计一次的差平方。可直接用[偶周期反射证明](https://www.math.ucla.edu/~biskup/PDFs/papers/Prague-School.pdf#page=40)，齐次背景只把共同单点先验改成正比于 $e^{hX}$ 的概率测度，不改变跨面高斯核。具体地，在各边 $-\beta|s_x-s_y|^2/2$ 中将 $s_x$ 换成 $s_x-u_x$（单点权不换），积分在常值 $u$ 处最大。因为对穿过两组相对边的镜面，跨面高斯核正定，反射 Cauchy 给出任一位移的积分不超过两种半边镜像延拓值的几何平均。可取一个具有最多等值邻边的极大点，位移模常数后积分在无穷远处趋零故极大点存在。若有不等值边，以穿过该边的镜面作反射，两种延拓都仍在极大处，等值边数的平均却严格增加。取 $u=\beta^{-1}(-\Delta)^{-1}f$ 并展开即得所需形式。

取 $f_x=v(\mathbf1_{l\mid x_1}-1/l)$。其逆 Laplace 能量可逐根时间链求出，周期上最小平方流为
$$
 j_k=v\left(\frac{l-1}{2l}-\frac{k}l\right),\qquad 0\le k<l ,
$$
散度为 $f$，且和为零。每周期的平方和为 $v^2(l-l^{-1})/12$，得到 (1)。在固定 $l$ 时去掉周期缝只损失边界阶，故适用于同一自由体压强。

## 有限方块增强

每个活跃层分割成边长 $b$ 的方块 $C$，记 $N=b^2$。在该层增加
$$
 W=\sum_C \frac{\lambda}{2N}\left|\sum_{i\in C}s_i\right|^2,
 \qquad \lambda>0.
$$
保留了自乘常数，计算混合增压时它严格消去。$P_l(b,\lambda)$ 为该阵列的每层每面积增压。写
$$
 \Phi_l(\lambda)=\sup_{v\ge0}\left[p_l(v)-\frac{v^2}{2\lambda}\right],
 \qquad
 \Psi(r)=\sup_{h\ge0}\left[p(h)-\frac{h^2}{2r}\right].
$$
则
$$
 \boxed{\quad
 \Phi_l(\lambda)\le P_l(b,\lambda)\le
 \Phi_l(\lambda)+\frac{\log(2+8N\lambda)}N .
 \quad}                                                              \tag{2}
$$
因此可先任选板距与行和再取大块极限。相应的标量变分还满足
$$
 l\Psi(\lambda/l)\le\Phi_l(\lambda)\le
 l\Psi\left(\frac{\lambda/l}{1-\lambda(l-l^{-1})/(12\beta)}\right)
 \qquad\text{若 }\lambda(l-l^{-1})<12\beta.                         \tag{3}
$$
(3) 直接用 (1)。与[单面和双面全连接](../../ising-i/saddle.md)不同，(2) 在固定有限块长时已经是压力上界，并可把真实增强的交替层压强差直接夹到同一个单变量上。

为证 (2)，每块逐构形有 $W_C\ge v\sum_C X_i-Nv^2/(2\lambda)$，得下界。上界取横向长度为 $b$ 的倍数，时间长度是 $l$ 的倍数，周期边界。对每块用二维高斯积分，得到独立场向量，径向概率为
$$
 \frac{N}{\lambda}v e^{-Nv^2/(2\lambda)}dv.
$$
给定各场的模，所有方向全相同时配分函数最大（逐边、逐源 Fourier 展开）。对这些不等强的同向场依次用两个横向的[逐层棋盘比较](../density.md#两类压强的棋盘估计)，再对间距 $l$ 的全部时间层用同一比较。具体而言，时间方向只需将转移 $K$ 换成正算子 $K^l$，在每个有源层两侧放 $K^{l/2}$，对正算子乘积取 Schatten Hölder。对每一方向的零场分母均取等号。所得条件对数增压至多
$$
 \sum_C N p_{l,\mathrm{tor}}(v_C),
$$
其中 $p_{l,\mathrm{tor}}$ 是同一环面上所有活跃层施同一场的读数。因 $0\le p_{l,\mathrm{tor}}(v)\le v$，在 $v\le4\lambda$ 时按相应的 $\Phi_{l,\mathrm{tor}}$ 控制，在 $v\ge4\lambda$ 时
$p_{l,\mathrm{tor}}(v)-v^2/(2\lambda)\le-v^2/(4\lambda)$。故每块径向积分至多
$(8N\lambda+2)e^{N\Phi_{l,\mathrm{tor}}}$。除以面积及层数，送环面趋大。$p_{l,\mathrm{tor}}$ 一致 Lipschitz，故在包含最优点的紧区间 $[0,2\lambda]$ 上收敛一致。这给 (2)。

可选改变高斯代价的版本。对任意 $a>1$，
$$
 P_l(b,\lambda)\le \Phi_l(a\lambda)+\frac1N\log\frac a{a-1}.       \tag{4}
$$
只须在上面的积分中吸收 $v^2/(2a\lambda)$，剩余的径向高斯积分恰为 $a/(a-1)$。特别是 $a\lambda$ 仍在标量起点以下时没有块长对数。

## 非负场在周期阵列中的起点

若 $\beta<\beta_\chi$，写 $c_j=\frac12\sum_{y\in\mathbb Z^2}G_\beta(je_1+y)$，其中 $y$ 取横截面坐标。则
$$
 c^{\mathrm{per}}_l=\sum_{k\in\mathbb Z}c_{kl},\qquad
 \Phi_l(\lambda)>0\quad\Longleftrightarrow\quad \lambda c^{\mathrm{per}}_l>1.
$$
确实 $p_l(v)/v^2$ 随 $v>0$ 不增，来自有限图上的 Lee–Yang 乘积。其右极限为 $c_l^{\mathrm{per}}/2$，上界由场单调和零场 Wick 估计得到。下界取任意有限活跃点集并将其平移拷贝平铺活跃网格，选长方形再放大，先取场趋零，再用自由态零场关联可和性。这里整块的场在全格自由态中读取，平铺后增压由 Ginibre 至少相加。若 $\lambda c_l^{\mathrm{per}}<1$，同一棋盘积分直接给
$$
 P_l(b,\lambda)\le -\frac1{b^2}\log(1-\lambda c^{\mathrm{per}}_l).
$$
这一步先在积分中令环面趋大，$p_{l,\mathrm{tor}}(v)\le v$ 给支配，再用极限的二次界。与 (1) 同时取零场得到明确的周期误差
$$
 0\le c_l^{\mathrm{per}}-\frac{\chi_T(0)}l
 \le \frac{l-l^{-1}}{12\beta},\qquad
 \chi_T(0)=\sum_j c_j .
$$

## 对交替增强的限制

沿用[周期增强](stack.md)的 $q_l^W$。位于 $n$ 的亚临界极大点上取 $l=\lfloor n/2\rfloor$，设 $x_n=n^2s_n\to\infty$。若 $b^2s_n\to\infty$，则任何保持 $P_l(b,\lambda)-P_{2l}(b,\lambda)\ge c s_n$ 的增强都必须有
$$
 \lambda c_l^{\mathrm{per}}\ge1-e^{-c b^2s_n}.
$$
此外，令 $W_r^+$ 为正边界中心磁化，$X_r$ 为零场立方体点积和。在 $r=\lfloor l/3\rfloor$ 处有 $M(h)\le W_r^++hX_r/2$，见[正场状态方程](../equation.md)，于是
$$
 \Psi(u)\le \frac{u(W_r^+)^2}{2(1-u X_r/2)}\qquad(u X_r<2).
$$
结合 (3)、(4) 以及 $X_r\lesssim n^2$，$(W_r^+)^2\lesssim s_n X_n/n$（用[单臂压强比较](../../os/vector/twist.md)与极大点条件），得
$$
 0\le P_l(b,\lambda)-P_{2l}(b,\lambda)
 \le C\lambda s_n X_n/n+C/b^2\qquad (\lambda n\le c_\beta).
$$
因此在上述 $b^2s_n\to\infty$ 的条件下，每点新增耦合行和 $o(1/n)$ 的块不能保留正比例压强差。[小于板距的增强](../../ising-i/local.md)使某些趋零的行和仍保留该差，但其 $\lambda n$ 远大于一，尚未将两段接通。

## 用实际面和代替裸长度

还可把最后一项限制改成实际的面内易感度。记
$$
 Y_r=\sum_{|z|_\infty\le r,\ z_1=0}G_\beta(z),\qquad
 1\le r<l .
$$
不论其它层有多少，都有
$$
 p_l(v)\le v W_r^++\tfrac14 v^2Y_r .
$$
在任一活跃点的半径 $r$ 盒外把角度全固定为零。由增场单调和[正场响应次可加](../response.md#正场与分离源)，该点在各活跃层受场 $t$ 时的磁化至多为 $W_r^++tY_r/2$，因为内部只有一张活跃面，且孤立盒的零场核由全格自由核支配。按面取和并积分即得所列上界。

令 $d=1-\lambda Y_r/2>0$。把这一上界代回逐块径向积分，再用 $vW_r^+\le d v^2/(4\lambda)+\lambda (W_r^+)^2/d$，得到
$$
 0\le P_l(b,\lambda)-P_{2l}(b,\lambda)
 \le \frac{\lambda (W_r^+)^2}d+\frac1{b^2}\log\frac2d.                \tag{5}
$$
在 $r=\lfloor l/3\rfloor$ 处，$X_n\lesssim nY_r$，由两点轴压缩和固定倍数粗倍增即可。若 $b^2s_n\to\infty$，则 $\lambda Y_r\to0$ 的任何增强都不能保留正比例的极大尺度压强差。更定量地，若 $P_l-P_{2l}\ge c s_n$，则
$$
 1-\lambda Y_r/2
 \le C\lambda X_n/n+2e^{-c b^2s_n/2}.
$$
若 $d\le0$ 直接成立，其余情形由 (5) 的两项必有一项至少为 $cs_n/2$ 推出。此估计不使用全格易感度有限。相应的单次极大点结论只需在所取半径有 $(W_r^+)^2\lesssim s_n X_n/n$。特别地，若 $Y_r=o(n)$，保留正比例压强差必要求 $\lambda n\to\infty$。这里 $Y_r=o(n)$ 不是本节的无条件结论。
