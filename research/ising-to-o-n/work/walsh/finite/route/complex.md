# 复外场的开迹平方与扭转的方差

沿用[双场开迹](gram.md)中的有限图、铁磁 XY 耦合和轨道空间 $\rho_{xy}$。本页给出严格的复场无零性、任意两个非负源之间的方差恒等式。该方差在三维临界尺度上的一致有界性仍需证明。

## 不等的正负荷

允许外场项为
$$
\tfrac12\sum_y(a_y e^{-i\theta_y}+b_y e^{i\theta_y}),
\qquad z=(a,b)\in\mathbb C^V\times\mathbb C^V .
$$
以 $Z(z;P)$ 表示另插入 $e^{i\sum_v P_v\theta_v}$ 的积分。约定边指数采用 $e^{-i(\theta_i-\theta_j)}$ 作为从 $i$ 向 $j$ 的一支箭头，故 $P$ 就是净出量。记 $Z(z)=Z(z;0)$，$m_x^+(z)=Z(z;x)/Z(z)$。轨道 $x\to y$ 在 $D$ 层的散度为 $s$，$q_+=(y-x-s)/2$，$q_-=(-x-y-s)/2$，$p$ 是轨道弱化向量。定义
$$
V_{xy}^\pm(z)=Z_{J^p}(p z;-q_\pm),\qquad
U_{xy}^\pm(z)=V_{xy}^\pm(z)/Z(z).
$$
只在分母非零时用后式。这里 $p z=(p a,p b)$，内积对第一变量线性。对任意两组场 $z=(a,b),z'=(a',b')$，
$$
\begin{aligned}
2 Z(z;x)\overline{Z(z')}=\sum_y
\big[
a_y\langle V_{xy}^+(z),V_{xy}^+(z')\rangle
+\overline{b'_y}\langle V_{xy}^-(z),V_{xy}^-(z')\rangle
\big].                                                          \tag{1}
\end{aligned}
$$

证明取红场 $z$，蓝场 $(\overline{b'},\overline{a'})$，蓝色带荷积分满足 $Z(\overline{b'},\overline{a'};q)=\overline{Z(z';-q)}$。在红层插入 $x$，按[首桥分解](gram.md#轨道构造)，若第一条场腿来自红层就给出 $a_y/2$，红蓝余荷为 $-q_+,q_+$；来自蓝层则给出 $\overline{b'_y}/2$，余荷为 $-q_-,q_-$。剩余步骤只用带标号边和配对阶乘。绝对值可按场的模长放大到非负展开。该证明没有用复权作概率。

令 $z'=z$，取实部，得
$$
2\operatorname{Re}\big(Z(z;x)\overline{Z(z)}\big)
=\sum_y \big[(\operatorname{Re} a_y)\|V_{xy}^+(z)\|^2
+(\operatorname{Re} b_y)\|V_{xy}^-(z)\|^2\big].                 \tag{2}
$$
交换正负荷给出 $m^-_x$ 的对应式。这也是正半平面的双场分解。将 (1) 与交换两场后取共轭的式子相加，再除去分母，得到
$$
2\big(m_x^+(z)+\overline{m_x^+(z')}\big)=
\sum_y\big[(a_y+\overline{a'_y})\langle U_{xy}^+(z),U_{xy}^+(z')\rangle
+(b_y+\overline{b'_y})\langle U_{xy}^-(z),U_{xy}^-(z')\rangle\big].
$$

## 严格无零性

设全图 $\operatorname{Re}a,\operatorname{Re}b\ge0$，且对正耦合边构成的图，每个连通分支上至少一个 $a_y$ 或 $b_y$ 的实部严格为正。则 $Z(z)\ne0$。

由分支相乘只须证明连通情形。先有 $\operatorname{Re}a_y>0$。任取 $x$，在轨道积分中取一条从 $x$ 到 $y$ 访问全图所有顶点的游走，允许重复边型。给其 $D$ 步取向与行进方向相反，故 $s=y-x$，$q_+=0$。每个顶点至少用一个配对，因而所有 $p_v$ 同时接近零的区域有正的轨道测度。此时 $Z_{J^p}(p z;0)\to1$。故 (2) 的右端严格为正，排除 $Z(z)=0$。若只有 $\operatorname{Re}b_y>0$，交换两类荷。对于仅一个点的图采用长度零的游走即可。

此证明还给出若同一分支某个 $a_y$ 的实部严格正，则该分支上 $\operatorname{Re} m_x^+>0$。只在需要的那一类荷上声称严格正性。例如 $a\equiv0$ 时 $m_x^+$ 为零是可能的。这里给出[Lee–Yang 轨道应用](../../../lee/response.md)所需无零性的直接有限图推导，并不涉及一般多分量球面模型。

## 一维虚扰动

下文取纵场 $a=b=z$，此时 $m_x^+=m_x$，$U^\pm$ 组成 [Gram 页](gram.md)的 $W_{xy}$，每个分量对场全体取反的奇偶性仍成立。取两个非负源 $u,v$，先设内图连通且 $u$ 不恒零。令 $\xi$ 服从标准 Cauchy 分布 $d\xi/(\pi(1+\xi^2))$。则
$$
\mathbb E W_{xy}(u+i\xi v)=W_{xy}(u+v)\quad (u_y>0),
\qquad \mathbb E\operatorname{Re} m_x(u+i\xi v)=m_x(u+v).       \tag{3}
$$
这里的随机量是轨道 Hilbert 空间中的向量和标量。

为证明 (3)，在 $|\zeta|<1$ 用 $z(\zeta)=u+(1+\zeta)v/(1-\zeta)$。由上节，$m_x(z(\zeta))$ 与 $W_{xy}(z(\zeta))$ 在圆盘内解析，在闭圆盘除 $1$ 外的每个点附近也解析。实部
$$
H(\zeta)=\operatorname{Re}m_x(z(\zeta))
=\tfrac12\sum_y\operatorname{Re} z_y(\zeta)\|W_{xy}(z(\zeta))\|^2
$$
是非负调和函数。对每个 $0<r<1$，$H(re^{it})dt/(2\pi)$ 是总质量 $H(0)$ 的正测度。取 $r\uparrow1$ 的弱极限，圆盘 Poisson 公式给出其 Poisson 积分为 $H$，由边界连续性可知除 $1$ 外极限测度就是边界密度。若 $1$ 有正质量 $c$，正实半径上 $H(r)\ge c(1+r)/(1-r)$，违反实场磁化 $H(r)\le1$。故边界平均也等于 $H(0)$。圆周均匀参数经 $(1+e^{it})/(1-e^{it})=i\cot(t/2)$ 对应标准 Cauchy 分布。

对 $u_y>0$，由 $u_y\|W_{xy}\|^2\le 2H$ 得到所有半径上的统一二阶矩界，解析平均在每个半径都等于中心值。边界上除一点外有范数收敛，由一致可积性取极限即得向量平均。这样不必假设沿整条虚轴的分母一致离零。

## 非负源之间的传输

在 $u+i\xi v$ 处，(2) 右端仅使用 $u$ 的系数。在 $u+v$ 处则使用 $u+v$ 的系数。由 (3) 得
$$
\boxed{
(K_{u+v}v)_x=
\tfrac12\sum_{y:u_y>0} u_y\,\mathbb E
\|W_{xy}(u+i\xi v)-W_{xy}(u+v)\|^2 .
}                                                               \tag{4}
$$
乘以 $u_x$ 并求和给出
$$
\boxed{
T(u,v)=\tfrac12\sum_{x,y}u_xu_y\,
\operatorname{Var}_\xi W_{xy}(u+i\xi v) .
}                                                               \tag{5}
$$
只对 $u_xu_y>0$ 的项取方差。若内图不连通，(5) 逐分支相加，在无 $u$ 的分支两侧均为零，直接忽略该分支。对 (4) 则只取有 $u$ 的分支。此式支持不交的两源。

若 $v=\sum_{j=1}^n v_j$ 是任意非负拆分，(3)–(5) 中的 $i\xi v$ 也可换成 $i\sum_j\xi_j v_j$，其中 $\xi_j$ 独立同分布。逐变量使用一维公式时，需控制其他变量产生的固定虚偏移。

固定任意实偏移 $w$，考察 $z=u+iw+(1+\zeta)v/(1-\zeta)$。对 $\zeta=r\uparrow1$，由 $v$ 非零各点的角集中到零可得 $m_x(z)$ 一致有界。具体地，将这些点的每个单点因子除以相应正实大场的 $I_0$，使得到的概率弱收敛到零点质量。在其余点上，模型的场为 $u+iw$ 再加上与冻结点邻接的正边耦合。删掉所有冻结点后，每个分支有一个邻接的冻结点，故上节的无零性适用，乘上的冻结相位模为一。极限分母非零，分子同样有极限。若 $v=0$ 则无须取极限。这样排除 $1$ 处奇异质量，(3) 对附加 $iw$ 的复背景成立，其标量式两侧都取实部。逐个变量积分，实部的非负性及向量二阶积分界给出所称独立版本。

因此，按任意顺序披露 $\xi_j$，固定 $u_y>0$ 时设
$$
W_j=W_{xy}\left(u+i\sum_{a\le j}\xi_a v_a+\sum_{a>j}v_a\right).
$$
它是平方可积鞅，(4) 的方差可写为 $\sum_j\mathbb E\|W_j-W_{j-1}\|^2$。这把同一个两源扭转量拆成非负的逐批贡献。这里未证在三维临界比例柱体中方差和为常数量级。

## 弱场高斯假设下的高频质量

考虑非负 $u,v$，令
$$
H(s)=\operatorname{Re} u^{\mathsf T}m(u+i s v),\quad c=u^{\mathsf T}K_0v,\quad
V=(u+v)^{\mathsf T}K_0(u+v),\quad D=-\kappa_4\left(\sum_x(u_x+v_x)X_x\right).
$$
无 $u$ 的分支直接忽略。对 $L\ge1,R\ge0$ 有
$$
\boxed{\quad
\mathbb E[\mathbf1_{|\xi|>R}H(\xi)]\ge
c-\frac{L^2 D}{6}-\frac{1+R^2}{L^2+R^2}V.
\quad}                                                        \tag{6}
$$

确实，$H\ge0$，由 (3) 及横向核的正场上界，
$$
\mathbb E H(\xi)=u^{\mathsf T}m(u+v)\le V,\qquad
\frac1L u^{\mathsf T}m(u+Lv)
=\mathbb E\frac{1+\xi^2}{L^2+\xi^2}H(\xi).
$$
右边按 $|\xi|\le R$ 与其补集拆开，即得所需上界。另一方面，$m(u+Lv)\ge m(Lv)$。写 $w=u+v$，由横向核对非负场的逐元比较与[单方向响应亏损](../../../lee/response.md)，
$$
c-u^{\mathsf T}m(Lv)/L
=u^{\mathsf T}(K_0-K_{Lv})v
\le w^{\mathsf T}(K_0-K_{Lw})w
\le L^2D/6 .
$$
这证明 (6)。同样证明适用于将 $v$ 分为多个独立 Cauchy 变量的版本，但改变所有变量尺度时要用联合密度比，不能原样套用一维尾界。

例如一列有限图上 $c\ge c_*>0,V\le V_*<\infty,D\to0$，取 $L^2=3c_* /(2D)$，$R^2=c_*L^2/(8V_*)$。在足够靠后处有
$$
\mathbb E[\mathbf1_{|\xi|>R}H(\xi)]\ge c_*/2 .
$$
因此某一固定 $R$ 以外的这个质量若能一致小于 $c_*/2$，将排除相应高斯行为。此处频率的单位由已给定的两支测试决定。在固定图上尾质量趋零与沿图序列一致趋零必须区分。目前尚未建立对临界分离窗的一致尾界。
