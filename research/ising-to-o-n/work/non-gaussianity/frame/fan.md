# 只在一端外侧放置多层复磁报告

**研究推导，待复核。** 使用[带颜色的条件判别式](../blocktilt/bisect.md#一个带颜色的条件判别式)的三维最近邻零场球面、固定有限 $N\ge3$、[偶周期磁化率端点](../../continuity/endpoint.md)、原温度周期热力学极限及 W。取 $3/2<\rho<2$ 的宽二荷纪录及[混色磁链](../duplicate/mixed.md)共同子列。以下先证明一个关于任意此类 $G$ 的算子结论。它只需要两点外侧的一座盒。最后接入[有号回归](../forecast/complex.md#结论)及[实根判别式](../blocktilt/boost.md#核及结论)，得到
$$
                  K=2\alpha^2 G^2,\qquad \alpha=1/\sqrt2 .          \tag{1}
$$
这一步超出了[实报告](interleave.md)的范围。(1) 的[分离词与真面推论](rigid.md)仍在 W 下，尚未得到磁四阶亏损。

## 两条相等的行

取两个宏观点 $x,y$，有 $x_1<y_1$。记 $A=G(x-y)$，在 $z_1<x_1$ 的报告区内令
$$
 \begin{gathered}
   a(z)=G(z-x),\qquad b(z)=G(z-y),\qquad H(z)=\sqrt{a(z)b(z)},\\
   q(z)=\tfrac12\log\frac{b(z)}{a(z)},\qquad
   C(z,z')=\cosh(q(z)-q(z'))G(z-z').
 \end{gathered}
$$
在两根正交实轴上用磁单位 $X,Y$。报告所用的线性式及两端零方向为
$$
    L(z)=\cosh q(z)\,Y(z)+\mathrm i\sinh q(z)\,X(z),\quad
       P_x=\frac{X(x)+\mathrm iY(x)}{\sqrt2},\qquad
       P_y=\frac{X(y)-\mathrm iY(y)}{\sqrt2}.
$$
若 $X,Y$ 是两份独立的核 $G$ 的高斯场，按**双线性**协方差，$L$ 的核为 $C$。$P_x,P_y$ 与 $L(z)$ 的协方差分别为 $\mathrm i H(z)/\sqrt2,-\mathrm i H(z)/\sqrt2$。这是 $e^q a=e^{-q}b=H$ 的直接结果。

存在非负有界分片连续的标量精度 $V=V_n$，各自支在左侧有正间隙的一座有界盒中，满足
$$
 \boxed{\begin{gathered}
       \Gamma(t)=I+t\sqrt V C\sqrt V \succeq \tfrac12 I
                                     \qquad (0\le t\le1),\\
       l=\langle \sqrt V H,\Gamma(1)^{-1}\sqrt V H\rangle
                                      \longrightarrow 2 A .
 \end{gathered}}                                                     \tag{2}
$$
这里 $n\to\infty$ 必须在格距极限后。没有要求 $\sqrt V L$ 的报告系数随 $n$ 一致有界。

## 相隔很远的尺度

取 $\rho<\rho'<2$。在趋于零的二进半径中有无穷多个 $s$ 满足
$$
                    G(t)\le C (s/t)^{\rho'}G(s)
                              \qquad(0<t\le s).
$$
这是因为 $s^{\rho'}G(s)\to0$，可在每个向内尾段取最大值，再用径向单调性。短距幂上界用[宽纪录的普通增长](../twoplane/regular.md#结论)，$G$ 是非零正 Yukawa 混合，故 $G(s)\to\infty$。每个所选半径在左侧取球
$$
            B_s=B(x-\tfrac34 s e_1,\,s/16).
$$
在球上 $a\asymp G(s)$、$|\nabla\log a|\lesssim s^{-1}$。导数界可由 $G$ 的正 Yukawa 混合在距离减半处估计一次导数，再用上述纪录。$b$ 在这些球上一致趋于 $A$，其导数有界。

对每个充分大的 $n$ 挑 $n$ 个这样的互离球 $B_i$，使在任意不同两球上
$$
 \left|\frac{A C(z,z')}{H(z)H(z')}-\tfrac12\right|
          +\frac{A G(z-z')}{H(z)H(z')}\le n^{-2}.                 \tag{3}
$$
确实第一项中未减去常数的分式等于
$$
   \frac{A G(z-z')}{2}
         \left[\frac1{a(z)b(z')}+\frac1{b(z)a(z')}\right].
$$
把 $z'$ 所在球的半径送零，$G(z-z')\to a(z)$，$a(z')\to\infty$，$b(z')\to A$。对已选有限多个球一致。于是逐球选取即可。令
$$
   \gamma=n^{-3/4},\qquad V(z)=
         \sum_{i=1}^n\frac{\gamma A}{|B_i|H(z)^2}\mathbf1_{B_i}(z),
            \qquad h=\sqrt V H .
$$
则 $\|h\|_2^2=n\gamma A$，且有
$$
 \begin{aligned}
     \|\sqrt V G\sqrt V\|_{\rm op}&\le C\gamma,\\
     \sqrt V(C-G)\sqrt V&=\frac{h\otimes h}{2A}+E,\qquad
                         \|E\|_{\rm HS}\le C\sqrt n\,\gamma .
 \end{aligned}                                                     \tag{4}
$$
在不同两球间，(3) 直接给去掉所列主项后的各块二阶范数 $O(\gamma n^{-2})$。同一球内，第一行按纪录估计行和，至多
$$
    C\gamma |B_i|^{-1}\int_{|v|\le s/8}(s/|v|)^{\rho'}\,dv
                                                    \le C'\gamma .
$$

第二行利用 $\cosh(q(z)-q(z'))-1\lesssim |z-z'|^2/s^2$，同球的核至多 $C\gamma/|B_i|$，减去秩一项以后仍然成立。按二阶范数平方相加得 (4)。这里特意只对差核用了 Hilbert–Schmidt 范数。

令 $D=I+\sqrt V G\sqrt V+E$，则 $\|D-I\|_{\rm op}=o(1)$。因秩一项非负，整个剂量区间都满足 (2) 首行。令 $s_*=\langle h,D^{-1}h\rangle=(1+o(1))n\gamma A$。秩一反演给
$$
                l=\frac{s_*}{1+s_* /(2A)}\ \longrightarrow\ 2A .
$$
这证明 (2)。若希望 $\sqrt V$ 在各球内也光滑，可将 $\mathbf1_{B_i}/|B_i|$ 换成紧支在球内、上界 $C/|B_i|$ 的光滑函数的平方，仍令积分为一。$q$ 在支撑外可作有界光滑延拓。也可先为固定 $n$ 作任意充分小的分片常值一致逼近，用算子范数及两端行的二阶连续性保留结论；此时 (4) 的 Hilbert–Schmidt 估计只用于逼近以前。

## 复回归与判别式

在格点把 $L$ 换成同一两轴的实磁单位组合。令 $B$ 为在报告区逐点取 $\sqrt V L$ 的复系数表，报告输入另有 $R^{-3/2}$。这里只要求对每个固定 $n$，当 (2) 的正定条件成立时，有一种实报告值的选取，在复权
$$
    \exp\{u^\top B U-\tfrac12 (BU)^\top(BU)\},\qquad
                      U_i=R^{-3/2}\sqrt{2/g_R}\,s_i
$$
下得到[实报告判别式](../blocktilt/bisect.md#一个带颜色的条件判别式)中两枚二荷及固定数卫星的同一高斯回归计算，改用双线性协方差。归一分母应非零，预测均值只须使两个零方向的平移为纯虚。允许为各有限表取子列。这里不把该权称为概率密度。

这些条件逐份成立。对于每一固定的球表，左侧最后一球与 $x,y$ 之间留一张坐标面，所有中心卫星都可在面右侧选取。由 (2) 及核的算子范数收敛，[有号回归 (1)](../forecast/complex.md#结论)给出所需的非零配分实记录。[逐点实锥](../blocktilt/boost.md#实锥)允许同时平移卫星测试参数以消去磁均值。于是[判别式 (2)、(3)](../blocktilt/boost.md#核及结论)可用，且其中有
$$
     b_x=b_y=l/2,\qquad c=A-l/2,
$$
因为两条零方向行只是 $\mathrm i h/\sqrt2$ 和 $-\mathrm i h/\sqrt2$。设 $k=K(x-y)-2\alpha^2 A^2$。以相同实变量检验两组卫星，得到实根式
$$
           (z^2-l/2)^2-4c z^2+2c^2+k/\alpha^2 .
$$
其作为 $z^2$ 的二次式判别式非负，给出
$$
                   0\le k\le 2\alpha^2(A^2-l^2/4).
$$
下界用[分离磁链 (3)](../tensor/apply.md#结论)。由 (2) 送 $n\to\infty$ 即有 $k=0$。各坐标可置换，故包括所有分离点，再由 $G(e_1)=K(e_1)=1$ 得 (1)。

这份几何构造不需要参考过程有固定增长幂，也没有调换各小尺度同格距的极限。复报告在格点的传递只要求逐个固定 $n$ 的正底。
