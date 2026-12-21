# 只给各色次数的零场匹配

目标是比较不同逆温下的远程有序。以下给出一个**没有逆温参数的函数**。输入是零场下每点每色各一个非负整数，逆温只通过这些整数的总和做指数倾斜。每增加一个整数单位，函数值的变化至多为二。在一族趋近原模型的铁磁作用上还能保证函数逐坐标非降。下文和[零点页](zero.md)说明怎样恢复磁化，特别是不用另抽弱场下的整数。以下为研究证明，待复核。

## 一张整数表

取三维最近邻偶环面，边长 $n\ge4$，体积 $V=n^3$。$N$ 是任意有限正整数。格点邻接阵为 $A$，取以下两种矩阵之一，$\Delta=6I-A$，
$$
 \begin{array}{lll}
   \text{原模型} & K=A+dI,\quad d\ge6,&\kappa=d+6,\\
   \text{逼近模型} & K=d(I+\Delta/d)^{-1},\quad d\ge6,&\kappa=d .
 \end{array}
$$
$K$ 半正定、逐元非负，行和为 $\kappa$。逼近模型中 $K=dI-\Delta+O(1/d)$，误差按绝对行和估计，由几何级数对充分大的 $d$ 成立。取 $N$ 份独立中心实高斯列 $g_a$，每份协方差为 $K$，期望记为 $\mathbb E_G$。每张表 $k=(k_{xa})\in\mathbb Z_+^{V\times N}$ 记 $q_x=\sum_a k_{xa},\ T=\sum_x q_x$。用 $D_N(j)=\prod_{b=0}^{j-1}(N+2b)$，定义
$$
 B_l(u)=\mathbb E_G\prod_x(g_{x1}+u)^{2l_x},\quad
 R_l(u)=B_l(u)/B_l(0),\qquad
 w(k)=\frac{\prod_a B_{k_a}(0)}
             {\prod_x D_N(q_x)\prod_{x,a}2^{k_{xa}} k_{xa}!}.
