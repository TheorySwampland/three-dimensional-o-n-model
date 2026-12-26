# 两个时间差给出的单流谱集中

**研究推导，待复核。** 采用[连续聚点的粗面二阶展开](classical.md#对真实聚点的推论)和[全旋转的谱表示](../diagonal/spectrum.md#谱测度)。固定 $\kappa,d$ 后选充分小的电荷 $e$，$Y=J/c_e,\ c_e=e/(2\pi)$。按质量平方 $x=M^2$ 写
$$
\Sigma_Y(p)=(|p|^2 I-pp^\mathsf T)\int_{[m_0^2,\infty)}\frac{d\lambda(x)}{x+|p|^2},
\qquad m_0=m/d>0,\qquad \|\lambda\|\le1 .
$$
最后的总量界来自 $Y$ 的 $L^2$ 方差上界，$m_0$ 在选择 $\ell$ 之前固定。

## 命题

有与允许的聚点无关的常数使
$$
\boxed{\quad
1-\|\lambda\|+\int \min((x-1)^2,1)\,d\lambda(x)
+\left|\int_{|x-1|\le1}(x-1)d\lambda(x)\right|\le C e^2 .
\quad} \tag{1}
$$
于是单流质量谱到一的距离至多 $C e$。若 $f$ 有界且在 $[\min(m_0^2,1),2]$ 有二次连续导数，则
$$
\left|\int f\,d\lambda-f(1)\right|
\le C e^2\big(\|f\|_\infty+|f'(1)|+\sup|f''|\big) .
\tag{2}
$$
这里二阶导数只在所写区间取上界。特别地，
$$
\left|\frac{\chi}{c_e^2}-1\right|\le C e^2,\qquad
\left\|\Sigma_Y(p)-\frac{|p|^2I-pp^\mathsf T}{1+|p|^2}\right\|
\le C e^2\,\frac{|p|^2}{1+|p|^2}.
\tag{3}
$$
这改进了[按粗格相对位置求和的误差](coefficient.md#结论)。对所有 $L^2$ 源，$Y$ 的协方差双线性型与自由 Proca 之差至多 $C e^2$ 乘两个自由标准差。该论证没有排除低于质量一处有趋零的谱权，未证明实际谱底趋于一。

## 时间差检验

取单个[法向帐篷窗](axis.md#有限个面上的下界)
$h(y,s)=e_2 u(y)\mathbf1_{[0,d]}(s)$，$u$ 包括 $d^{-3/2}$。对 $n=1,3$ 取与未来平移 $nd$ 的协方差。按平面 Fourier 表示，或先在 $[0,d]$ 内部逼近时间窗，有
$$
\mathbb E Y(h)Y(\tau_{nd}h)
=\int F_n(x)\,d\lambda(x),\qquad
F_n(x)=\int\frac{d^2q}{(2\pi)^2}|q|^2|\widehat u(q)|^2
\int_0^d\!du_1\!\int_0^d\!du_2\,
\frac{e^{-(nd+u_1-u_2)\sqrt{x+|q|^2}}}{2\sqrt{x+|q|^2}} .
$$
这里仅时间方向的正对角元出现，端点接触没有附加项。由[粗面二阶展开 (5)](classical.md#对真实聚点的推论)，
$$
\left|\int F_n\,d\lambda-F_n(1)\right|\le C e^2,\qquad n=1,3 .
\tag{4}
$$

对 $x>0$，写成热核积分
$$
F_n(x)=\int_0^\infty e^{-tx}a(t)b_n(t)\,dt,
$$
其中
$$
\begin{aligned}
a(t)&=(4\pi t)^{-1/2}\int \frac{d^2q}{(2\pi)^2}
 |q|^2|\widehat u(q)|^2 e^{-t|q|^2},\\
b_n(t)&=\int_0^d\!du_1\!\int_0^d\!du_2\,
e^{-(nd+u_1-u_2)^2/(4t)} .
\end{aligned}
$$
$a(t)>0$，$u\in H^1$ 保证 $a(t)\le C t^{-1/2}$。在 $x$ 正的紧集上可逐阶微分。$b_3(t)/b_1(t)$ 严格递增，因为其对数导数是两个时间差平方的加权平均之差除 $4t^2$，前一个差几乎处处大于 $2d$，后一个几乎处处小于 $2d$。于是
$$
R(x)=F_3'(x)/F_1'(x)
$$
严格递减且 $R'(x)<0$。确实它是 $b_3/b_1$ 在权 $t e^{-tx}a(t)b_1(t)\,dt$ 归一下的均值，其导数为该比与 $t$ 的负协方差。严格性由权遍及正半轴得到。

## 正峰与余项

取 $D(x)=R(1)F_1(x)-F_3(x)$。由于
$$
D'(x)=(R(1)-R(x))F_1'(x)
$$
在 $x<1$ 为正、$x>1$ 为负，且 $D''(1)<0$、$D(\infty)=0$，故 $D(1)>0$ 并有
$$
D(1)-D(x)\ge c\min((x-1)^2,1),\qquad x\ge m_0^2 .
$$
用 (4)，
$$
D(1)(1-\|\lambda\|)+\int(D(1)-D(x))d\lambda(x)
=D(1)-\int D\,d\lambda=O(e^2).
$$
两项均非负，得 (1) 的前两项。再对 $F_1$ 在 $|x-1|\le1$ 上展开至一次，其余处用有界性，利用 $F_1'(1)\ne0$ 得 (1) 的最后一项。同样展开一般测试得 (2)。总质量近一，故支撑必在距 $x=1$ 为 $O(e)$ 内有点。由[单流谱表示](../diagonal/spectrum.md#谱测度)，小横动量法向窗在每一段有正 $\lambda$ 质量的质量区间上均能读出该谱，得到单流不变质量谱的距离上界。

对 $f_p(x)=(1+|p|^2)/(x+|p|^2)$，在 $x\ge\min(m_0^2,1)$ 上函数及其一、二阶导数一致有界。代 (2) 即给 (3)，$p=0$ 的测试读出横向二次系数。把乘子差按自由乘子逐频控制，再作 Cauchy–Schwarz，即得双线性型估计。
