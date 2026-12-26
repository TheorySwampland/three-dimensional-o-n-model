# 有号面窗的低频方向与局部方差

**条件推导，待复核。** 固定三维零场最近邻自由 XY 在 $\beta_\chi$ 的全格态，假设[标准柱曲率](../../os/vector/twist.md)一致有界。置
$$
             \alpha=1-2\epsilon,\qquad b=1+2\epsilon=2-\alpha ,
$$
$\epsilon\in(0,1/2)$ 取自[小接线的严格幂次](../smoothing/pin.md)。本页为[有号系数的小簇](signed.md)准备两个尺度估计。所有 Fourier 积分按归一 Haar 测度作。

## 面内权重

写 $G(x)=E s_0^1s_x^1$，$X_h=\sum_{|x|_\infty\le h}G(x)$，$B_h=1+\sum_{1\le m\le h}X_m/m$，其中和只取二幂，$h\ge1$。由[任意起点的尺度比](../smoothing/scale.md)得
$$
         B_H\le C(H/h)^\alpha B_h,\qquad H\ge h\ge1.                 \tag{1}
$$
在平面 $x\in\mathbb Z^2$ 上取
$$
      Z_x=u s_{(x,0)}^1+v s_{(x,1)}^1,\qquad
     u,v\ge0,\quad c\le u+v\le C .
$$
允许 $v=0$。对实系数 $a$ 支在边长 $O(L)$ 的方块内，$L\ge2$，令
$$
            V(a)=E\left(\sum_x a_x Z_x\right)^2 .
$$
协方差的平面谱密度 $W$ 满足
$$
     W(p)\asymp B_{\max(1,1/|p|)},\qquad
          V(a)=\int W(p)|\widehat a(p)|^2\,dp .                       \tag{2}
$$
确实，按[三维频率比较](../../infrared/scale.md)，$G$ 的密度在 $(p,t)$ 上与 $X_{\max(1,\lfloor 1/|(p,t)|\rfloor)}$ 可比。乘 $|u+v e^{it}|^2$ 再对 $t$ 积分即可。在 $|t|\le1$ 该因子有常数下界，按二进层对 $t$ 求和；$|t|\ge1$ 只付常数。特别地，$W$ 在原点以外有限且有正常数下界。半径 $h$ 的面片中每一行二点和至多 $C B_h$，由[面方差 (1)](../screen/cluster.md#磁量单位)及正二点给出。

## 选择一个尺度

固定足够小的 $\rho>0$，写 $\Pi_h$ 为 $|p|\le\rho/h$ 的正交频率投影。若 $a\ne0$ 且
$V(a)\ge C_\rho\|a\|_2^2$，存在二幂 $1\le h\le C L$ 使
$$
     B_h\|\Pi_h a\|_2^2\ge c_\rho V(a)/\log(2L),\qquad
     h\ge c_\rho\left(\frac{V(a)}
                 {\log(2L)\|a\|_2^2}\right)^{1/\alpha}.               \tag{3}
$$
先说明很低频率可略去。取固定光滑紧支截断在 $a$ 的支撑上一致为一，尺度为 $L$。其 Fourier 核模至多 $C_N L^2(1+L|p|)^{-N}$，由格差分分部求和即得。用它卷积 $\widehat a$ 后作带权 Cauchy，由 (1)、(2)，对 $|p|\le1/L$，
$$
               |\widehat a(p)|^2\le C L^2 V(a)/B_L.
$$
故 $|p|\le c_0/L$ 的方差占比至多 $C c_0^{2-\alpha}$。选 $c_0$ 小使之小于 $1/4$。$|p|\ge\rho$ 的方差占比也小于 $1/4$，只需增大 $C_\rho$。余下频率按 $\rho/(2h)<|p|\le\rho/h$ 求和，由 (2) 得到 (3) 第一式，第二式由 (1) 及 $\|\Pi_h a\|_2\le\|a\|_2$ 给出。

## 平滑局部化

固定紧支光滑实窗 $\psi$，$r\ge1$ 为整数，$\psi_j(x)=\psi(x/r-j)$，$j\in\mathbb Z^2$。则
$$
                       \sum_j V(\psi_j a)\le C_\psi V(a).            \tag{4}
$$
不能在这里先把 $a$ 换成绝对值。令 $d$ 表频率环面上到零的距离。对任意足够大的固定 $N$ 有
$$
 \sum_j|\widehat{\psi_j a}(p)|^2
      \le C_N\int r^2 (1+r d(p-q))^{-N}|\widehat a(q)|^2\,dq .
$$
在卷积公式中把 $p-q$ 写成 $(y+2\pi m)/r$，$y$ 取一个周期，$m$ 取模 $r$ 的两维代表表。相位只留下 $e^{-ij\cdot y}$。对 $j$ 用 Parseval 后，对代表表用 Cauchy；各权 $r^{-2}|\widehat{\psi_0}((y+2\pi m)/r)|$ 由格差分界可求和，即得上式。

再对 $p$ 积分。卷积权保持 $W$ 的上界，因为
$W(p)/W(q)\le C\max(1,(d(q)/d(p))^\alpha)$。
在 $d(p)\ge d(q)/2$ 直接积分核，在补集用 $d(p-q)\ge d(q)/2$，余下积分至多 $C r^2 d(q)^2(1+r d(q)/2)^{-N}$。由此即得 (4)。
