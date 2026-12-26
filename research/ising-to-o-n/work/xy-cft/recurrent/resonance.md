# 两座近等势球壳给出同组接触的完整扣除

**研究推导，待复核。** 取[带噪测试的二次势极限](tilt.md)中的双线性正测度 $A$、连续势 $t\ge0$ 和径向协方差 $G$。这里 $A$ 对两坐标对称，满足近对角估计 (1)。对壳厚比例 $\delta\to0$，各自沿正规列 $h\to0$ 取
$$
      B_\delta(dz)=\lim_h A_h^{-1} A(p_z,p_z)\,dz,\qquad
                    B=\lim_\delta B_\delta .
$$
按[小窗的一根腿 (3)](opposite.md#小窗的一根腿)或其正测度上包络，可要求 $B_\delta$ 在紧盒上质量一致有界。下文均为局部弱收敛。假设[该文 (2)](tilt.md#两个逆核)对每个 $B_\delta$ 成立。记
$$
    R_t=(1+tG)^{-1},\qquad G_t=G R_t,\qquad
    F(f,g)=\tfrac12(fGg+gGf),\qquad C(f,g)=A(f,g)-B(F(f,g)).
$$

## 结论

任意非负连续紧支 $f,g$ 有
$$
              \boxed{\qquad C(R_t f,R_t g)\ge0 .\qquad}             \tag{1}
$$
$t=0$ 时即 $0\le C\le A$ 作为测度。只用两个位置的共同非负质量 $t$。证明使用额外一对相反的势，大小在无质量协方差的许可范围内，不需要以局部平方的正指数测试。

## 非负势下的核

$G_t$ 有非负积分核，在对角线外连续，且在紧区 $G_t=G+O_t(1)$。后两性质由
$$
           G_t=G-GtG+GtG_t tG
$$
及 $G$ 的行在 $L^2$ 中连续得出。对第一项性质，写[协方差的正质量混合](boundary.md#分解及尺度)
$G(r)=r^{-1}\int e^{-mr}d\omega(m)$。先把 $m$ 限在有界区间，向上取整到有限个严格正的质量，再以区间扩张和网格缩小逼近。所得核受 $G$ 支配，逐点收敛于非零距离，故在固定盒内 Hilbert–Schmidt 收敛，逆变换后的算子也收敛。只须对有限个严格正的质量证明保正。

在全空间上该卷积的 Fourier 乘子为 $g(|\xi|^2)$，$g(s)=\sum_j c_j/(s+m_j^2)$，各 $c_j>0$。取常数 $T>\|t\|_\infty$。$g/(1+Tg)$ 仍为同形正和，因为 $1+Tg$ 在相邻极点之间及最负极点左侧各有一个单根，留数 $-1/(T^2g')$ 严格正，无多项式余项。相应的 $G_T$ 是非负卷积核，且 $T\|G_T\|_{2\to2}<1$。故 $\sum_{j\ge0}(G_T(T-t))^jG_T$ 保正，它正是 $G_t$。对紧支势，将等式 $G_t=G-GtG_t$ 限于含支撑的紧盒，就与盒上定义相同。取极限得结论。

## 固定质量后的球壳界

对每个 $\delta$ 定义
$$
     A_t(f,g)=A(R_t f,R_tg)+B_\delta\big(t(G_t f)(G_t g)\big).
$$
在本节暂略去 $A_t$ 对 $\delta$ 的依赖。由[二次势极限 (2)](tilt.md#两个逆核)取 $w=0$，这是正测度。再用
$$
       (1+(t+w)G)=(1+wG_t)(1+tG)
$$
及相反号的等式，得到
$$
 A_t\big((1+wG_t)^{-1}f,(1-wG_t)^{-1}g\big)\ge0
        \qquad\big(\|G^{1/2}wG^{1/2}\|<1\big).                       \tag{2}
$$
而且
$$
               A_h^{-1} A_t(p_z,p_z)\,dz\longrightarrow B_\delta .
                                                                    \tag{3}
$$
第一项的变换误差同[带倾斜协方差 (5)](tilt.md#带倾斜协方差的有限个系数)。第二项在取壳心积分后用
$\sup_x\int |(G_t p_z)(x)|^2\,dz\lesssim_t 1$，在给定紧区由 $G$ 的局部平方可积性及 Jensen 得到，故除以 $A_h$ 后消失。

## 同时保留两根负修正

取壳心 $x,y$ 在一固定紧区内，彼此距离大于某个固定 $l>0$。用相同的 $h,\delta$ 及壳形状作 $p_x,p_y$。取 $e=e(\delta)>0$，趋零，足以使
$$
  \sup_{\operatorname{supp}p_x} G p_x\le (1+e)A_h,qquad
  \sup_{\operatorname{supp}p_x} G_t p_x\le (1+2e)A_h
$$
及 $y$ 的同式成立，见[薄球壳 (2)](star.md#一族近乎等势的概率窗)。这里 $h$ 先充分小；在另一球壳上的势则至少为 $(G_t(x,y)-e)_+$。设
$$
     \theta=(1+3e)^{-1},\quad
     b=\frac{\theta}{1+\theta(1+2e)},\quad
     c=\frac b{A_h}(G_t(x,y)-e)_+,\quad
                     w=\frac\theta{A_h}(p_y-p_x).
$$
两个单壳势的协方差夹心范数各至多 $\theta(1+e)$，由 Schur 检验。因它们各自非负，差的自伴范数也至多此数，故 (2) 可用。

令 $P=p_x-cp_y$、$Q=p_y-cp_x$。则
$$
             (1+wG_t)P\ge0,\qquad (1-wG_t)Q\ge0.
$$
确实第一式在 $x$ 壳上的系数至少为 $1-\theta(1+2e)$，在 $y$ 壳上至少为
$-c+\theta(G_t(x,y)-e)_+/A_h-c\theta(1+2e)=0$，第二式交换两壳。于是 (2) 给出
$$
        (1+c^2)A_t(p_x,p_y)\ge c\big(A_t(p_x,p_x)+A_t(p_y,p_y)\big).
$$
对非负连续测试在 $(x,y)$ 上积分，先送 $h\to0$。左边的两枚概率窗给近似恒等，$c^2\to0$ 一致。右边用 (3)，得
$$
        A_t(dx,dy)\ge b\,(G_t(x,y)-e)_+
             [B_\delta(dx)\,dy+dx\,B_\delta(dy)]
                                       \quad(|x-y|>l).              \tag{4}
$$
再送 $\delta\to0$，$b\to1/2$，最后送 $l\downarrow0$。右边在对角线上没有质量，左边非负。得到
$$
    A(R_t f,R_t g)+B\big(t(G_t f)(G_t g)\big)
                         \ge\tfrac12 B(fG_t g+gG_t f).
$$
因 $R_t f=f-tG_t f$，这正是 (1)。

## 保留另一组

若 $A$ 已用另一组的两条外腿和任意带噪重叠多项式的平方测试，则本页的 $B_\delta$ 是相应三位置极限与同一测试的配对，$B$ 也如此。因而 (1) 对该组仍保留平方正性。$B(v)$、$v\ge0$ 同样保留，直接由 $A(p_z,p_z)$ 的非负性取得。所用窗口先取连续紧支，一切等式和正性以此为准。取壳厚与半径的极限时，只须对未配对的正测度取共同局部弱极限，另一组的每个固定连续测试随后都可使用。