$$
$k_a$ 是单列。$B_l(0)>0$，因为仅点内两两相配就有正贡献。以下整数表概率是
$$
                   \pi_\beta(k)=\frac{\beta^T w(k)}
                                        {\sum_{k'}\beta^{T'}w(k')} .
$$
与只给[其它颜色的图](../../phase-diagram/palette.md)不同，这里保留每个颜色在各点的次数，所有连接都忘掉了。

在相互作用指数 $\tfrac\beta2\sum_{xy}K_{xy}s_x\cdot s_y$ 中去掉对角常数后，按自旋配分记 $Z_\beta(h)$，$h\in\mathbb R^N$ 是均匀场。则
$$
 \boxed{\quad
   \sum_k\beta^T w(k)=e^{\beta K_{00}V/2}Z_\beta(0),\qquad
   \mathbb E_{\pi_\beta}\prod_a R_{k_a}(u_a)
       = Z_\beta(\sqrt\beta\,u)/Z_\beta(0) .
 \quad}                                                             \tag{1}
$$
确实在球面概率的乘积上积
$\exp(\sqrt\beta\sum_x(g_x+u)\cdot s_x)$。先积高斯即得右侧的自旋表示，先逐点积分自旋则用
$$
 \int e^{v\cdot s}\,d\omega(s)=
     \sum_{b\in\mathbb Z_+^N}
        \frac{\prod_a v_a^{2b_a}}{D_N(\sum b_a)\prod_a 2^{b_a} b_a!}.
$$
这些级数对实变量均非负，对复变量在紧集上有可积的绝对上界。

这也给出两份有公共 $g$ 边缘的耦合。第一份先抽零场自旋，再取 $g=\sqrt\beta K s+\xi$，$\xi$ 与自旋独立，各列为协方差 $K$ 的中心高斯。第二份先抽 $k$，给定它后 $g$ 的各列独立，列 $a$ 乘密度 $\prod_x g_{xa}^{2k_{xa}}/B_{k_a}(0)$。无需把 $s,g,k$ 三者直接用带号幂展开连接。令
$$
 W_a=\frac1{\kappa V}\sum_x g_{xa}.
$$
平移高斯均值（常数向量在 $K$ 的像内）给出
$$
   R_{k_a}(u)=e^{-V u^2/(2\kappa)}
                        \mathbb E[e^{Vu W_a}\mid k] .               \tag{2}
$$

## 增添一对顶点

给定一列 $l$，点 $x$ 上放 $2l_x$ 枚有区别的顶点。不同顶点的连边权是 $K_{xy}$，允许 $x=y$。留空的每枚顶点给权 $u$。则 $B_l(u)$ 是这张图的匹配配分，由高斯矩的配对展开可知。取
$$
              L_l(u)=u\,\partial_u\log R_l(u),\qquad u>0 .
$$
它是匹配中空顶点的期望总数。任意 $x$ 都有
$$
              |L_{l+\delta_x}(u)-L_l(u)|\le 2 .                       \tag{3}
$$
事实上对任意非负加权图 $H$，用 $B_H$ 记匹配配分。若多加一枚顶点 $v$，则
$$
 \frac{B_{H+v}(u)}{B_H(u)}
     =u+\sum_{y\in H} b_{vy}\frac{B_{H-y}(u)}{B_H(u)} .
$$
对 $u$ 取对数导数再乘 $u$。右端给出按各项占比加权的平均，第一项的读数为一，余项是负的单顶点增量。由空图起归纳，单顶点增量在 $[-1,1]$，用两次即得 (3)。令 $\Re u>0$，同一递推由归纳给出比值实部严格正，故匹配配分在该半面无零点。由偶性和常数项正，
$$
     R_l(u)=\prod_{j=1}^{\sum_x l_x}
                  (1+u^2/\tau_{l,j}^2),\qquad \tau_{l,j}>0 .         \tag{4}
$$

## 为什么同时保留一种逼近

**对逼近模型**有更强结论
$$
        \boxed{\qquad 0\le L_{l+\delta_x}(u)-L_l(u)\le 2 .\qquad}     \tag{5}
$$
事实上 $B_{l+\delta_x}(u)/B_l(u)$ 是实变量 $y$ 在下列密度下的 $\langle y_x^2\rangle$，
$$
   \exp\!\left(-\frac1{2d}\sum_i y_i^2
               -\frac1{2d^2}\sum_{i\sim j}(y_i-y_j)^2
               +\frac u d\sum_i y_i\right)
                          \prod_i y_i^{2l_i}\,dy_i .
$$
无向边计一次。随 $u$ 增大该矩非降。确实这是标量铁磁，单点偶测度允许乘上 $y_i^{2l_i}$。取两份副本作和差，单点乘积先验对两种新变量分别反射不变。将两份相互作用和外场的指数用和差展开，系数非负，$y_x^2-(y_x')^2$ 是和乘差，$y_i-y_i'$ 是差，故 $\operatorname{Cov}(y_x^2,y_i)\ge0$。可先逐点对称截断再取极限，全部矩有限。于是对上述配分比取对数导数即得下界。这个符号用到了 $K^{-1}$ 的非对角元非正。单顶点增量本身可以为负，不能仅从 (3) 推出 (5)。

置
$$
       A_a(k)=V^{-1}\sqrt{R_{k_a}''(0)},\qquad
       F(k)=\sum_a A_a(k)^2 .
$$
由 (5) 送 $u\downarrow0$，逼近模型的 $A_a,F$ 也逐坐标非降。两种模型都有
$$
      \boxed{\qquad
      \mathbb E_{\pi_\beta} F=\beta\langle|\bar s|^2\rangle_\beta ,
         \qquad
      \beta\partial_\beta\mathbb E_{\pi_\beta} F
              =\operatorname{Cov}_{\pi_\beta}(F,T).
             \qquad}                                                \tag{6}
$$
第一式直接用 (1)，第二式只对一次指数倾斜求导。因此这里不涉及方向记录随逆温改变时怎样重选条件核。

## 逼近时可以任意慢地增大对角

以下固定 $N\ge2$，令 $\beta_n\to\beta>0$。原模型可固定 $d$ 或使之变化。对逼近模型取任意 $d_n\to\infty$。写 $m=m_*(\beta)$，$e$ 为均匀球面方向。两种模型都有
$$
     \bar s\ \Rightarrow\ m e,\qquad
     \frac{\log Z_{\beta_n}(h_n v)-\log Z_{\beta_n}(0)}{V h_n}
              \longrightarrow m|v|
      \quad (h_n\downarrow0,\ V h_n\to\infty).                       \tag{7}
$$
$v$ 是任意固定实向量。原模型使用[整盒方向](../../phase-diagram/loop.md#局部与整盒的磁化方向)及[小场割线](../../phase-diagram/recolor.md#一小场的压强与图的总量)，二分量沿用同一证明及[球面分类](../../continuity/sphere.md)。说明逼近版本的细节如下。

局部条件核到原模型相应条件核的误差在每个固定窗口内一致趋零，因为去掉对角后各行误差为 $O(1/d_n)$。即使加上趋零的实场，任何局部极限也满足原温度的零场 Gibbs 规格。零场时平移和内部旋转不变确定该极限。第二式的上界也只需对有场态取局部极限。因此仅需证明第一式，随后用 $c/V$ 处的下割线并令 $c\to\infty$ 即得第二式。

在零场第一份耦合中令 $z=g/d$，则 $z$ 的边缘密度正比于
$$
  \exp\left(-\tfrac12\sum_{i\sim j}|z_i-z_j|^2\right)
  \prod_i\left[e^{-d|z_i|^2/2}
                   \int e^{\sqrt{\beta_n}d z_i\cdot s}\,d\omega(s)\,dz_i\right].
$$
它是最近邻梯度作用加同一个单点先验。对零和向量场 $f$，有
$$
      \mathbb E e^{\sum_i f_i\cdot z_i}
                \le e^{(f,\Delta^{-1}f)/2}.
$$
这里给出周期高斯支配的简证以容许单点先验随 $n$ 变化。在每条边差中减掉 $b_i-b_j$，得配分 $P(b)$，它在模去常向量后能取最大值，因为先验有限且梯度无界时由支配收敛配分趋零。取使等值邻边数最多的最大点。沿任一对相对的平行键反射面分成两半，跨面核 $e^{-|u-v|^2/2}$ 对 $u=z_i-b_i$ 正定。Cauchy–Schwarz 给出两种镜像复制配分的几何平均支配原配分，故两者也都是最大点。若有跨面边不等值，取内部等值边较多的半部复制即可严格增加等值边数。故可取常 $b$。令 $\Delta b=f$ 即得上界。

二次展开后，改用 $z=\sqrt{\beta_n}K s/d+\xi/d$，得到 $s$ 的非零动量结构因子每分量至多
$(1+\lambda/d)^2/(\beta_n\lambda)$，$\lambda$ 为该动量的 $\Delta$ 本征值。故边长 $R\le n$ 的盒平均与全环面平均之差均方至多 $C/R$，见[整盒方向的 Fourier 估计](../../phase-diagram/loop.md#局部与整盒的磁化方向)。先经固定盒取局部极限再送 $R\to\infty$，即得 (7)。

[下一页](zero.md)用 (7) 计算同一张零场整数表的匹配零点，包括比体积倒数大任意慢倍数的尺度。
