# 齐次正场下的刚度与化学势

以下用三维最近邻 $XY$ 模型，自由横截面和从第一坐标到时间的约定同[化学势压强](potential.md)。$P_\beta(h)$ 表示单位体积从零场增加到齐次实场 $h$ 的压强增量，$M(h)$ 是其导数，$K_h(x)=\langle Y_0Y_x\rangle_h$ 是横向核。正场下同时引入实化学势 $\mu$，即每条正时间边的余弦角差加 $-\mathrm i\mu$。记

$$
 D_\beta(\mu,h)=\lim_{R\to\infty}\lim_{n\to\infty}
 \frac1{n|B_R|}
 \log\frac{Z_{n,B_R}^{\mathrm{per}}(-\mathrm i\mu,h)}
           {Z_{n,B_R}^{\mathrm{per}}(0,h)}
$$

为保持 $h$ 时的化学势增压，只有时间取周期边界。$D_\beta(\mu,0)=g_\beta(\mu)$。

## 开口和周期的极限

上述极限存在。对 $h\ge0$，$D$ 随 $h,\beta$ 分别不减，且
$$
 g_\beta(\mu)\le D_\beta(\mu,h)\le
 \min\{\beta(\cosh\mu-1),g_\beta(\mu)+h\}.                              \tag{1}
$$
当 $h>0$，可把时间改取自由边界，得到同一极限。时间自由且 $h=0$ 时则可把整条化学势规约为零，不能直接先送 $h$ 到零。

**证明。** 固定横截面。记 $X(\omega)=\sum_{y\in B_R}\cos\omega_y$。周期时间的传递算子为 $K_{\mu,h}=e^{h X/2}K_\mu e^{h X/2}$。$K_\mu$ 的第 $q$ 荷块等于实传递核同荷块乘 $e^{\mu q}$，故为正半定紧算子。实场乘算子正且有界，周期时间极限读最高特征值。纯虚偏移单调性适用于附上共同幽灵点的图，故增压随场和普通边耦合不减。逐时间边取模给第一种上界。用 $\|K_{\mu,h}\|\le e^{h|B_R|}\|K_\mu\|$ 并用 $\|K_{0,h}\|\ge\|K_0\|$，得第二种上界。向更大自由横截面平铺、加回横向耦合即得横截面极限，与零场相同。

$h>0$ 时，$e^{hX/2}$ 在层 Fourier 基中各项严格正，$K_\mu$ 在此基中各项非负，且对角元严格正。因此 $K_{\mu,h}$ 的最高特征向量可取 Fourier 坐标严格正。自由时间边界向量 $e^{(U+hX)/2}$ 的 Fourier 坐标也严格正，其中 $U$ 为一层内全部相互作用。故其对最高特征向量投影非零，得到自由时间的同一增压。

## 两侧的屏蔽估计

对固定 $h>0$，有

$$
 \boxed{\quad
 \frac{h^2}2\sum_x K_h(x)\log\cosh(\mu x_1)
 \le D_\beta(\mu,h)
 \le\frac{h^2}2\sum_x K_h(x)(\cosh(\mu x_1)-1).
 \quad}                                                                  \tag{2}
$$

