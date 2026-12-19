# 有序相弱场的条件配对与频率响应

取三维最近邻铁磁 XY，固定 $\beta$ 使零角边界磁化 $m>0$。均匀场 $h>0$ 沿 $X$，写 $z_x=X_x+\mathrm iY_x$，$M(h)=\langle X_0\rangle_h$。采用[配对终点](partner.md)的 $K_h(x)=\langle Y_0Y_x\rangle_h$，$C_h(x)=\operatorname{Cov}_h(X_0,X_x)$ 和 $\mathcal J_h(i;j,k)=-\partial_{h_i}K_h(j,k)\ge0$。记
$$
 P_h(k)=\frac{h\widehat K_h(k)}{M(h)},\qquad
 a_h=\frac{hM'(h)}{M(h)} .
$$
$P_h$ 是从原点出发的配对终点位移特征函数。由平移正定性与 Ward 公式，$0\le P_h\le1$。

**结论。** 存在 $\varepsilon_h(k)\ge0$，使得
$$
 \boxed{\quad h\partial_h P_h(k)=(1-P_h(k))(P_h(k)+a_h)-\varepsilon_h(k),
 \qquad \lim_{h\downarrow0}\ \sup_{k\in[-\pi,\pi]^3}\varepsilon_h(k)=0.\quad}       \tag{1}
$$
这里 $a_h\to0$。误差是给定双份展开的边重数后，终点条件特征函数的方差，按起点源端数加权取平均。在无限格上直接用下列局部矩与求和定义，不必构造无限配对。

因此对任意紧区间 $I\subset(0,\infty)$，
$$
 \lim_{h\downarrow0}\ \sup_{k\in[-\pi,\pi]^3,\ \lambda\in I}
 \left|P_{\lambda h}(k)-
 \frac{\lambda P_h(k)}{1+(\lambda-1)P_h(k)}\right|=0 ,                      \tag{2}
$$
在 $P_h\to0$ 或 $1$ 时，这是绝对误差。单靠 (2) 没有证明这两端的相对估计。

## 两个角标签偏导

先在有限自由盒内取每点严格正的场 $h_i$，令 $m_i=\langle X_i\rangle$。对 $|f_i|\le1$ 的实数列与复变量 $t$，把场项改为
$$
 \sum_i \tfrac12 h_i(e^{-tf_i}z_i+e^{tf_i}\bar z_i).
$$
以 $\langle\cdot\rangle_t$ 记此时的归一化积分，$p_i(t)=\langle z_i\rangle_t$，$q_i(t)=\langle\bar z_i\rangle_t=p_i(-t)$。写
$$
 \begin{aligned}
 b_i(f)&=m_i^{-1}\sum_j h_j K(i,j)f_j,\\
 d_i(f)&=m_i^{-1}\left(\sum_j h_j C(i,j) f_j^2+
                   \sum_{j,l}h_jh_l\mathcal J(i;j,l) f_j f_l\right),\\
 v_i(f)&=d_i(f)-b_i(f)^2 .
 \end{aligned}                                                         \tag{3}
$$
第一次、第二次微分分别插入 $-\mathrm iY_{hf}$ 与 $X_{hf^2}-Y_{hf}^2$，故
$$
 p_i(t)=m_i\big(1+t b_i(f)+\tfrac12t^2d_i(f)+O(|t|^3)\big).
$$
由[两次独立配对 (2)](partner.md#两次独立配对)，$b_i,d_i$ 是终点处 $f$ 的条件平均的第一、第二矩，$0\le v_i\le1$。此处条件包括根端点的标号而不包括两个角层中的方向选择，求矩按该点的根端点数加权。$C$ 项对应两层选中同一条源端副本。

对实 $t$ 有
$$
 p_i(t)q_j(t)\le\langle z_i\bar z_j\rangle_t .                           \tag{4}
$$
另在带 $|\operatorname{Im}t|<\pi/2$ 的每个紧子集上，$p_i,q_i,\langle z_i\bar z_j\rangle_t$ 都由与体积、场和角速度无关的常数控制，且 $|p_i(t)|\le C m_i$。

证明用[双荷稳定逼近](response.md#单点谱表示)。以 $a_i,b_i$ 暂记两荷独立变量，$Z$ 中每项的两种荷总次数相同。这些有限多项式 $Z_n$ 在右半平面稳定，故 $Z_n(a,-b)=Z_n(-\mathrm i a,\mathrm i b)$ 在上半平面稳定，系数实。实稳定多项式 $F$ 在实点且 $F\ne0$ 时满足 $\partial_u\partial_v\log F\le0$（此处对数只取导数）。确实冻结其它坐标为实数，用 Hurwitz 保持稳定或恒零，再将 $v$ 置为实数加 $\mathrm i\delta$，关于 $u$ 的根都在下闭半平面。于是实 $u$ 处 $\operatorname{Im}\partial_u\log F\le0$，除以 $\delta$ 后令其降至零。应用到 $a_i,-b_j$ 两个坐标并取逼近极限给出 (4)。

在上述复带中所有 $a_i=h_i e^{-tf_i},b_i=h_i e^{tf_i}$ 实部为正。$p_i=2\partial_{a_i}\log Z$ 和 $\langle z_i\bar z_j\rangle_t/p_i=2\partial_{b_j}\log(\partial_{a_i}Z)$ 都在右半平面，来自稳定多项式的对数导数及 Hurwitz，二者在零点都严格为正。对实部为正且在零点取正实值的解析函数，除以零点值后在每个紧子集一致有界，由半平面到圆盘的变换及 Schwarz 引理即得。把上述两个界相乘并用 $\langle z_i\bar z_j\rangle_0\le1$ 得所述一致性，故三阶余项的常数也一致。

## 固定距离的中性量

设自由立方盒边长趋于无穷，$\sup_i h_i\to0$，允许 $f$ 与盒、场同时变化。对每个固定 $u\in\mathbb Z^3$，以横线记所有 $i,i+u$ 位于盒内的平移平均。则
$$
 \overline{\langle\cos(\theta_i-\theta_{i+u})\rangle_t}
 \longrightarrow G(u):=\langle\cos(\theta_0-\theta_u)\rangle^+
 \quad (|\operatorname{Im}t|<\pi/2),                                    \tag{5}
$$
且在紧子集上一致。

先取 $t=\mathrm i s$，这时各点均为真实角度外场。对普通边，零角与这些角度的余弦期望之差非负，见[相位 Rayleigh 公式 (1)](phase/rayleigh.md)。两种压强相对于零场的每点变化都至多 $\sup_i h_i$，且关于普通边的共同耦合凸。由[零场压强可微性](../continuity/order.md)和两边割线，两者的每点总边能量差趋零。逐边非负保证任一固定方向的平均差也趋零。

把任意固定有限普通边组的强度同时降低 $d_e\in[0,\beta]$。对仍在跟踪的任一普通边，上述期望差至多乘 $e^{2\sum_e d_e}$，因为 [Rayleigh 平方展开](phase/rayleigh.md#任意偏移的比较)给出未归一化差的非负系数，两个配分函数各至多损失 $e^{\sum_e d_e}$。对逐个平移后的边组分别沿降耦合量积分，得到两种角度下 $\langle e^{-\sum_e d_e\cos\nabla_e\theta}\rangle$ 的平移平均之差趋零。由对数差到期望差只用积分值介于 $e^{\pm\sum d_e}$。边缘固定厚度的损失趋零。这样，任意局部弱极限的两种平移平均态都有相同的邻边余弦联合分布。

两态都满足零场 Gibbs 条件律，有限边缘相对乘积 Haar 有密度。按[方格角差恢复](../continuity/current.md#返回自旋)，每个单位方格中余弦几乎处处决定有向角差至整体反号，沿相邻方格传递，故局部 $O(2)$ 不变量同律。零角态的点积趋于 $G(u)$，由 Ginibre 在内点夹于任意固定自由小盒和同盒零角钉扎并加场的读数之间，再用[有序区的两个边界](../continuity/order.md)即得。由此 (5) 在纯虚 $t$ 上成立。上一节的一致有界性及解析唯一性把结论传到整个复带。

## 方差消失

令场均匀，并取盒足够大使 $\overline{|m_i-m|}\to0$。这可按任意 $h\downarrow0$ 先对固定 $h$ 取热力学极限再对角选择，因为 $M(h)\to m$。对 (4) 作 $i,j$ 对称平均，给出
$$
 \langle\cos(\theta_i-\theta_j)\rangle_t
 \ge m_i m_j\left[1+\tfrac12 t^2
  \big(v_i+v_j+(b_i-b_j)^2\big)-C t^4\right],\qquad |t|\le1/2,\ t\in\mathbb R .
$$
余项为四次是因为已取偶部。置 $j=i+u$，取平移平均，用 (5) 与 $v_i\ge0$，得到
$$
 m^2 t^2\limsup\overline{v_i(f)}\le G(u)-m^2+C t^4 .
$$
先令 $|u|\to\infty$，由[零角态混合性](../continuity/order.md#正边界的极端性与四单位电荷)首项差趋零，再令 $t\to0$，得 $\overline{v_i(f)}\to0$。该推导对所有随盒变化的有界角速度一致。

现在取 $f_j=\cos(k\cdot j)$ 与 $f'_j=\sin(k\cdot j)$。在无限格中，两项方差之和与起点无关，记为 $\varepsilon_h(k)$。在固定 $h>0$ 的大自由盒内，两项之和在深内点趋于该值。事实上对 $b$ 和 $d$ 的表示都是终点概率的有界积分，固定距离局部矩收敛，终点边缘由[正场指数衰减](screen.md#正场统一衰减)一致紧，两个终点的联合尾由并集界控制。余弦和正弦两项相加消去起点相位。故若沿某列 $(h,k)$ 方差和不趋零，可逐项取足够大有限盒与上一段矛盾。于是 $\sup_k\varepsilon_h(k)\to0$。

## 频率微分方程

由 (3)，
$$
 \varepsilon_h(k)=a_h-\frac{h^2}{M(h)}\partial_h\widehat K_h(k)-P_h(k)^2 .
$$
第二项用平移将 $\sum_{j,l}\mathcal J_h(0;j,l)\cos(k\cdot(j-l))$ 写成 $-\partial_h\widehat K_h(k)$。该微分合法性同[终点位移与曲率](partner.md#终点位移与曲率)，正场紧区间中先积分再取极限，$\mathcal J\ge0$ 的两条边缘由 $h\sum_l\mathcal J(i;j,l)\le K(i,j)$ 控制。代入 $P_h$ 的微分即得 (1)。另 $M(he^w)$ 是带 $|\operatorname{Im} w|<\pi/2$ 中的右半平面解析函数，由点值 $M(h)\le1$ 在紧集上一致有界。因在实轴上趋于常数 $m$，导数也趋于零，即 $a_h\to0$。沿 $\log h$ 积分，方程 $\dot P=P(1-P)$ 在 $[0,1]$ 的 Lipschitz 稳定性即给 (2)。

取轴频 $k e_1$，写 $s(k)=4\sin^2(k/2)$，
$$
 q_h(k)=\frac{h}{s(k)}\left(\frac1{P_h(k e_1)}-1\right),\qquad
 q_h(0)=\frac{\rho(h)}{M(h)} .
$$
由[平面谱表示](goldstone.md#横向核的旋转和轴谱)，$P_h(k e_1)=\int(1+s(k)\ell)^{-1}d\pi_h(\ell)$，其中 $\ell\ge0$，$\int\ell\,d\pi_h=\rho(h)/(hM(h))$。故 $q_h(k)$ 是 $h\ell$ 在权 $(1+s(k)\ell)^{-1}$ 下的均值，随 $s(k)$ 不增。由 (1) 精确地有
$$
 \partial_{\log h} q_h(k)=\frac{h}{s(k)P_h(k e_1)^2}
 \left[\varepsilon_h(k e_1)-a_h(1-P_h(k e_1))\right],\qquad k\ne0.
$$
式 (2) 在 $s(k)\asymp h$ 时控制场强的固定倍变换。把它延伸到 $s(k)/h\to0$ 需要额外控制谱变量 $h\ell$ 的大值尾，另一个端点 $s(k)/h\to\infty$ 也不能直接除以趋零的 $P_h^2$。
