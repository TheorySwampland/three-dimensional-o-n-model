# 从磁二点的严格幂次到正场刚度与柱曲率

**研究推导，待复核。** 三维最近邻铁磁 XY 在 $\beta_\chi$，零场与齐次正场均取自由穷竭。以 $G(x)=\langle s_0\cdot s_x\rangle_0$ 记零场点积，$M(h)=\langle\cos\theta_0\rangle_h$ 记场沿第一分量、强度 $h>0$ 的磁化。由[磁二点的严格幂次](../../large-charge/magneticpower.md#结论)，有 $0<\eta<1/2$ 使
$$
             G(x)\le C(1+|x|)^{-1-\eta}.
$$
本页只用这一上界，不要求幂次渐近、全格距极限或临界点的认同。设
$$
  b=\frac{\eta}{4-\eta},\qquad
  a=\frac{2\eta b}{3+2\eta},\qquad \delta=\frac{3a}{2-a}.
$$
则[齐次正场刚度](../../lee/stiffness.md#正场刚度)和[标准自由侧面柱的相对转角曲率](../../os/vector/twist.md#把三维环带压到一个标准柱体)满足
$$
 \boxed{\quad M(h)\le C h^b,\qquad
  \rho(h)\le C M(h)^{2\eta/(3+2\eta)}\le C h^a
             \quad(0<h\le1),\qquad
  \mathcal T_R\le C R^{1-\delta}\quad(R\ge1).\quad}                  \tag{1}
$$
特别地
$$
           \sum_{j\ge0}2^{-j}\mathcal T_{2^j}<\infty.
$$
这给出[方柱的幂迹损失](pillow.md#双盖与四条棱) $\Psi\le C T$（$T\ge d$），$T\le d$ 时有 $\Psi\le C T+C d T^{-\delta}$。当 $T$ 为固定小格数时用裸键估计即可。尚未得到 $\mathcal T_R$ 的一致常数上界。

## 单键能量

在有限铁磁图上取非负纵场 $u$，记各点磁化为 $m_i(u)$，$\Delta_u$ 表有场均值减去零场均值。对相异点 $x,y$ 有
$$
 0\le \Delta_u\langle\cos(k(\theta_x-\theta_y))\rangle
           \le C_k\big(m_x(u)+m_y(u)\big)^2\qquad (k=1,2,\ldots).     \tag{2}
$$
用[正交场的二次代价](../arm/orthogonal.md#角配分的切线)的同一角平均。取 $w=\mathbf1_x+\mathbf1_y$，记 $F(\cos\phi)$ 为场 $u$ 不动、另加场 $w$ 转过 $\phi$ 的配分。记 $Z(u)$ 为单场配分，$K_v(i,j)=\langle\sin\theta_i\sin\theta_j\rangle_v$。由[横向核单调与旋转等式](../../lee/response.md#正场与分离源)，
$$
 T=u^{\mathsf T}K_{u+w}w\le w\cdot m(u).
$$
所引切线给 $F(c)\le F(0)e^{qc}$，其中 $0\le q=(\log F)'(0)\le 2T$。正交负关联给 $F(0)/Z(u)\le Z(w)/Z(0)$。故
$$
 \int_0^{2\pi}\frac{F(\cos\phi)}{Z(u)}\frac{d\phi}{2\pi}
   -\frac{Z(w)}{Z(0)}
    \le [I_0(2T)-1]\frac{Z(w)}{Z(0)}\le C T^2 .
$$
这里 $I_k$ 是修正 Bessel 函数，$T\le2$。左边展开恰为
$$
 2\sum_{k\ge1}I_k(1)^2\Delta_u\langle\cos(k(\theta_x-\theta_y))\rangle .
$$
每项由 Ginibre 单调性非负，逐项即得 (2)。用 $u=h\mathbf1$ 并送体积到无穷，右边至多 $C_k M(h)^2$。

## 正谱差的总质量

取第一坐标边的角流 $j(x)=\beta_\chi\sin(\theta_x-\theta_{x+e_1})$，用
$$
 L_h(k)=\sum_x e^{ik\cdot x}
 \big[\beta_\chi\langle s_0\cdot s_{e_1}\rangle_h\mathbf1_{x=0}
                  -\langle j(0)j(x)\rangle_h\big] .
$$
这是内部边相位 Hessian 的一个对角元。由[磁二点控制电流谱 (4)](../../infrared/plane.md)有 $0\le L_0(k)\le C|k|^\eta$。由[正场比较](../../infrared/stiffness.md#与正场的对接)与[同文 (4)](../../infrared/stiffness.md#两端紧性)，
$$
 D_h=L_h-L_0\ge0,\quad
 L_h(0,p,p)\ge L_h(0,0,0)=\rho(h),\quad
             |\nabla L_h(k)|\le C/|k|\quad(0<|k|<1).
$$
梯度常数独立于 $h$。逐频率非负来自在有限图加同一幽灵点的相位 Rayleigh 比较，先取二次型极限再用非零频率连续性。取谱差的零阶 Fourier 系数，注意 $j(0)^2$ 的均值随纵场不增，因为 $\sin^2 t=(1-\cos 2t)/2$。代入 (2) 的 $k=1,2$ 两项，就有
$$
 \int_{[-\pi,\pi]^3} D_h(k)\frac{dk}{(2\pi)^3}
 =\beta_\chi\,\Delta_h\langle\cos(\theta_0-\theta_{e_1})\rangle
  +\frac{\beta_\chi^2}{2}\,\Delta_h\langle\cos(2(\theta_0-\theta_{e_1}))\rangle
 \le C M(h)^2 .                                                     \tag{3}
$$

设 $\rho=\rho(h)>0$，取 $p=c_0\rho^{1/\eta}$，$c_0$ 足够小。对 $p\le k_2,k_3\le2p$，横向单调性给 $L_h(0,k_2,k_3)\ge\rho$。若再有 $|k_1|\le c_1 p\rho$，梯度界使 $L_h(k)\ge3\rho/4$，零场上界使 $L_0(k)\le\rho/4$。这里先用 $\rho\le\beta_\chi$ 选取常数。于是 (3) 左边至少为 $c\rho^2 p^3$，给出 (1) 的中间不等式。

## 两个方向的转换

由[标准柱的一臂比较 (5)](../../os/vector/twist.md#同样的柱体给出完整体积的一臂估计)，用裸梯度上界 $\mathcal T_r\le Cr$ 及 $\sum_{|x|_\infty\le r}G(x)\le Cr^{2-\eta}$，得半径 $r$ 的全正边界中心磁化 $W_r\le Cr^{-\eta/2}$。将外部场换成全正边界，内部场用[场次加](../../lee/response.md#正场与分离源)，得
$$
       M(h)\le W_r+ C h r^{2-\eta}\le C h^b
           \qquad\text{取 } r\asymp h^{-2/(4-\eta)} .
$$
这得到了正场的两个幂界。对柱曲率只需在纪录 $T=\mathcal T_R=\max_{r\le R}\mathcal T_r$ 上用[单频估计 (2)](../../large-charge/frequency.md#单点估计)，
$$
         T\le C R\rho(\sqrt T/R^2)
           \le C R^{1-2a} T^{a/2}.
$$
这里裸界保证大 $R$ 时场值小于一。移项得到 $T\le C R^{1-\delta}$，指数为正，故按最后一个纪录得到所有半径的 (1)。

等价地，[跨尺度压强 (7)](../../large-charge/proof.md#临界尺度与压强)给零场化学势增压 $g_{\beta_\chi}(\mu)\le C|\mu|^{2+\delta}$ 于零附近。若只要一个正增益，也可在得到 $\rho(h)\le Ch^a$ 后直接取 $h=C_0|\mu|$，用[轴向质量下界](../../lee/slit.md)和[正场刚度估计 (3)](../../lee/stiffness.md#正场刚度)，得到 $g_{\beta_\chi}(\mu)\le C|\mu|^{2+a}$，再由同一跨尺度比较得到 $\mathcal T_R\le C R^{1-a}$。
