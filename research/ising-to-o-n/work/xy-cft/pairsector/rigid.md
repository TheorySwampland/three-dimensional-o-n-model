# 不用伸缩的无散速度与两点对数导数

**有限表恒等式，研究推导待复核。** 设 $\Phi$ 为平移及正交不变的磁场，固定有限个测量。条件于场，测量彼此独立，给定光滑磁窗后可附私人噪声。只需在任一固定的有限表上，输出联合密度 $p_D$ 为正，关于每个中心和窗方向可二阶微分并允许对输出积分求导。对[两尺度传感器](../separated/sensor.md)中的光滑有界正通道，这些条件直接成立。本文只作共同刚性运动，不改变物理尺度或磁场定标。

## 一张表的精确式

记 $F=\log p_D(Y)$，$Y$ 暂固定。测量 $i$ 的中心为 $x_i\in\mathbb R^3$，$P_{ia}$ 表该中心沿 $e_a$ 的偏导。用 $L_{id}$ 表只将自身的窗绕 $x_i$ 旋转，在局部坐标施速度 $r\mapsto e_d\times r$ 的导数。它和全部 $P_{ja}$ 交换。允许一个位置上有多枚窗合为一个报告。若各窗球对称，$L_{id}=0$。

取任意光滑向量函数 $U$，置
$$
 \begin{gathered}
    v_b=(\operatorname{curl}U)_b=\epsilon_{bad}\partial_a U_d,\quad
     K_{ad}=\partial_a U_d-\tfrac12\delta_{ad}\operatorname{div}U,\\
     v_i=v(x_i),\quad U_i=U(x_i),\quad K_i=K(x_i),\quad r=x_j-x_i,\\
    A_{ij,ab}(U)=\tfrac12\left[
        r_e(K_{i,ad}\epsilon_{bde}-K_{j,bd}\epsilon_{ade})
                             -\epsilon_{abg}(U_j-U_i)_g\right],\\
                     B_{ij,ad}(U)=K_{i,ad}-K_{j,ad}.
 \end{gathered}
$$
空间坐标重复求和，$\epsilon$ 表有向体积张量。对任意一张表逐输出有
$$
 \boxed{\quad
       \sum_i v_{i,b}P_{ib}F=
           \sum_{i,j}\big(A_{ij,ab}(U) P_{ia}P_{jb}F
                         + B_{ij,ad}(U) P_{ia}L_{jd}F\big).
      \quad}                                                        \tag{1}
$$
两系数在 $i=j$ 都为零。左侧对每只窗作刚性平移，不含仿射形变。对每对中心，右侧的两个系数都对仿射 $U$ 恒为零。一般有
$$
       |A_{ij}(U)|\lesssim |r|^2\sup_{[x_i,x_j]}|\nabla^2 U|,
       \qquad
       |B_{ij}(U)|\lesssim |r|\sup_{[x_i,x_j]}|\nabla^2 U| .
$$

证明如下。固定各传感器的内部参数，旋转整个表的导数为零，故
$$
         \sum_j P_{jb}F=0,\qquad
            \sum_j(\epsilon_{bde}x_{j,e}P_{jb}+L_{jd})F=0 .
$$
用 $P_{ia}$ 微分第二式，用第一式的微分把 $x_j$ 换成 $r$，得到
$$
        \sum_j(r_e\epsilon_{bde}P_{ia}P_{jb}F+P_{ia}L_{jd}F)
                                           =-\epsilon_{bda}P_{ib}F .
$$
乘 $K_{i,ad}$ 后右端给 $v_{i,b}P_{ib}F$。在左端第二项减去 $K_{j,ad}$ 不改总和，第一项对 $(i,a),(j,b)$ 取平均。再由总平移恒等式可减去含 $U_j-U_i$ 的项。最后核对
$$
             K_{ad}\epsilon_{bde}-K_{bd}\epsilon_{ade}
                          =\epsilon_{abg}\partial_e U_g .
$$
事实上与 $\epsilon_{abg}/2$ 收缩，左侧为 $K_{eg}-\delta_{eg}\operatorname{tr}K$。这就给出仿射消失和两条估计。

## 增删单个测量

对于 $k\in D$，取
$$
         F_k=F-\log p_{D\setminus k}(Y_{D\setminus k})
                          =\log p(Y_k\mid Y_{D\setminus k}).
$$
(1) 也逐项适用于 $F_k$，因为两份表都有精确刚性作用，删点后对该点的导数取零。并且任意 $i,b$ 都有
$$
              E[P_{ib}F_k\mid Y_{D\setminus k}]=0 .
$$
这里对 $i\ne k$ 同时微分分子及条件分母，两项都不能省。因而令
$$
       C_{ij}(F,U)=
             A_{ij,ab}(U)P_{ia}P_{jb}F+
                                B_{ij,ad}(U)P_{ia}L_{jd}F ,
