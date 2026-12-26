# 守恒去掉第八谐波

**研究推导，待复核。** 以下是一个纯二点引理。在[角流二点的双镜面推导](../../../ising-to-o-n/work/infrared/stiffness.md#复旋转)中，两个向量槽给复角多支付二次增长。原证明可直接处理短距增长指数小于六的核。本页利用散度将范围扩大到**严格小于八**，从而允许消去一次二次接触后出现的距离负七次幂。

## 引理

设 $C$ 为 $\mathbb R^3\setminus\{0\}$ 上的光滑实对称矩阵核，满足

* $C(Ux)=UC(x)U^{\mathsf T}$ 对有符号坐标置换成立，$\sum_i\partial_i C_{ij}=0$。
* 坐标及面对角反射正性。即对每张这样的镜面 $\Theta$ 过原点，在开正侧的点和实向量标号上，$(\Theta u)^{\mathsf T}C(y-\Theta x)v$ 是正核。
* $\|C(x)\|\le C_0(|x|^{-p}+|x|^{-q})$，$0<q\le p<8$。

则 $C$ 对全部正交变换协变。引理只读离零核，不假设存在温和的接触延伸或普通概率空间。

## 分开看坐标和方向

固定一对坐标和剩余坐标 $w$，令 $R_\theta$ 在这对坐标上转动。对固定 $r>0,w$，记
$$
 L(\theta)=C(r\cos\theta,r\sin\theta,w),\qquad
 B(\theta)=R_{-\theta} L(\theta) R_\theta .
$$
按[法向解析性及对数半径平滑](../../../ising-to-o-n/work/infrared/stiffness.md#法向解析性)先对 $L$ 的**固定坐标分量**积分。每张可用镜面给半平面上的正压缩，故复法向 $t$ 的上界为 $C'((\Re t)^{-p}+(\Re t)^{-q})$。用任意正方差高斯密度 $g$ 按 $g(\log r)\,dr/r$ 平滑。在 $\pi/16<\Re z<7\pi/16$，$z=\theta-\gamma$，$\gamma\in(\pi/4)\mathbb Z$，换元 $d=r\sin z$，代入延拓的 $C(R_\gamma(d\cot z,d,w))$。$\Re\cot z\gtrsim e^{-2|\Im z|}$。对每个 $h=p,q$，延拓后上界为常数乘
$$
 e^{2hY}\int_0^\infty d^{-h}e^{-c_g(\log d-Y)^2}\,\frac{dd}d
     \ \le C_{g,h}e^{hY},\qquad Y=|\Im z|.
$$
相交标架在实角上一致。平滑的 $L$ 因而是整的 $2\pi$ 周期函数，所有 $|m|\ge8$ 的 Fourier 系数为零。让高斯趋向任意对数半径的点质量后，$L$ 本身也有此性质。

$B$ 是柱坐标正交标架中的张量，按立方对称是 $\pi/2$ 周期，故只可能有 $0,\pm4,\pm8$。对第八谐波用 $[\,\cdot\,]_8$ 记 $e^{8\mathrm i\theta}$ 的系数。由固定坐标的频率上限，$[B_{ww}]_8=[B_{rr}+B_{\theta\theta}]_8=0$。又有
$$
 \begin{aligned}
 L_{1w}+\mathrm i L_{2w}&=e^{\mathrm i\theta}(B_{rw}+\mathrm i B_{\theta w}),\\
 L_{11}-L_{22}+2\mathrm i L_{12}
  &= e^{2\mathrm i\theta}(B_{rr}-B_{\theta\theta}+2\mathrm i B_{r\theta}).
 \end{aligned}
$$
这里用 $1,2$ 标在转动的两个坐标。左侧没有第九、第十谐波，故存在 $F,H$ 使
$$
        [B]_8=\begin{pmatrix}
           F&\mathrm i F&H\\
           \mathrm i F&-F&\mathrm i H\\
           H&\mathrm i H&0
        \end{pmatrix}.
$$

## 用散度排除

在柱坐标正交标架中，散度的 $w$ 和径向分量分别为
$$
 \begin{aligned}
 0&=(\partial_r+1/r)B_{rw}+r^{-1}\partial_\theta B_{\theta w}
                                  +\partial_w B_{ww},\\
 0&=\partial_r B_{rr}+r^{-1}(B_{rr}-B_{\theta\theta})
                  +r^{-1}\partial_\theta B_{\theta r}+\partial_w B_{wr}.
 \end{aligned}
$$
逐项取第八谐波，得
$$
          \partial_r H-7H/r=0,\qquad
          \partial_r F-6F/r+\partial_w H=0 .
$$
固定 $w$，第一式的解是 $r^7$ 乘常数，远处衰减迫使它为零。再由第二式同理得 $F=0$。实性去掉负八次。

只剩 $0,\pm4$，按[两份镜面 Gram 空间的半和与半差](../../../ising-to-o-n/work/infrared/stiffness.md#去掉第四谐波)，半和只余零次，故相应向量沿虚角延拓等范数。半差是同一直和空间上有界算子的矩阵元，沿虚角仍有界，故正负四次均为零。这样得到该坐标平面的全部旋转。对三组坐标重做即证引理。

本页没有从任意短距多项式界推出全旋转。若增长指数达到八，固定坐标的迹已经可能有第八谐波，上述散度消元不再直接适用。
