# 二进立方绕数方差与正弦模方差的等价

**条件推导，待复核。** 三维最近邻零场 XY，$\beta_\chi$，取边长 $n\ge4$ 的周期立方体。记 $I_i(x)$ 为有向整数净流，$W_n=n^{-1}\sum_x I_1(x)$，另取[横向正弦模](../../infrared/sharpness/amplification.md)
$$
 B_n=n^{-1}\sum_{t,x,y} I_1(t,x,y)
       \sin\frac{2\pi(x+1/2)}n\sin\frac{2\pi(y+1/2)}n .
$$
则下列三项等价。
* 二进 $n$ 上 $\operatorname{Var}W_n$ 一致有界。
* [标准柱曲率](../../os/vector/twist.md)一致有界。
* 二进 $n$ 上 $\operatorname{Var}B_n$ 一致有界。

第一项与第二项见[同号双盖](../../embedding/cover.md)，第三项推出第一项见[横向反射](../../infrared/sharpness/amplification.md#零偏移压强)。第二项到第三项另有[两道对径折叠](../../../../particle-vortex-duality/work/insertion/period.md)的证明，适用于任意固定温度。这里在磁化率端点使用体积流，并且不要求周期边长恰为二进数。

固定充分大的 $n$，取 $r=\lfloor n/32\rfloor$。用固定个数的光滑窗分解环面恒等函数，每窗支于半径 $r/2$ 的格盒，$k\le2$ 阶差分至多 $C n^{-k}$。可直接取单位环面上的固定光滑单位分解在步长 $1/n$ 取样，小盒中心取最近格点。将 $B_n$ 的边系数按起点乘每个窗，所得 $A$ 除以绝对常数就是[体积测试](amplify.md)。其相位压强按[纯虚偏移比较](../../lee/potential.md#纯虚偏移的单调性)，可把同中心 $Q_{3r}$ 壁及以外全部自旋钉为零作上界。余下开盒等距嵌入全格，只有紧邻壁的一层受非负场，与 $Q_r$ 间距至少 $r$。由[体积净流 (2)](volume.md)得一致二阶界。逐窗用二阶三角不等式即给出第三项，任一固定参数的指数矩也可直接用 Hölder 合成。小 $n$ 由有限图的指数矩吸收。

由[带限放大 (7)–(9)](../../infrared/sharpness/amplification.md#二次上界与全部频率)，任一项都给出全部 $n$ 上的谱界
$$
       0\preceq K^{(n)}(p)\preceq
                    C(n^{-1}+|d(p)|)\Pi(p),
$$
其中 $d_i(p)=2\sin(p_i/2)$，$\Pi(p)$ 为 $d(p)$ 正交补投影，零处取恒等。任意弱化有限自由子图和全格零场也都有
$$
     \operatorname{Var}(A\cdot I)
              \le C\int_{[-\pi,\pi]^3}
                   \frac{|d(p)\times\widehat A(p)|^2}{|d(p)|}
                         \frac{dp}{(2\pi)^3}
$$
对任意有限支撑实边速度成立，用边中点 Fourier 约定。该上界不要求速度有光滑性。以上没有证明三个等价条件本身。
