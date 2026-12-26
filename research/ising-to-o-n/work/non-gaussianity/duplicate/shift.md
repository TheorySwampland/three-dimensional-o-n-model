# 平移单腿后的判别式与异常点对

**研究推导，待复核。** 取[空三轴的有限图](field.md)，记 $A_f=\sqrt2(s^1_f+\mathrm i s^3_f)$，$z_i=s_i^1+\mathrm i s_i^2$，$f\ge0$，允许任意确定的余轴实场 $h$。沿用 $K_{ij},l_{ij},W_{ij}$。另写
$$
 \begin{gathered}
      V_{ij}=\langle z_i\bar z_j\rangle_h,\qquad
      D_{ij}=\tfrac12\langle z_i z_j\bar z_f^2\rangle_h,\qquad
      b_i=D_{ii},\\
      B_{i|j}=\tfrac12\langle z_i z_f\bar z_j^2\rangle_h,\qquad
      C_{i|j}=\tfrac1{3!}\langle z_i z_j^2\bar z_f^3\rangle_h .
 \end{gathered}
$$
本页输出是逐点的 $K_{ij}$ 上界，尤其允许 $D_{ij}$ 在某些点对很小。除最后的应用外，所有比较都在有限图上。

## 只平移两处各一根腿

任取 $c_i,c_j\ge0$。有
$$
 \boxed{\quad
 K_{ij}\left(W_{ij}+2c_i C_{i|j}+2c_j C_{j|i}
                         +4c_i c_j D_{ij}\right)
      \le\left(l_{ij}+2c_iB_{i|j}+2c_j B_{j|i}+2c_ic_j V_{ij}\right)^2 .
 \quad}                                                            \tag{1}
