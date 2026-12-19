# 把临界上界化为亚临界的零荷力

本页给出一个不需要测量非零电荷的等价条件，并定位假想异常尺度。在亚临界点选取刚度最大尺度，必在同一数量级的长度看到与刚度成正比的中性基态归一化损失。这个结论对单独一个低温有序点没有作出断言。

## 定义与命题

沿用[自由柱的记号](proof.md)，横截面 $B_R=[-4R,4R]^2\cap\mathbb Z^2$，面积 $M=|B_R|$。取 $0<\beta<\beta_\chi$。先固定整数 $n\ge2$，再取横向热力学极限，

$$
 f_n=\lim_{R\to\infty}\frac{\log Z_n(0)}M,\quad
 p=\lim_{R\to\infty}\frac{\log\lambda_0}M,\quad
 s_n=\lim_{R\to\infty}\frac{t_n}M,\quad
 \Pi_n=p+f_n-f_{n+1}.
$$

$Z_n(0)$ 两端全同向，端层横向边各计半权。$\Pi_n$ 是扣除体压强后一格厚度对应的剩余力，只有实权。置

$$
 X_\beta=\sup_{n\ge2}n^2 s_n,\qquad
 Y_\beta=\sup_{n\ge2}n^3\Pi_n.
$$

有绝对常数 $C$ 使

$$
 0\le Y_\beta\le C X_\beta,\qquad
 X_\beta\le C(\beta+Y_\beta).                                      \tag{1}
$$

从而有以下等价条件，

$$
 \boxed{\sup_R\mathcal T_R(\beta_\chi)<\infty
 \quad\Longleftrightarrow\quad
 \sup_{\beta_0<\beta<\beta_\chi}\sup_{n\ge2}
       n^3(p+f_n-f_{n+1})<\infty}                                 \tag{2}
$$

其中可任选 $0<\beta_0<\beta_\chi$。特别地，右侧若成立，可直接引用[两窗扭转判据](../os/vector/twist.md)及[大荷归约](../lee/potential.md)。本页没有证明右侧。

## 为什么只读到零荷

固定 $n$ 时横向拼接的能量误差至多是 $\beta n$ 乘切边数。令长度趋于无穷后，$\log\lambda_0$ 的横向拼接误差至多 $\beta$ 乘切边数。用固定方块平铺大方块，余条单独处理，两个压强的上、下极限之差因而至多为常数乘固定方块边长的倒数，证得 $f_n,p$ 存在。对 $t_n$ 做同一平铺，由[相位单调性](../lee/phase/rayleigh.md)接回边只会增大扭转曲率，故 $s_n=\sup_R t_n/M\le\beta/n$。

仍令 $b_0(n)$ 是两端相对角平均后的配分函数。记

$$
 F_n=\log\frac{b_0(n)}{\lambda_0^n\psi_0(\mathbf0)^2},
 \qquad D_n=\log\frac{Z_n(0)}{\lambda_0^n\psi_0(\mathbf0)^2}.
$$

按[传递谱](../lee/spectrum.md)，$F_n$ 为非负、递减、凸的序列，因为它是支撑在 $[0,1]$ 的正谱矩的对数，且归一化后在 $1$ 处有质量一。由相对角乘积，在 $|\varphi|\le(1+t_n)^{-1/2}$ 内 $Z_n(\varphi)/Z_n(0)\ge1-t_n(1-\cos\varphi)\ge1/2$，于是

$$
 0\le F_n\le D_n\le2\log(2)t_n,\qquad
 0\le D_n-F_n\le\log(2\pi)+\tfrac12\log(1+t_n).
$$

故 $\Pi_n=\lim_R(F_n-F_{n+1})/M\ge0$ 且递减。由 $F_N/M\le2\beta\log(2)/N$，望远镜求和允许令 $N\to\infty$，得到

$$
 d_n:=\lim_R D_n/M=\lim_R F_n/M=\sum_{j\ge n}\Pi_j\le2\log(2)s_n.    \tag{3}
