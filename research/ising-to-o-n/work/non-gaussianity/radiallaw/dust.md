# 余向量场只能来自磁质量消失的符号块

**研究推导，待复核。** 取[实向量场](vector.md)的设定及共同子列。固定一根实色，在格点对各轴作[逐轴 FK 分解](../reconnect/sign.md#两轴的独立符号)。本轴磁场记作 $X$，余向量场的相应坐标记作 $V$，置 $U=b X+V$。$c$ 为本轴的全图开块，$\sigma_c$ 为其符号，$u_c(h)$ 为 $[h]_s$ 的块磁质量，即
$$
       X_s(h)=\sum_c \sigma_c u_c(h),
             \qquad u_c(h)=\sum_{j\in c}[h]_s(j)|X_j|.
$$
记 $a_{c,\epsilon}(h)$ 为[非负符号表示 (6)](vector.md#每根实轴上的符号系数)，始终先取格距极限再送 $\epsilon$ 到零。

## 结论

给定非负光滑紧支的 $h,h_0$，$h_0\ge h$，任意固定 $\delta>0$ 下
$$
  \boxed{\qquad
        \lim_{\epsilon\downarrow0}\limsup_s
          \mathbb E\sum_{c:\ u_c(h_0)>\delta}
                 |a_{c,\epsilon}(h)-b u_c(h)|^2=0 .
         \qquad}                                                    \tag{1}
$$
若 $h_0$ 在 $h$ 的支撑邻域上还不小于一，则
$$
  \boxed{\qquad
      H(h,h)=\lim_{\delta\downarrow0}\limsup_{\epsilon\downarrow0}
         \limsup_s\mathbb E
                     \sum_{c:\ u_c(h_0)\le\delta}a_{c,\epsilon}(h)^2 .
         \qquad}                                                    \tag{2}
$$
这里内两层也可均用下极限。$H(h,h)=\iint h(x)H(x-y)h(y)\,dx\,dy$。未证明右侧为零。关键在于把 $a_{c,\epsilon}-b u_c$ 逼近成非负块系数。

## 一份只读磁平方的筛选

取非负紧支光滑概率母窗 $\eta$，$C=\int\eta(u)|u|^{-1}du$，以 $\eta_{l,x}(y)=l^{-3}\eta((y-x)/l)$ 表尺度 $l>0$ 的平移。定义
$$
          A_l(x)=\frac l{2 C}\int \eta_{l,x}(y){:X(y)^2:}\,dy .
$$
取 $l_j\downarrow0$ 足够快，至少有 $l_{j+1}\le l_j/2$，写 $B_n=n^{-1}\sum_{j=1}^n A_{l_j}$。则
$$
    \begin{aligned}
        \int h B_n X\longrightarrow X(h),\qquad&
        \int h B_n^2 X\longrightarrow X(h),\\
        \int h B_n V\longrightarrow0,\qquad&
        \int h B_n^2 V\longrightarrow0
    \end{aligned}                                                    \tag{3}
$$
均在二阶范数下。积分是用固定平滑宽度的随机光滑测试乘场，先按有限和读取。

下行由[余项条件矩 (1)](vector.md#结论)即得。事实上 $l\le m$ 时
$|\mathbb E[A_l(x)A_m(x)]|\le C_\eta l/m$，因为 $G^2$ 的较宽平滑给 $O(m^{-2})$。故 $\sup_x\|B_n(x)\|_4\lesssim n^{-1/2}$，用二阶高斯 Wick 项的矩比较。将 $\mathbb E[V\otimes V\mid X]=H$ 代入，由 $|H|\lesssim G$ 即证。

上行第一项只需 $A_l X\to X$。在 $A_l(x)X(x)$ 中，一次缩并给 $X$ 由质量一、半径 $O(l)$ 的近似单位平滑。所余三次 Wick 项的积分方差在 $|x-x'|\ge C'l$ 部分至多
$$
            C_h l^2\int_{C'l\le |z|\le C_h}|z|^{-3}\,dz=o(1).
$$
在近处先按 $l$ 缩放，只有单边和重边的可积局部奇性，这部分至多 $C_h l^2$。

还需
$$
                   \sup_{0<l<1}\left\|\int h A_l^2 X\right\|_2<\infty .
                                                                    \tag{4}
$$
按 Wick 展开，每一侧有一个普通位置和两个平滑平方，共五腿。两侧间至少一条边。在 $|x-x'|\ge C'l$ 时取一条跨边付 $O(1/|x-x'|)$，其余四条在各自尺度支付 $O(l^{-4})$，由四个平方窗前的 $l$ 抵消。对每侧内部边，固定一个位置 $x$ 或 $x'$，其余位置按有界域内有界密度积分，放缩后的界来自各点度数至多二与 $G^2$ 局部可积。两侧靠近时将 $x'$ 也并入 $l$ 级积分，全部五条边费用 $O(l^{-5})$，积分多出 $O(l^3)$，故有界。

固定 $l$ 时，有
$$
           \int h A_l (A_m X-X)\longrightarrow 0 \quad(m\downarrow0)
$$
于二阶范数。可将随机光滑测试 $h A_l$ 按一座固定大盒的 Fourier 级数展开。系数四阶范数任意快递减，因为固定平滑的导数有界于每个固定阶范数。对确定的 Fourier 基乘紧支截断，$A_m X-X$ 积分后有一致四阶上界，来自上面的二阶证明只用测试模上界，及至多三次高斯项的矩比较。因此可逐项取限。现在递归选择 $l_j$，使对每个 $i<j$ 相应的误差至多 $1/j$。将 $B_n^2 X$ 展开，对角项用 (4)，非对角项用两层逼近，便得 (3) 余下的结论。

由 (3)，
$$
          \int h(x)(1-B_n(x))^2 U(x)\,dx\longrightarrow V(h)
                              \qquad\text{于二阶范数}.              \tag{5}
$$

## 保留格点符号

令
$$
                d_{c,\epsilon}=a_{c,\epsilon}(h)-b u_c(h).
$$
则
$$
        \lim_{\epsilon\downarrow0}\limsup_s
                    \mathbb E\sum_c (d_{c,\epsilon})_-^2=0 .         \tag{6}
$$
给出格点逼近的顺序。记 $U_\epsilon$ 为[向量场 (2)](vector.md#结论)中尚未对另一轴平均的有限平滑式。对固定 $n$，可先用光滑非负分割的有限和
$$
              \sum_l (1-B_n(x_l))^2 U_\epsilon(h_l),
                     \qquad \sum_l h_l=h,\quad h_l\ge0              \tag{7}
$$
逼近 (5) 左侧。确实先把对应的 $U(h_l)$ 代入，缩小分割片直径时二阶误差消失。对 $V$ 用条件二点，对 $X$ 可用 Wick 展开，或如 (4) 后的 Fourier 逼近，空间光滑核的各阶导数在固定 $n$ 下有界。用分割时，因 $B_n$ 本身在固定尺度平滑，展开高斯配对后，把系数中心从 $x$ 移到 $x_l$ 的测试高度误差至多为常数乘片直径；其余端按度数至多二的可积核控制。固定分割后送 $\epsilon$ 到零，(7) 中的 $U_\epsilon$ 给 $U$，即使再乘磁平方多项式也如此。可用[恢复矩阵的参考计算](vector.md#恢复矩阵本身)，二次误差只涉及至多两份 $Q$，在参考高斯模型中有全部固定阶收敛。

固定 $n$、分割和 $\epsilon$，在 (7) 中以极细的磁平滑平方再减去均值逼近各 $B_n(x_l)$。在格点上把每份这样的平方对全部块符号取条件均值。按[同色分离 (1)](../reconnect/sign.md#两轴的独立符号)，这个更改在先格距后极细平滑的二阶范数中消失，并可与 (7) 的其它因子相乘，因固定 $\epsilon$ 时其它因子有全部固定高矩。这里的细平滑平方在格距极限后是定阶高斯多项式，所有定阶范数在取细极限时有界。作完更改的块读数不再依赖符号。接着将 (7) 整体对辅助轴符号平均，就只留下 $\sum_c \sigma_c a'_c$ 的形式，其中 $a'_c\ge0$，因为平方乘子非负且 $h_l\ge0$。

在同一次辅助轴平均中，$U_\epsilon(h)-b X_s(h)$ 的格点式成为 $\sum_c \sigma_c d_{c,\epsilon}$。两份差的二阶范数不增。由 (5) 和前述逼近，在先取格距上极限、再取 $\epsilon$ 上极限后，其平方误差可任意小。具体是先固定 $n$，再固定分割，格点的极细平滑须在每个固定 $\epsilon$ 下另取。最后再缩小分割、送 $n$ 到无穷。由独立块符号，平方误差就是 $\mathbb E\sum_c |a'_c-d_{c,\epsilon}|^2$，故 (6) 成立。

## 分离

由[条件均值 (1)](vector.md#结论)，
$$
       \lim_{\epsilon\downarrow0}\lim_s
           \mathbb E\sum_c d_{c,\epsilon}u_c(h_0)
                          =\mathbb E[V(h)X(h_0)]=0 .
$$
$\mathbb E\sum_c u_c(h_0)^2$ 有界，故由 (6) 可在左边给 $d_{c,\epsilon}$ 取绝对值。这给出 $\sum_{u_c(h_0)>\delta}|d_{c,\epsilon}|$ 趋零于一次均值。

再注意 $\sum_c d_{c,\epsilon}^2$ 在此双重极限中一致可积。事实上固定一处充分小的 $\epsilon_0$，先以 $d_{c,\epsilon_0}$ 换掉 $d_{c,\epsilon}$。两表之差的平方和均值上限受
$\mathbb E|U_\epsilon(h)-U_{\epsilon_0}(h)|^2$ 控制，因辅助符号平均是收缩。由 (2) 的构造该量在两平滑宽度趋零时消失。固定 $\epsilon_0$ 下的平方和有二阶矩上界，对全部符号条件 Jensen 后用固定平滑的四阶范数即可。遂得 (1)。

最后，全部 $\mathbb E\sum_c d_{c,\epsilon}^2$ 趋于 $H(h,h)$，由[符号表示 (6)](vector.md#每根实轴上的符号系数)及 $V(h)$ 的二阶矩即知。去掉大块用 (1)，在小块上删去 $b u_c(h)$ 由[同色小块 (2)](../reconnect/sign.md#任意小团簇的总贡献)，便得 (2)。
