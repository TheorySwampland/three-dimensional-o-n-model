# 有序时化学势增压超过刚度二次项的定量下界

研究推导，待复核。三维最近邻单位球面，固定有限 $N\ge3$，$\beta$ 在有序集的任一紧子集。令 $m=m_*(\beta)$，$\rho$ 为零场体刚度，$g(\mu)$ 为单平面零场化学势增压，$e=g^*$。则对充分小的 $|\mu|,|v|$，
$$
 \boxed{\qquad
      g(\mu)\ge \tfrac12 \rho\mu^2+c|\mu|^{16/5},\qquad
      e(v)\le \frac{v^2}{2\rho}-c'|v|^{16/5}.
       \qquad}                                                       \tag{1}
$$
所需的 $\sqrt h$ 修正系数只在 $N\ge3$ 时严格正。这里没有给出最优的下一阶，也没有给出不同温度的刚度单调性。

## 同平面实场的割线

按[联合压强](ramp.md)取同一平面内的实场 $hX$，令 $\mathcal P(\mu,h)$ 为两种扰动的体增压，$P(h)=\mathcal P(0,h)$，$\rho(h)$ 是实场的二阶角响应。按[有序区的场修正](../thermal/correction.md#结论)，
$$
       0\le P(h)-m h\le C h^{3/2},\qquad
       \rho(h)=\rho+\frac{N-2}{4\pi}\sqrt{\frac m\rho}\sqrt h
                                  +o(\sqrt h).
$$
在 $H=|\mu|^{8/5}$ 且 $|\mu|$ 充分小时，
$$
        \mathcal P(\mu,H)
          \le P(H)+\tfrac12\mu^2\rho(H)+ C\mu^4/H
          \le \tfrac12\mu^2\rho+H[m+C|\mu|^{4/5}].                  \tag{2}
$$
确实[同平面上界 (1)](ramp.md#结论)只需
$$
                H^2\sum_x x_1^4 e^{|\mu x_1|}T_H(x)\le C/H .
                                                                    \tag{3}
$$
下节说明保留指数权的方法。

已知 $g(\mu)\ge\rho\mu^2/2$，见[各温度的刚度系数](../../../ising-to-o-n/work/continuity/pressure-reverse.md#定理)。用 $h$ 方向凸性及 (2)，在 $0\le h\le H$ 有
$$
          \mathcal P(\mu,h)-g(\mu)
             \le (h/H)[\mathcal P(\mu,H)-g(\mu)]
             \le h[m+C|\mu|^{4/5}].
$$
另一方面，[同场下界](ramp.md#结论)给
$$
           \mathcal P(\mu,h)\ge m h+\tfrac12\rho\mu^2+c_0\mu^2\sqrt h .
$$
取 $h=c_1|\mu|^{12/5}$，$c_1$ 固定充分小，合并即得 (1) 首式。这里一大一小的两个正场都在同一内平面上，无须交换 $h\downarrow0$ 与 $\mu\downarrow0$。共轭式只需在 $\mu$ 与 $v/\rho$ 距离至多 $|v|/(2\rho)$ 时使用这一严格下界，之外单用二次下界即已经损失 $c v^2$。

## 指数权

记 $R=H^{-1/2}$，$l=\lceil R^{9/8}\rceil$，$|x|$ 为最大范数。由[有序区位移尾 (2)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/thermal.md#一小正场下的远端)，
$$
       H^2\sum_{|x|\ge b}|x|^2T_H(x)
                             \le C e^{-c\log^2(2+b/R)} .
$$
特别无指数权的四次矩乘 $H^2$ 至多为 $C R^2$，在 $|x|\ge l/2$ 外加任意固定多项式权都是任意负幂小。该尾估计在有序紧区间的用法亦见[体量与频率插值](../thermal/motion.md#体量与插值规则)。

在原点用边长约 $l$ 的[正场切面式 (6)](../../../ising-to-o-n/work/continuity/charge-mass.md#二在有垂直实场的切面与四点)，以原点为中心、半径 $l-1$ 的立方体，首端系数和已小于 $1/2$。这是使用 $N\ge3$ 的另一处，真实场外尚有两根空轴。因而 $F(b)=\sum_{|x|\ge b}T_H(x)$ 满足
$$
              F((j+1)l)\le F(j l)/2\qquad(j\ge1).
$$
由 $|\mu| l\to0$，在 $|x|\ge l$ 的部分逐段求和得 (3) 左侧至多
$C H^2 l^4 F(l)\sum_{j\ge1}(j+1)^4 e^{(j+1)|\mu|l}2^{-j}$，为任意负幂小。较短部分用无权四次矩。这就证了 (3)。
