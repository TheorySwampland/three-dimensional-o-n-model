# 单个给定源的整数流与应力方向读数

**研究推导，待复核。** [两角流检验](torque.md#纵向单轴)可改为只在一个给定源的**正概率**中读两个有向通行量。两型都只需要一对相邻或面对角的源。在无源态下，选定的两通行量交叉矩恰为零。

## 有限图的平方恒等式

取任意有限连通零场铁磁 XY 图，各有向参考边 $l=(a_l,b_l)$ 的强度为 $\beta_l>0$，记 $D_l f=f(b_l)-f(a_l)$，$\partial I$ 为边向量 $I$ 在顶点上的净入量。允许读一条并未加耦合的弦 $e=(a,b)$，$G_e=\langle\cos D_e\theta\rangle$，选从 $a$ 到 $b$ 的定向链 $p$，即 $\partial p=\delta_b-\delta_a$。把原图上的角差改为 $D_l\theta-A_l$，写
$$
        g_e(A)=\langle\cos(D_e\theta-p\cdot A)\rangle_A .
$$
以 $I_e$ 记净入量为 $\delta_a-\delta_b$ 的原图整数边流，权为 $\prod_l I_{|I_e(l)|}(\beta_l)$，右边的 $I_n(\beta)$ 是修正 Bessel 函数。无源整数流记 $I_0$。以下对边表 $A$ 写 $I(A)=I\cdot A$。

取这两份流独立，用双向 Taylor 计数实现，边 $l$ 上的各个正、反向副本权分别为 $(\beta_l/2)^{n_\pm}/n_\pm!$。记两份流合并后的无向重数为 $m$。给定 $m$，把每条边的各份副本标号，令 $i_m$ 为在满足 $\partial I=\delta_a-\delta_b$ 的均匀定向下，逐边净流的条件均值。则
$$
 \boxed{\begin{aligned}
   -\partial_s\partial_t g_e(sA+tB)|_0
     &= G_e\big(E[(I_e+p)(A)(I_e+p)(B)]
                              -E[I_0(A)I_0(B)]\big)\\
     &= G_e\, E_m[(i_m+p)(A)(i_m+p)(B)] .
 \end{aligned}}                                                      \tag{1}
$$
右端是闭流，因为 $p$ 正好补回给定源。特别地，对同一测试有平方非负。这是[相位曲率的增边比较](../lee/phase/rayleigh.md#任意偏移的比较)在一条弦上的带源公式。

第一行直接由正 Fourier 展开，
$$
       g_e(A)=G_e\,
        \frac{\Re E\exp(-i(I_e+p)(A))}
             {E\exp(-i I_0(A))}.
$$
第二行用[共同无向图](../continuity/cumulant.md#共同无向图)及[有源定向展开](../infrared/sharpness/flow.md#平方恒等式)。具体在每个标号副本上记录其总方向，另记把第二份的方向反转后的方向。两方向独立选取就唯一决定原来的副本所属和原方向。每个副本未条件权相同，约束恰为两份方向各自净入量 $\delta_a-\delta_b$。所以给定 $m$ 时 $I_e+I_0$ 与 $I_e-I_0$ 独立同律，均值为 $i_m$。将两者分别加 $p$，取 $A,B$ 的对称积即得 (1)。也可将 $i_m$ 读成[开链的有号通行均值](../infrared/sharpness/flow.md#通行点及其矩)，方向从 $b$ 到 $a$。

## 两枚通行量

在[两种方向](torque.md#纵向单轴)的设置中取
$$
 \begin{array}{c|c|c|c|c}
       X&\xi&u&v&a_*\\ \hline
       P_1-P_2 &e_1&(e_1+e_2)/\sqrt2&(e_1-e_2)/\sqrt2&1\\
       F_{12} &e_1+e_2&e_1&e_2&1/2 .
 \end{array}
$$
在以原点为中心的有限立方自由盒取 $\beta_\chi$，令 $e=(0,\xi)$，$p$ 用一条最短路径。以下期望均先在固定测量位置**送自由耗尽**。对任意边流 $I$ 定义
$$
       I_w^\circ(z)=\tfrac12\sum_i w_i
                    \big(I(z,z+e_i)+I(z-e_i,z)\big).
$$
取位于 $v$ 正轴上的任意格点 $y=r v$，$R$ 为正整数。取两份边测试
$$
  I(A_r)=\tfrac12\big(I_v^\circ(y)+I_v^\circ(-y)\big),\qquad
  I(B_R)=\tfrac12\big(I_u^\circ(R e_3)+I_u^\circ(-R e_3)\big) .
$$
在 $r,R$ 充分大时不碰 $p$，也不共键。以下符号 $E_\xi$ 可指 $I=I_e$，也可指 $I=i_m$，一、二阶式子中列出的读数对两者相同。则
$$
 \boxed{\begin{aligned}
    r^4 E_\xi I(A_r)&\longrightarrow C_J F_v(\xi)/G(\xi)>0,\\
    R^4 E_\xi I(B_R)&\longrightarrow -C_J F_u(\xi)/G(\xi)<0,\\
    r^3\,\frac{E_\xi[I(A_r)I(B_R)]}{E_\xi I(B_R)}
               &\longrightarrow\frac{3a_* L_X}{8\pi F_u(\xi)}
                      \qquad (r\to\infty,\ R/r\to\infty).
 \end{aligned}}                                                      \tag{2}
$$
此处 $F_w$ 为[固定弦角流投影](length.md#结论)，$G(\xi)=E[s_0\cdot s_\xi]$。分母最终严格负。两枚通行量还可换成它们各自的中心化版本用于第三行的**分子**。若 $L_X=0$，第三行左侧为 $O(r^{-\eta})$，可取 $0<\eta<1$。因而原格一圈严格正号等价于下面一个负向检验，取有此余幂的 $\eta$，
$$
        \liminf_{\substack{r\to\infty\\R/r\to\infty}}
             r^{3+\eta}R^4 E_\xi[I(A_r)I(B_R)]=-\infty.              \tag{3}
$$
这只用一条固定弦的源分布，没有不同源分布相减。

## 符号及极限

以 $j(A)$ 记正向角流对测试的配对。对 $\exp(iD_e\theta)$ 在相位源下作一次微分而不取实部，得
$$
        G_e E_\xi I(B_R)=-E[\sin(D_e\theta)j(B_R)] ,
$$
$A_r$ 同理。对 $I=i_m$ 由条件均值保持一阶矩。为辨认极限，把 $\sin(D_e\theta)$ 换成其中心反演奇部，因为远端居中及两方向平均使这一投影精确。此奇部关于第三坐标反射为偶，故只余第一及第二坐标中恰有一奇的两种投影。由[流的一致余幂 (5)](length.md#单分量的有号泛函)、平移不变性及[流二点 (3)](noether.md#反对称化及定号)，在远处对任一方向可用 $F(\xi)\cdot J$ 读出这两份投影。$A_r$ 在纵向读二点负号，$B_R$ 在横向读二点正号。结合[方向严格递增](length.md#每一个整数步的严格增量)，得到 (2) 前两式。

记 $M$ 为垂直 $v$ 的过零镜面。因 $M$ 保持原图，$A_r$ 反号、$B_R$ 不变，故 $E[I_0(A_r)I_0(B_R)]=0$。于是 (1) 两行都给
$$
     G_e E_\xi[I(A_r)I(B_R)]
            =-E[\cos(D_e\theta)\, j(A_r)j(B_R)] .                    \tag{4}
$$
右边由 $g_e$ 的两次导数直接读出，共键接触和真空乘积都为零。这也给所有涉及的有限图矩送自由耗尽的极限，毋须假定完整有源随机图已有唯一极限。

将 $\cos(D_e\theta)$ 换成
$$
       X_*=\tfrac12 s_0\cdot(s_\xi+s_{-\xi}-s_{M\xi}-s_{-M\xi}) .
$$
按 $M$ 及同时反转前两轴，右端恰乘二。对角型 $X_*=X$，面元型 $X_*=2S_1^F$。由[星形等式 (1)](star.md#最近邻的精确关系)，二者均有 $L_{X_*}=L_X$，故[纵向单轴式 (1)–(2)](torque.md#纵向单轴)对 $X_*$ 成立。可在近端同样取两方向及键的居中，因为每个分量只变动有界位置且 (2) 的角函数为偶。得到
$$
       r^3 R^4 E_\xi[I(A_r)I(B_R)]
                 \longrightarrow-\frac{3a_* C_J L_X}{8\pi G(\xi)}.
$$
零投影时沿用同一余幂。两份均值的积在上式单位为 $O(r^{-1})$，故也可测协方差。至此证得 (2)–(3)。两枚均值有相反的严格符号，乘积的阶数却小一幂，不能用它代替待证的交叉矩下界。
