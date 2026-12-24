# 一个周期时冻结符号的两点方程没有外侧通量

**研究推导，待复核。** 三维最近邻 XY，$m_*=0$，任取有非零格周期 $v$ 的 Gibbs 态 $\eta$。无需在 $v$ 下遍历。把[互伴随方程](../../../ising-to-o-n/work/embedding/association/adjoint.md#角与位置一起变化)作用于实际符号二点减正边界协方差。以另一色的实际二点作测试，沿一个周期重复同一读数，能无损地取横向对数截断极限。下文给出一个带非负系数但仍保留第二色实际二点符号的恒等式。

## 定义和结论

取 $X_i=r_i\sigma_i,Y_i=u_i\tau_i$，$r_i=\cos\alpha_i,u_i=\sin\alpha_i$，$0<\alpha_i<\pi/2$。用[给定振幅及两色尾](../../../ising-to-o-n/work/embedding/association/split.md#符号的极端条件核)后的实际核 $K_X,K_Y$，以及同样振幅下第一色的正边界核 $P_X$。即使 $\eta$ 不极端，给定振幅及两色尾后两核也独立。设
$$
 \begin{aligned}
    G_{ij}&=K_X(\sigma_i\sigma_j),&
    T_{ij}&=K_Y(\tau_i\tau_j),\\
    M_i&=P_X(\sigma_i),&
    C_{ij}&=P_X(\sigma_i\sigma_j)-M_i M_j,\\
    A_{ij}&=G_{ij}-C_{ij},&
    b_{il}&=\beta u_i r_l\mathbf1_{i\sim l},\\
    D_i&=\sum_l b_{il}\big[P_X(\sigma_i\sigma_l)-G_{il}\big],&
    L_{ij}&=-M_i\partial_i M_j+D_i C_{ij}.
 \end{aligned}
$$
$\partial_i$ 表示改变 $\alpha_i$ 时按两种边强变化对各核作相应的有限重加权。因 $\partial_i M_j\le0$，$D_i\ge0$，有 $L_{ij}\ge0$。另有 $0\preceq A\preceq G$，由[协方差序 (2)](../../../ising-to-o-n/work/embedding/association/hessian.md#两个鬼点间的作用)。这里 $A$ 的对角是 $M_i^2$。

对固定根 $o$，令 $d(i)$ 是 $i$ 到直线 $o+\mathbb R v$ 的欧氏距离。取 $R\ge3$，
$$
       f_R(i)=\max\left(0,1-\frac{\log(1+d(i))}{\log R}\right).
$$
对任何实奇函数 $F\in C^1([-1,1])$，
$$
   \boxed{\begin{aligned}
    &\eta\!\left[M_o^2\big(r_o^2F'(u_o)-u_o F(u_o)\big)\right]\\
    &\hspace{8mm}= \sum_i f_R(i)\,
                    \eta\big[r_oF(u_o) T_{io} L_{io}\big]
               +O_{\beta,v,F}\left((\log R)^{-1/2}\right).
   \end{aligned}}                                                    \tag{1}
$$
每条平行于 $v$ 的格线上的级数绝对收敛。对全格求和的次序是先取这些级数，再令 $R\to\infty$。特别地 $F(u)=u$ 时左边为 $\eta[M_o^2(r_o^2-u_o^2)]$。下面也给出使左边严格正的测试。

## 一次分部积分

用
$$
  V_i^X=-\sum_l b_{il} G_{il},\qquad
  V_i^Y=\sum_l b_{li}T_{il}
$$
表示固定删点资料后角密度对数导数的两项。取矩阵列，定义
$$
  (Q_X B)_{ij}=(\partial_i+V_i^X)B_{ij}+\sum_l b_{il}B_{lj},
   \qquad
  (Q_Y B)_{ij}=(-\partial_i-V_i^Y)B_{ij}+\sum_l b_{li}B_{lj}.
$$
有
$$
              Q_X G=0,\qquad Q_Y T=0,\qquad Q_X A=-L .
$$
前两式把角微分带入符号核，添入的 $\sigma_i$ 或 $\tau_i$ 与原项消去。第三式在 $Q_X C$ 中把 $V_i^X$ 先换成正边界版本 $V_i^X-D_i$，于是正边界的完整二点和单点都被消去，只留 $-M_i\partial_i M_j$。恢复后加上 $D_i C_{ij}$。

用 $H_{ij}=T_{ij}r_j F(u_j)$，则
$$
        (Q_Y H)_{ij}=-\mathbf1_{i=j}
                             \big(r_j^2 F'(u_j)-u_j F(u_j)\big).
$$
对任意有限支撑的实 $\chi$，把 $Q_X(\chi A)$ 与 $H$ 按第一下标配对，对 $\alpha_i$ 分部积分，用 $Q_Y$ 作用到 $H$。在 $\alpha_i=\pi/2$ 第一色该点独立无偏，$A_{ij}=0$。在 $\alpha_i=0$，若 $i\ne j$ 则 $T_{ij}=0$，若 $i=j$ 则 $F(0)=0$。没有端点项。所得等式是
$$
 \begin{aligned}
   &\sum_i\chi_i\eta[L_{ij}H_{ij}]
     -\chi_j\eta\big[M_j^2(r_j^2F'(u_j)-u_jF(u_j))\big]\\
   &=\sum_{i,l}(\chi_l-\chi_i)\,
                       \eta[b_{il}A_{lj}H_{ij}].
 \end{aligned}                                                       \tag{2}
$$
这里及下文均用实际的随机振幅。单点分部积分可先给定删去该点的两套符号核。各导数只涉及至多六条边的有限改动，均有界。

## 电流对照

取有限点集 $B$，把 (2) 的右边对 $j\in B$ 求和。对固定资料，将 $A,T$ 写成 Gram 矩阵。用两组向量的张量积作 Cauchy，随后用 $A\preceq G$。合计绝对值至多为
$$
          \eta\!\left[
          \left(\sum_{i,l}(\chi_l-\chi_i)
                                 \beta Y_i X_l\mathbf1_{i\sim l}\right)^2
                                      \right]^{1/2}
          \eta\!\left[\left(\sum_{j\in B}X_jF(Y_j)\right)^2\right]^{1/2}.
                                                                    \tag{3}
$$
第一项的平方由角分部积分恰为
$\beta\sum_{\{i,l\}:i\sim l}(\chi_l-\chi_i)^2\eta(s_i\cdot s_l)$。
第二项取 $B$ 在一条格线上时至多为 $C_{\beta,F}\sqrt{|B|}$。

为说明第二项，只需对单点角函数 $g(\theta)=\cos\theta F(\sin\theta)$ 展开。它只有非零偶次谐波。由[任意 Gibbs 态的转动不变及外角比较](../../../ising-to-o-n/work/lee/phase/exterior.md#对-gibbs-态的推论)，不同位置 $g$ 的乘积均值绝对值至多为
$$
                    \|g\|_2^2\, \pi(s_0\cdot s_{j-l})^2 .
$$
确实只留等量异号的荷，任意外角的绝对矩不超过对齐值，二次以上同端点谐波再用[二荷上界](../xy/endpoint.md#结论)。可先作 Fejér 逼近。该核在直线上可和，甚至在整张坐标平面上可和。

## 各行的绝对收敛

由铁磁单点更新有 $0\le M_i\le6\beta r_i$。由 $A$ 半正定及精确对角得 $0\le D_i\le C_\beta r_i$。对正边界核用 Ising 的 GHS 三点比较，
$$
   -\partial_i M_j
      \le \sum_l b_{il}(M_l C_{ij}+M_i C_{lj}),
$$
见[逐环境磁化梯度](../../../ising-to-o-n/work/embedding/association/neumann.md#逐环境的梯度)。因此
$$
       0\le r_j L_{ij}\le C_\beta
                   \sum_{l:\,|l-i|_1\le1} r_l r_j C_{lj}.
$$
核 $P_{lj}=\eta(r_l r_j C_{lj})$ 逐项非负，且在半正定序下受 $\eta(X_l X_j)$ 控制。后一核的绝对值受参考态普通二点的一半控制，按[严格幂](../xy/endpoint.md#结论)在直线上可和。对从 $a,b$ 出发的两个等长周期点表，分别把每个表的全一向量代入 $P$，再用 Cauchy 得
$$
            \sum_{k,l=1}^m P_{a+kv,b+lv}\le C_\beta m .
$$
除以 $m$，由周期性和非负性送 $m\to\infty$，得 $\sum_{k\in\mathbb Z}P_{a+kv,b}<\infty$。这就给出所需的绝对收敛，常数不依赖两条线。

## 横向截断

取 $B=\{o+kv:1\le k\le m\}$，$\chi_i$ 为 $f_R(i)$ 乘 $i$ 到所给直线的正交投影参数落在 $[1,m]$ 的指标。对固定 $R$，有限条平行格线上的绝对收敛允许把 (2) 左边对 $j\in B$ 求和、除以 $m$ 再送 $m\to\infty$。其极限即 (1) 的右边主项减左边。这里可在 $\mathbb Z^3/\mathbb Z v$ 的每条轨道单独用 Cesàro 平均，$v$ 不必本原。

对右边，$\chi$ 的两端面代价是 $O_v(R^2)$。侧面在横向距离为 $l$ 阶的二进带内，每条边差为 $O(1/(l\log R))$，边数 $O_v((m+1)l^2)$。故
$$
       \sum_{\{i,l\}:i\sim l}(\chi_i-\chi_l)^2
                        \le C_v(m/\log R+R^2).
$$
(3) 除以 $m$ 再送 $m\to\infty$ 得到 (1)。

## 一个严格正的源

取 $F_\epsilon(u)=u/\sqrt{1-u^2+\epsilon}$。虽然 $F_\epsilon$ 本身没有一致上界，(3) 中的 $X_j F_\epsilon(Y_j)$ 却至多为一，故 (1) 的误差对这列测试一致。其左侧中
$$
 M_o^2\big(r_o^2F_\epsilon'(u_o)-u_oF_\epsilon(u_o)\big)
  =M_o^2\frac{r_o^4+\epsilon(r_o^2-u_o^2)}
                        {(r_o^2+\epsilon)^{3/2}}
           \longrightarrow r_o M_o^2 ,
$$
用 $M_o\le6\beta r_o$ 有统一有界支配。即使不交换右侧求和与 $\epsilon$ 极限，$M_o>0$ 在正概率上成立时，已经可以固定一个测试使左侧严格正。

实际上还可直接取极限得到
$$
      \boxed{\qquad
         \eta(r_o M_o^2)=
             \sum_i f_R(i)\eta[u_o T_{io} L_{io}]
                         + O_{\beta,v}\big((\log R)^{-1/2}\big).
            \qquad}                                                 \tag{4}
$$
为此说明在逐行绝对收敛中可以去掉 $r_o$。对任意 $l\ne o$，
$$
              \eta(r_l C_{lo})\le C_\beta\eta(r_l r_o C_{lo}) .
$$
固定其余振幅，把第一色正边界核中 $r_o$ 改成 $t$。在有限正边界图中，$C_{lo}(t)$ 乘本图配分的平方以后对 $t$ 有非负 Taylor 系数。确实两份独立符号取和差坐标，插入的是两枚差坐标的乘积，场只在和坐标上，每一项逐点积分非负。故在 $0<t<1/2\le s\le1$ 时，$C_{lo}(t)\le e^{12\beta} C_{lo}(s)$，配分比只改一颗星。传到正边界极限，再用实际自旋更新给出的 $r_o\ge1/2$ 的条件概率统一正下界即可。$l=o$ 的项直接有界。于是对固定 $R$ 可对右侧逐行取极限，得到 (4)。

(4) 在每个有非零最大磁化的根都给出非零总量。它没有把 $T_{io}$ 换成第二色正边界二点，也没有得到 $L$ 作用在实际二点上的收缩。即使两色都写出该式，仍不能排除同一环境中出现两种非平凡的实际符号核。