$$
确实在[零方向多项式 (1)](field.md#额外的零方向)中固定 $z_i,\bar z_j$，另选两枚可选腿。将可选因子分别写成 $z_i+\sqrt2 c_i t,\bar z_j+\sqrt2 c_j t$，对 $\Re t>0$ 仍稳定，因为提出线性因子以后可选变量为其倒数。于是
$$
  \left\langle z_i(z_i+\sqrt2 c_i t)
    \bar z_j(\bar z_j+\sqrt2 c_j t)\,e^{tA_f}\right\rangle_h
$$
的根全在虚轴或恒为零。由[原判别式的展开](field.md#保留只有一根腿的端点)和
$\langle z_i\bar z_j e^{t A_f}\rangle_h=V_{ij}+t^2 D_{ij}/2$，这是 $x=t^2$ 的二次式。常数项为 $K_{ij}$，一次系数为 (1) 右边的括号，二次系数为左边括号的四分之一。判别式给 (1)。

## 用原场的磁根控制系数

以下从零场有限图出发，$N\ge4$，令 $h$ 是 $uM$ 这份场，$M=\sqrt2 s_f^4$ 用第四轴。原零场下 $\langle M^2\rangle_0=1$，置
$$
 \tau^2=1-\langle M^4\rangle_0/3,\qquad
 a_i=\langle z_i\bar z_f\rangle_0 .
$$
给量加上 $(u)$ 表示按这份场读取，以下 $u^2\tau\le L$，$L<\infty$ 固定。逐点有
$$
                  D_{ij}(u)\ge(1+L)^{-2}D_{ij}(0) .                \tag{2}
$$
此外在 $V_{ij}(0)>0$ 时，
$$
 \begin{gathered}
   J_{ij}=
     \left(\tau+\frac{a_i a_j}{V_{ij}(0)}\right) K_{ij}(0)
                   +\frac{B_{i|j}(0)B_{j|i}(0)}{V_{ij}(0)},\\
   \boxed{\quad K_{ij}(u)\le C_L\left[
       K_{ij}(0)+\tau^{-1}J_{ij}+\tau^{-2}b_i(0)b_j(0)\right].\quad} \tag{3}
 \end{gathered}
$$
(3) 的分母只有初图普通二点，没有 $D_{ij}$ 或 $W_{ij}$。

计算时将 $uM$ 旋转到 $uX_f^1$。令 $x=u^2$，写
$$
      m_{kl}(u)=
      \frac{\langle z_i^k\bar z_j^l e^{u X_f^1}\rangle_0}
           {\langle e^{u X_f^1}\rangle_0},\qquad
                 X_f^1=\sqrt2 s_f^1 .
$$
在第一、二轴作配对，按[场腿接法 (2)](../larger/pair.md#有限图上按磁端接法分开)得
$$
 \begin{aligned}
  2\langle z_i z_j e^{uX_f^1}\rangle_0/
                  \langle e^{uX_f^1}\rangle_0&=xD_{ij}(u),\\
   m_{11}(u)&=V_{ij}(u)+x D_{ij}(u)/2,\\
   m_{22}(u)&=K_{ij}(u)+x l_{ij}(u)+x^2 W_{ij}(u)/4 .
 \end{aligned}                                                     \tag{4}
$$
两正标签的[两侧交错 (4)](../../large-charge/uniformtilt.md#保留两侧的交错)与[球面稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)给 (2)。具体地，分母多项式因子写为 $1+\lambda_j x$，$\lambda_j$ 降序。单窗二阶四阶给逼近极限中 $\sum\lambda_j^2\to\tau^2/4$。取充分好的逼近使 $\lambda_1\le\tau$，两枚同号标签除去 $x$ 后的参数夹在 $\lambda_{j+2}$ 和 $\lambda_j$ 之间。正轴上因而至多损失前两因子。

## 用少两根腿的读数限制虚轴上的第一个根

先用正耦合连通图、正半径和严格正窗，不足时以极限逼近。下文记 $G=V_{ij}(0),K=K_{ij}(0)$，无场的 $B,b$ 省去参数。对 $1\le k,l\le2$，在 $m_{kl}$ 分子去掉原点的 $|k-l|$ 次幂，记余下根参数为 $\lambda^{kl}_j$，因子为 $1+\lambda^{kl}_j x$。由[两正两负的分解 (3)](../continuation/weight/middle.md#二荷插入的低次部分)，
$$
 \begin{aligned}
 m_{11}&=G(1+\lambda_1^{11}x)H_{11}(x),\\
 m_{12}&=\sqrt2\,u B_{i|j}(1+\lambda_1^{12}x)H_{12}(x),\\
 m_{21}&=\sqrt2\,u B_{j|i}(1+\lambda_1^{21}x)H_{21}(x),\\
 m_{22}&=K(1+\lambda_1^{22}x)(1+\lambda_2^{22}x)H_{22}(x)
                     =(K+qx+px^2)H_{22}(x).
 \end{aligned}                                                     \tag{5}
$$
每个 $H_{kl}$ 是删去前 $\min(k,l)$ 个分子因子后的余根比，在 $x\ge0$ 时至多一，在 $|x|\tau\le1/4$ 时为 $1+O(\tau|x|)$，负实小区间上还至少为一。各式可先在稳定逼近上使用，取系数极限和小圆盘上一致收敛后如上书写。比较根时保留每次加入一根腿的顺序，得
$$
      \lambda_2^{22}\le \lambda_1^{12},\lambda_1^{21}
                      \le\lambda_1^{11}\lesssim
                     \Lambda:=\tau+a_i a_j/G .
$$
最后一项来自 $[x]m_{11}\le a_i a_j$。确实由 (4)，$m_{11}$ 是同图场下第一轴两点 $\langle X_i^1 X_j^1\rangle$ 减 $xD_{ij}(u)/2$。第一轴两点的一次系数由[两对的正性](../summable/average.md#两对变量的正性)给出上界 $a_i a_j$。

取 $u=\mathrm i y$，$y^2=c/\Lambda$，常数 $c>0$ 充分小。在同份虚磁源下固定 $z_i,\bar z_j$，再各加一枚可选的相同标签，变量分别为 $-\mathrm i r,-\mathrm i s$。由稳定性和边界特化所得
$$
          m_{11}-\mathrm i r m_{21}-\mathrm i s m_{12}
                                        -rs m_{22}
$$
在 $r,s$ 上半平面乘积稳定，系数实，磁配分在所取位置非零。二元仿射式的 Rayleigh 不等式给
$$
             m_{11}m_{22}\ge m_{12}m_{21}.
$$
这个符号也可把关于 $s$ 的根写成 $r$ 的分式线性函数直接看出。由 (5)，$m_{11}\gtrsim G$，$|m_{12}m_{21}|\lesssim y^2 B_{i|j}B_{j|i}$，且 $1-y^2\lambda_2^{22}\ge1/2$。因此
$$
       q=K(\lambda_1^{22}+\lambda_2^{22})
                    \lesssim K\Lambda+B_{i|j} B_{j|i}/G=J_{ij}.    \tag{6}
$$
这里正是借少两根腿的多项式控制 $K\lambda_1^{22}$，该根本身不受与零荷相隔两位的交错直接控制。

## 余下的二次系数

有数值常数使
$$
                 p\lesssim b_i b_j+\tau q+\tau^2 K .                \tag{7}
$$
这是[带误差的判别式](../continuation/weight/middle.md#带误差的判别式)中保留常数项与一次项不同尺度的用法。取 $X=c_0/\tau$，$c_0>0$ 为充分小的数值常数。若 $p$ 大于 (7) 右侧充分大的常数倍，选择 $\lambda,\mu>0$ 使
$$
          \lambda\mu=1/(pX^2),\qquad
          \lambda b_i=\mu b_j=\sqrt{b_i b_j/p}/X .
$$
在 $uX_f^1$ 场上插入 $(1+\lambda z_i^2)(1+\mu\bar z_j^2)$。按 $x=Xz$，除去磁配分以后得
$$
 \begin{aligned}
        1&+\tfrac12 Xz(\lambda b_i(u)+\mu b_j(u))
                            +\lambda\mu m_{22}(u)\\
          &=1+z^2+O\left(c_0+\sqrt{b_i b_j/p}
                         +q/(pX)+K/(pX^2)\right)
                                     \qquad (|z|\le2).
 \end{aligned}
$$
这里 $b_i(u)$ 用两正标签的一致交错，模至多 $C b_i$。先固定 $c_0$，再取反设中倍数充分大，误差在 $|z-\mathrm i|=1/4$ 上小于 $|1+z^2|$。由 Rouché 定理原式在该小圆内有根，与[两平方因子的稳定性](../larger/pair.md#两个二次因子的判别式)矛盾。于是 (7) 成立。将 (6)、(7) 代入 (5) 最后一行，在正实轴使用 (4) 即得 (3)。

## 主窗的例外点对

取[强场余图](../largefield/row.md#结论)的三维零场最近邻模型，固定 $N\ge4$，$\beta_*$ 的偶周期热力学极限先取，假设 W 和可积二荷纪录 $b_r\lesssim (R/r)^{\rho_0}b_R$，$1<\rho_0<3/2$。以单轴方差为一的主特征窗作 $f$。用 $\pi_i=f_i a_i$ 作格盒上的概率。此时 $\pi_i\asymp R^{-3},a_i\asymp\sqrt{g_R}$。记
$$
       S_{ij}=1-D_{ij}(0)/(a_i a_j),\qquad
       E_\delta=\{(i,j):S_{ij}>\delta\}.
$$
在 $E_\delta$ 外，若 $0<\delta<1$，取 $c_i=c_j=b_R/\sqrt{g_R}$，由 (1)、(2) 得
$$
       \frac{K_{ij}(u)}{b_R^2}
       \lesssim_{L,\delta}
       \left(\frac{l_{ij}(u)}{b_R^2}+
        \frac{B_{i|j}(u)+B_{j|i}(u)}{b_R\sqrt{g_R}}+
                       \frac{V_{ij}(u)}{g_R}\right)^2 .             \tag{8}
$$
这里和下式在每个 $R$ 取充分准确的有限偶周期近似。由[极点尺度的横向核 (4)、(7)](../harmonic/strong.md#大矩阵元的行集合)，有
$$
        \pi^{\otimes2}(E_\delta)=o_\delta(\tau^2),\qquad
        V_{ij}(u)^2/g_R^2\text{ 关于 }\pi^{\otimes2}\text{ 一致可积}.
$$

再假定[没有纯接触磁子列](../continuation/scales/interval.md#结论)。则每个固定 $\delta>0$ 满足
$$
   \boxed{\quad
       \lim_R\sup_{u^2\tau\le L}
             \sum_{(i,j)\in E_\delta}\pi_i\pi_j K_{ij}(u)/b_R^2=0 .
        \quad}                                                      \tag{9}
$$
证明中仅在此处加上没有纯接触。取 $r=(1\vee|i-j|_\infty)\wedge R$。在此假设下，[区间增长 (2)](../continuation/scales/interval.md#全部半径上的二荷比较)给
$$
              V_{ij}(0)\gtrsim g_r,\quad
             b_r/g_r\lesssim_\xi(R/r)^\xi b_R/g_R
                                      \quad(\xi>0).
$$
而且在每一个半径都可使用某个固定指数小于三的宽纪录界。由[近远端三点界 (3)](../twoplane/regular.md#结论)，
$$
         B_{i|j}(0)\lesssim\sqrt{g_R}\,b_r,\qquad b_i(0)\lesssim b_R .
$$
确实 $z_f$ 中距 $j$ 超过 $r$ 的格点 $k$ 每项按 $g_{|k-j|} b_r$ 控制，在较近处按 $g_r b_{1\vee|k-j|}$ 控制。前一组用盒和，后一组用宽纪录的二荷轴值和 $\sum_{l\le r}l^2 b_l\lesssim r^3 b_r$，合计至多 $C R^3g_R b_r$ 再乘 $\|f\|_\infty$。距离零处取一的单位，用同点异号插入的绝对值上界。多出一根 $z_f$ 时再对距离求和得 $b_i(0)$ 的界。

于是由 (3) 和 $K_{ij}(0)\lesssim b_r^2$，
$$
     \frac{K_{ij}(u)}{b_R^2}\lesssim_L
        (R/r)^{2\rho_0}+\tau^{-1}(R/r)^{\rho_0+\xi}+\tau^{-2} .
$$
取 $\rho_0+\xi<3/2$。第一项在体积趋零的集合上一致可积，第二项用 Cauchy 及 $\pi^{\otimes2}(E_\delta)=o_\delta(\tau^2)$，第三项直接求和，即得 (9)。

(8) 中还需控制前两项的平方尾。这里未证明该项，也未在任意可积纪录上排除纯接触磁子列。