右边允许无穷大。先用有限自由盒。逐点 Fourier 展开，利用每点守恒，时间键的偏移等价于纵场有纯虚角 $\psi_x=\mu x_1$，整体反号无影响。对任意 $\psi$，[带标记开路](screen.md#任意源的不等式)给出对数配分比上界，同时其展开给出
$$
 \frac{Z_h(\psi)}{Z_h(0)}
 =\mathbb E_h\prod_{\gamma}
    \cosh(\psi_{\partial_1\gamma}-\psi_{\partial_2\gamma}).
$$
这里乘积只遍历两个源端相接的开路。取对数再用 Jensen，零偏移时每对有序端点的平均权为 $\tfrac12h^2 K_h^\Lambda(x,y)$（任取走向）。这就得到下界。

下界取平均、先截断位移再放开即可。上界对有限盒的尾和另需处理。令 $c_h^\Lambda(x,y)=\langle X_x X_y\rangle_h^\Lambda$、$g_h^\Lambda(x,y)=\langle s_x\cdot s_y\rangle_h^\Lambda$。两者都随盒增大而不减，其差为 $K_h^\Lambda$，足以处理固定的位移。对大位移，即使 (2) 右边有限，也不能不加说明地把有限盒中的横向核逐项放大成无限体积核。可改用如下带缓坡的比较。

固定有限自由长方体 $\Lambda=[1,n]\times B_R$，位移相位取 $\psi_x=\mu(x_1-1)$。将图扩成大自由盒，在新增点也加同样的齐次场。相位延伸为横截面外零，在横截面内用时间折线 $v_s$，它在 $s\le1$ 为零，按每步 $\mu$ 升到 $s=n$，后按每步 $\mu/A$ 降至零并保持为零，$A$ 为正整数。纯虚相位比较给原增压的上界。固定 $n,R,A$，用[固定场指数衰减](screen.md#正场统一衰减)送大盒到全空间，非零相位只有有限支撑，此步成立。

为先送横向到无穷再送时间到无穷，注意**自由**有限盒的单位体积增压可在任意方向用平铺取上确界。确实每个小盒的纯虚时间边偏移相同，加回任一缺失边时仍使用该边原应有的偏移，单调性照常适用。两种迭代极限都等于有限自由长方体上确界。故在固定 $n,A$ 时可先送 $R\to\infty$。横向边界项按固定 $n,A$ 的可和卷积作支配收敛而消失，得到单位体积上界
$$
 \frac{h^2}{2n}\sum_x K_h(x)\sum_{s\in\mathbb Z}
    [\cosh(v_s-v_{s+x_1})-1].
$$
对 $d=|x_1|$ 写成 $d$ 个步长之和，并用凸性，内和至多
$$
 (n-1)\left[\cosh(\mu d)-1 + A\{\cosh(\mu d/A)-1\}\right].
$$
当 (2) 右侧有限，上式除 $n$ 后由 $2(\cosh(\mu d)-1)$ 支配。先送 $n\to\infty$ 再送 $A\to\infty$ 即证。这个证明也由 (1) 直接恢复[零场体增压上界](screen.md#转为体压强)。

## 正场刚度

定义
$$
 \rho_\beta(h)=\frac{h^2}2\sum_x x_1^2 K_h(x),\qquad h>0.
$$
则 $0\le\rho_\beta(h)\le\beta$，随 $\beta,h$ 分别不减。事实上 (2) 两侧在 $\mu\to0$ 时都有首项 $\rho_\beta(h)\mu^2/2$，用 (1) 与单调性即可。若 $m_T(h)$ 为[横向轴质量](screen.md#屏蔽判据)，在 $|\mu|\le m_T(h)/2$ 且 $|\mu|\le1$ 时有
$$
 g_\beta(\mu)\le D_\beta(\mu,h)\le C\mu^2\rho_\beta(h).                    \tag{3}
$$
这是[谱几何级数比较](equation.md#屏蔽与长距离谱重)。在 $\beta_\chi\le\beta\le\beta_m$，另有
$$
 c_\beta M(h)^2\le\rho_\beta(h)
 \le C_\beta\frac{hM(h)}{m_T(h)^2}\qquad(0<h\le1).                         \tag{4}
$$
上界同样对每个轴向反射谱分量作几何求和，再用 $h\sum_x K_h(x)=M(h)$。下界用 $0\le K_h(x)\le G(x)/2$ 和 $X_r\lesssim r^2$，在 $r=c\sqrt{M(h)/h}$ 半径外至少还有行和的一半，取 $c$ 足够小。立方对称将 $|x|^2$ 读成 $3x_1^2$。半径太小时缩小常数并使用 $\rho$ 正性和单调性。

因此在 $\beta_\chi\le\beta\le\beta_m$，一个充分条件可减弱为
$$
 \boxed{\qquad \rho_\beta(h)\lesssim m_T(h)\qquad(h\downarrow0).\qquad}    \tag{5}
$$
确实由[质量比较](slit.md)及[临界区质量上界](series.md#化学势压强与横向质量)，可选 $m_T(h)=2|\mu|$。用 (3) 得 $g_\beta(\mu)\lesssim|\mu|^3$。无需对每个谱分量都用最小质量估计其二阶矩。若已知 $m_T(h)\gtrsim(hM(h))^{1/3}$，则由 (4) 得 (5)，而整个化学势上界已由[原屏蔽判据](screen.md#屏蔽判据)直接给出。

## 正场平均位移

置 $\ell(h)=\sum_x |x_1| K_h(x)/\sum_x K_h(x)$。存在绝对常数 $C$，对充分小 $h$，记 $L=\log(1/h)$，有
$$
 g_\beta(CL/\ell(h))\ge hM(h)L.                                         \tag{6}
$$
由此若 $\sup_R\mathcal T_R<\infty$，则 $\ell(h)\lesssim(hM(h))^{-1/3}L^{2/3}$。此式仅控制平均位移，与[轴质量上界](series.md#化学势压强与横向质量)不是同向的估计。

证明在 Fourier 正权中对两个参数 $(\mu,\log h)$ 用 Hölder。有限周期柱的总权中这两个变量分别线性耦合于时间总净流与源的总幂次数。令 $t=1/L$，将 $(\mu,\log h)$ 写成 $(0,\log( e h))$ 和 $(\mu/t,\log h-(1-t)/t)$ 的凸组合，权分别为 $1-t,t$。取极限再用 (1) 的范数估计，有
$$
 D_\beta(\mu,h)+P_\beta(h)
 \le (1-t)P_\beta(eh)+t[g_\beta(\mu/t)+e h^2].
$$
因 $M(eh)\le e M(h)$，首项至多 $e^2 h M(h)$，又 $M(h)\gtrsim h$。另一方面由 (2) 及 Jensen，
$$
 D_\beta(\mu,h)\ge \tfrac12 h M(h)\log\cosh(\mu\ell(h)).
$$
在 $\beta_\chi\le\beta\le\beta_m$ 可取 $h$ 足够小使 $t e h^2\le hM(h)$，固定其他 $\beta$ 也可如此。取 $\mu=C/\ell(h)$，$C$ 为充分大的绝对常数，即得 (6)。若曲率一致有界，$g_\beta(u)\lesssim |u|^3$ 在小 $u$ 成立。若 (6) 的参数不够小，则 $\ell(h)\lesssim L$ 已给出所需结论。
