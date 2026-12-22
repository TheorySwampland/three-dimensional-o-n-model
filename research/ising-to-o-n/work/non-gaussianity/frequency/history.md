# 以法向流的短距上界控制缝流能量

**研究推导，待复核。** 取[实时间的角作用](pulse.md)的状态与规范，固定整数 $N\ge2$。记 $n\ge1$ 时
$$
    C_J(n)=-E[j_0(0)j_0(ne_0)],\qquad U(n)=E[j_1(0)j_1(ne_0)].
$$
两者非负不增。取任意 $0<\delta<2$ 及有界非负数列 $d_R$。以下假设
$$
         \sup_{1\le n\le R}
              d_R^2(n/R)^\delta\, n^4 C_J(n)\le C.                 \tag{1}
$$
这里不要求已有角流的横向谱上界。特别是 $\delta>1$ 时允许方差尺度上累积很大的接触项。

## 有限负能量矩

在反射空间写 $b_R(\xi)=-[B_0(\xi)]$，$H_R=-R\log T$，记
$$
         D_R(n,\xi)=d_R^2\langle b_R(\xi),T^{n-1} b_R(\xi)\rangle
                    \quad (n\ge1).
$$
则对每个固定支撑大盒中的光滑切向窗 $\xi$ 和每个 $s>\delta$ 有
$$
 \boxed{\quad
    D_R(n,\xi)\le C'\|\xi\|_{C^1}^2(1+(R/n)^\delta),\qquad
    \|(1+H_R)^{-s/2} d_R b_R(\xi)\|
                        \le C'_s\|\xi\|_{C^1}.
 \quad}                                                             \tag{2}
$$
关键是先对真实时间间距作二次差分，因而 (1) 只要在 $n\le R$ 成立，不必从更远处绝对求和。

由[对角面和坐标面两次反射](../../ward/density.md#任意固定分量数时的必要条件)所用的
$U(n)\le\sqrt{C_J(\lfloor n/4\rfloor) U(\lfloor n/4\rfloor)}$，
乘 $d_R^2(n/R)^\delta n^4$ 归纳，得 $U$ 也满足 (1)。有限个初始值直接用格点有界性。任意远处的两键沿最大分离坐标取中面反射，故按键中点之差 $z$ 有
$$
        d_R^2 |E[j_i j_k]_{z}|
                  \le C' R^{-4}(1+|z/R|^{-4-\delta})
                         \qquad (|z|\ge 4).                         \tag{3}
$$
其余距离只用有界性。对 (3) 还可作任意固定阶 $l$ 的单位差分，在距离 $|z|\ge C_l$ 时多得因子 $C_l|z|^{-l}$。确实在间隙两端各保留固定比例宽度作反射范数估计，中间用[联合谱锥](../../ward/flux/cone.md#联合谱的下界)的正转移乘差分乘子。这里的有界局部函数和一般分量适用性见[法向和切向](../../infrared/normal.md#转移空间上的恒等式)。

特别地 $D_R(\lfloor R/2\rfloor,\xi)\lesssim\|\xi\|_\infty^2$，因为它按面积两次求和，法向单键用 (3)。设 $A_R=[L_0(\xi)]$。由[转移恒等式 (2)](../../infrared/normal.md#转移空间上的恒等式)，$(1-T)b_R$ 等于 $T A_R$，至多差一个整体号。因此
$$
 \begin{aligned}
  0\le D_R(n,\xi)-2D_R(n+1,\xi)+D_R(n+2,\xi)
        &=d_R^2\langle A_R,T^{n+1}A_R\rangle\\
        &\lesssim \|\xi\|_{C^1}^2 R^\delta n^{-2-\delta}
                                 \qquad(1\le n\le R).
 \end{aligned}                                                       \tag{4}
$$
这是因为每个切向梯度系数至多 $\|\xi\|_{C^1}/R$，固定相对位移后其乘积求和为 $O(\|\xi\|_{C^1}^2)$，而 (3) 对 $O(R)$ 内的二维相对位移求和即给最后一项。由正谱的凸性，$D_R(R,\xi)-D_R(R+1,\xi)$ 至多 $C\|\xi\|_\infty^2/R$。向内将 (4) 求和两次即得 (2) 首式。由谱定理，对 $e^{-u H_R}$ 夹在 $d_R b_R$ 中的读数用 $n=1+\lfloor uR\rfloor$ 上界。乘 $u^{s-1}e^{-u}/\Gamma(s)$ 后积分即得次式。

## 连续两点的旋转

由 (3) 及其差分界，取子列使
$$
          d_R^2 R^4 E[j_i j_k]_{\lfloor R z\rfloor}
                        \longrightarrow C_{ik}(z)
                             \qquad(z\ne0)
                                                                    \tag{5}
$$
在离零紧集上一致，取整按两个键中点的相对格。得到光滑的实对称偶矩阵核，极向量的反射正性、两个指标各自的零散度和立方对称均传递。对称性也可由全反号的空间变换和交换两键得到。此极限满足
$$
             C(O z)=O C(z)O^{\mathsf T}\qquad(O\in O(3)).           \tag{6}
$$
具体地，[法向解析性](../../infrared/stiffness.md#法向解析性)给每个坐标或面对角法向 $t$ 的半平面界
$C'(1+(\Re t)^{-4-\delta})$。这一证明只用正的反射半群和 (3) 的极限，常数尾仍使反射平方范数有界。按该页的[复旋转](../../infrared/stiffness.md#复旋转)，在对数半径高斯平滑后，角度虚部 $Y$ 的增长界为
$C e^{(6+\delta)|Y|}$。两标号付二次，核的最坏次幂为 $4+\delta$。因 $\delta<2$，仍排除第八及更高谐波。再用[双镜面](../../infrared/stiffness.md#去掉第四谐波)消去第四谐波，得到 (6)。只在非零位移作此论证，没有预设接触项的旋转协变。