$$
有
$$
      \boxed{\quad
        E\left[\sum_{i,j} C_{ij}(F_k,U)
                         \,\middle|\,Y_{D\setminus k}\right]=0 .
        \quad}                                                       \tag{2}
$$
特别是 $U$ 的二次项可以按增删点 $k$ 的位置任意指定。远处还可另给不能移动的真表，用下节的条件期望比较即可。

## 条件预测的版本

设 $Z$ 是包含外端所有真记录的附加资料，条件于场它不改变给定输出 $Y$ 的抽样。对一个中心或窗方向导数 $D_i$，写 $W_i=D_i\log p(Y_i\mid\Phi)$。当 $i\ne j$，
$$
       D_iD_j\log p_D(Y)=\operatorname{Cov}(W_i,W_j\mid Y).
$$
已在 $Y$ 中包含所给设计，若另给 $Z$，同一公式按真实条件律取右侧。给定 $Z$ 时不必有刚性不变性。

有两种用法。

* 若 $W_i,W_j$ 连同两窗都离 $Z$ 远，且给定 $Y$ 后两窗与 $Z$ 的条件互信息 $\le e$，则把上式右边改为另给 $Z$ 的版本，误差在任意固定 $L^p$ 中至多为 $C_p e^{c_p}$ 乘两份固定高矩。这由条件 Pinsker、截断和 Hölder 得到。对相距很远的 $i,j$，若给定 $Y$ 后两者间条件互信息 $\le e$，右边本身有同一上界。给定 $Y_{D\setminus k}$ 后 $\{i,j\}$ 与 $k$ 的相应上界可以控制 $D_iD_j F_k$，只需在 $k$ 与两窗都远时使用。
* 对不能移动的外端 $Z$，先在不含 $Z$ 的表上将 (2) 内的和用 (1) 换成 $\sum_i v_{i,b}P_{ib}F_k$。若 $i$ 离 $k$ 远，则 $P_{ib}F_k$ 是给定 $Y_{D\setminus k}$ 后增读第 $k$ 点对第 $i$ 点速度 $W_i$ 的预测增量，可直接用两点分隔的小量。若 $i$ 靠近 $k$，把 $P_{ib}F_k$ 换为 $P_{ib}\log p(Y_k\mid Y_{D\setminus k},Z)$。误差是给定全部测量及给定删点表时各自再加 $Z$ 产生的预测增量之差。$i=k$ 时只有第一项。两份增量仍只用 $W_i$ 与 $Z$ 的分隔。换过的条件对数导数给定 $Y_{D\setminus k},Z$ 后均值严格为零。这样即可控制 (2) 中总和对 $Z$ 的预测，不对 $Z$ 求导，也不对带 $Z$ 的条件律使用刚性运动。

## 平移锚点的余项

给常二阶导张量 $D_{d,ef}=D_{d,fe}$，取二次多项式 $U_d(x)=D_{d,ef}x_e x_f/2$。由仿射消失，$C_{ij}(F,U)$ 只读 $r$ 和这些二阶系数，故可定义张量 $T_{ij}(F)$ 使
$$
                   T_{ij}(F):D=C_{ij}(F,U).
$$
在 (1) 任意一项代入 $x_i$ 处的 Taylor 多项式，首项正是 $T_{ij}(F):\nabla^2 U(x_i)$。下一项是三次多项式给出的 $A,B$，费用分别为 $O(|r|^3),O(|r|^2)$ 乘 $U$ 的三阶导数。再下误差各多一个 $|r|$，用四阶导数。反演以 $x_i$ 为心，并将窗口方向一起反演时，$P$ 变号，$L$ 不变。故首项的近点读数关于场及设计的共同反演为偶，下一项为奇。

两张设计之间，设用若干次增删单点连接。把给定的二阶测试张量 $\psi(x_i)$ 乘在第 $i$ 点上，作一次增删 $k$ 时有
$$
 \sum_{ij} T_{ij}(F_k):\psi(x_i)=
    \left(\sum_{ij}T_{ij}(F_k)\right):\psi(x_k)
    +\sum_{ij}T_{ij}(F_k):\left(\psi(x_i)-\psi(x_k)\right).
                                                                    \tag{3}
$$
第一项正可用 (2)。第二项的首阶多一个 $x_i-x_k$，在以 $x_k$ 为心的共同反演中为奇，二阶余项为普通局部量。对以点为锚的随机设计，先平均邻域及输出噪声，再把锚点的空间积分移给外测，也给出同一阶数及奇偶性。这里要求设计和增删顺序的联合律保留反演，例如独立随机排序。