$$

这里 $d_n$ 仅在本页表示剩余面积压强。$n\ge4$ 时 $(n-\lfloor n/2\rfloor)\Pi_n\le d_{\lfloor n/2\rfloor}$，其余两项用 $\Pi_n\le d_n$，证明 (1) 第一不等式。

## 一次跨尺度比较

由[边际谱证明](proof.md)中保留 $D_k-D_n$ 的虚角估计及[化学势压强 (4)](../lee/potential.md)，对 $n>k\ge2$、$L\ge2$ 和 $\mu>0$ 有

$$
 4s_n\log\cosh\frac{(n-k)\mu}{2}
 \le d_k-d_n+(n-k)g_\beta(\mu),\qquad
 g_\beta(\mu)\le\frac{s_L}L(\cosh(L\mu)-1).                           \tag{4}
$$

第二式中的端角平均代价按面积消失，正由 $D_L-F_L=O(\log(1+M))$ 保证。两处均在固定长度后取横向极限。

记 $x_n=n^2s_n$。取整数 $K\ge 2$、$n\ge4$、$k=\lfloor n/2\rfloor$、$L=Kn$、$\mu=1/L$。因 $4\log\cosh(u/2)\ge u^2/4$（$0\le u\le1$，积分 $\tanh v\ge v/2$ 即可），左边至少为 $s_n/(16K^2)$。用 $\cosh1-1<1$ 得

$$
 x_n\le16K^2 n^2(d_k-d_n)+\frac{16}K x_{Kn}
     \le16K^2 n^3\Pi_k+\frac{16}K x_{Kn}.                             \tag{5}
$$

接下来才用亚临界性。$\beta<\beta_\chi$ 时全空间自由态点积 $G_\beta$ 指数衰减，见[有限尺度判据](../infrared/scale.md)。删去端层后两组源均为 $\beta$，由[横向核随场减小](../lee/response.md)及零场增边比较，

$$
 s_n\le \frac{\beta^2}{2}\sum_{y\in\mathbb Z^2}G_\beta(n-2,y).
$$

故每个这样的 $\beta$ 都有 $x_n\to0$。取 $K=64$，(5) 对 $n\ge4$ 取上确界时可吸收 $X_\beta/4$，$n=2,3$ 时 $x_n\le3\beta$。得到 (1)。这一步不需要指数衰减率关于 $\beta$ 一致。若在有序区只知道 $x_n=O(n)$，则吸收上确界的操作可能不合法。

## 与有限自由侧壁的双向联系

对每个 $\beta$ 都有 $\mathcal T_R\le(8R+1)^2s_{2R+2}\le C X_\beta$。反向由[化学势压强证明中的贴片分解](../lee/potential.md)得 $n^2s_n\le C\mathcal T_{\lfloor n/8\rfloor}$（$n\ge16$），小长度用 $n^2s_n\le15\beta$。若临界刚度有界，按 Rayleigh 单调性较小逆温度的刚度都一致有界，故 (1) 给出 (2) 右侧。若右侧成立，(1) 先控制亚临界各有限自由柱，再固定 $R$ 用有限体积连续性令 $\beta\uparrow\beta_\chi$，得到左侧。

若临界上界失败，由同一连续性可取 $\beta_j\uparrow\beta_\chi$，使 $X_{\beta_j}\to\infty$。对各自的 $\beta_j$，取 $x_n=X_{\beta_j}$ 的整数 $n=n_j$。因 $x_n\le n\beta_\chi$，有 $n_j\to\infty$。以 $k_j=\lfloor n_j/2\rfloor$，(5) 第一不等式迫使

$$
 d_{k_j}-d_{n_j}\ \ge\ \frac{3}{64\cdot64^2}s_{n_j}.
$$

因此，若能在这样的最大尺度上证明中性压强差为 $o(s_{n_j})$，已经足够。这把要排除的情形具体化为中性谱矩在半个柱长内损失正比例的面积压强。仅有 (3) 的常数倍上界仍不足。
