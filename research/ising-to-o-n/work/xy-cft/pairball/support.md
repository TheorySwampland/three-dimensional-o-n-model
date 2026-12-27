# 一次磁空间上的整锥标准份额

**研究推导，待复核。** 三维自由 XY，取 W。沿用[外整过去锥](../weakform/circle.md)的 $N_0$、支撑投影 $s$ 和[标准联合律](../atlas/spectrum.md) $\eta$，记 $\eta(1)$ 为总质量。下述第一条不需要模偏移有界或磁四点共形。

## 从磁一次占满到整网标准

有
$$
                    \boxed{\quad\eta(1)=1\iff s=1.\quad}           \tag{1}
$$
反向由定义。若 $\eta(1)=1$，则每个磁一次向量都在 $s\mathcal H$ 里，第二分量由内部旋转给出。这里用的是
$$
       s\mathcal H=\overline{N_0'\Omega},\qquad
                 s\in N_0,
$$
$s$ 与全体平移强交换，见[整锥退化部](../atlas/detector.md#递增性与退化部)。设实 Gevrey 磁测试 $f$ 支在过去锥 $C_0$ 内部。实际磁代数包含于同支撑外网，所以 $\phi(f)$ 从属于 $N_0$，于是
$$
          \phi(f)A'\Omega=A'\phi(f)\Omega\in s\mathcal H
                                              \qquad(A'\in N_0').
$$
此式可用到 $s\mathcal H\cap\mathcal D_\infty$，其中 $\mathcal D_\infty$ 是全部物理能量幂的共同域。确实令 $U(t)$ 为物理时间平移，$t\ge0$ 时 $U(t)N_0'U(-t)\subset N_0'$，因为过去锥向过去平移缩入自身。故 $A'\Omega$ 在正时间作紧支光滑平均，仍为交换子元素作用于真空，且在 $\mathcal D_\infty$ 中。取 $A_n'\Omega$ 在范数下逼近任一给定 $\xi\in s\mathcal H\cap\mathcal D_\infty$，对固定光滑平均在所有图范数下收敛。由[磁场的图界](../modular/local.md#两端留白)及 $s\mathcal H$ 闭，平均后的 $\xi$ 作用 $\phi(f)$ 后在 $s\mathcal H$ 中。再取正时间近似恒等，得到 $\phi(f)\xi\in s\mathcal H$。

从真空出发，这说明 $s\mathcal H$ 含有过去锥一个小球内的全部磁词真空向量。由正能量的局域循环性，或[任意开集的磁词图核心](../fixed/entire.md#任意旁侧小球的图核心)，这些向量稠密。故 $s=1$。

## 有限活跃自旋的另一端

再假设[有限自旋结论](finite.md)中的 W、H、单盒 (P)、四磁共形、$B_{\rm mag}=0$ 及真实应力螺旋度二只有有限种三维初级自旋活跃。则
$$
              \boxed{\qquad \eta(1)=0.\qquad}                       \tag{2}
$$
即该分支连任意小的正标准份额都不允许。更一般地，只须有某个 $\gamma>3$ 使[磁一次压缩](profile.md#正剖面及恢复)满足
$$
       \int |y|^\gamma\langle f,M(dy)f\rangle
             \le C\int_0^\infty r^\gamma |f(r)|^2 r^{2d-1}\,dr
                 \qquad(d=\Delta-1/2).                             \tag{3}
$$
有限活跃自旋时，$M$ 在一次半径上对角，
$M(h)f(r)=\int h(r\sigma)\,d\nu(\sigma)\,f(r)$。由[远端正矩](tail.md#正核的低频和矩)，$g_1(r)=e^{-r^2}$ 的左端对 $3<\gamma<2+\tau_*$ 有限。因此 $\int|\sigma|^\gamma\,d\nu<\infty$，即 (3)。

取 $T>\gamma/2$，以[贴边窗](../atlas/edge.md) $f_T(r)=r^{-d-T}\mathbf1_{\{r>1\}}$ 代入 (3)。在 $\widehat R=e^x>1$ 上，实际像在 $dx$ 坐标恰为 $e^{-Tx}u(iT)$。形状 $\sigma$ 与半径共同取谱，故令 $F_A(\sigma)=\int\min(|z|^\gamma,A)d\sigma(z)$，则
$$
 \frac{\langle u(iT),F_A(\sigma)u(iT)\rangle}{2T-\gamma}
   \ \le\ \int |y|^\gamma\langle f_T,M(dy)f_T\rangle
   \ \le\ \frac C{2T-\gamma} .
$$
先令 $T\to\infty$，由[形状交织](../atlas/spectrum.md#结论)和[休止系中的条件角平均](../weakform/circle.md#休止系中的条件角平均)，得到
$$
     \left(\int e^{-\pi\lambda}\,d\eta(\sigma,\lambda)\right)
                  \int_{\mathbb R}
             \frac{2\min(|z|^\gamma,A)}{\pi(1+z^2)^2}\,dz\le C .
$$
令 $A\to\infty$ 得 (2)。同一证明在 $\gamma=3$ 也成立，包括 (3) 只对一列 $T\to\infty$ 的贴边窗成立的情形。不能把一枚固定高斯的有限矩径直换成任意高频窗的界。

作为推论，任意正标准份额与有限活跃自旋共同给出 $B_{\rm mag}>0$，由[四磁共形与单应力判据](../mirror/scalar.md)转到全阶。无限活跃自旋情形尚未证明 (3)。
