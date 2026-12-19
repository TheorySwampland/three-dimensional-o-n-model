# 折叠源路径的双点访问

在[点镜面折叠](../fold.md)中，配对的是总方向 $\eta$，包括镜面上的全部 $\eta$ 半边。差方向 $\alpha$ 在镜面无散度限制。本文在零外场、反射对称、铁磁 XY 有限图上工作，左右两侧之间无跳过镜面 $S$ 的边，面内边按反射约定平分。记 $x'=\vartheta x$，左内区为 $L$。令 $z_x=e^{i\theta_x}$，$z_f=\sum f_xz_x$，$f\ge0$ 支持在 $L$，$f'$ 是其反射。记

$$
G_{xy}=\langle z_x\bar z_y\rangle,\qquad
F_{i_1\ldots i_n;j_1\ldots j_n}
=\left\langle\prod_{k=1}^n z_{i_k}\bar z_{j_k}\right\rangle .
$$

测试下标按各外腿独立求和。以下为直接计数与内积推导，尚待复核。

## 定理

取原图红正腿 $a$、蓝负腿 $b'$，按 $f_a f_b$ 混合。折叠后 $\eta$ 的外荷为 $a-b$，$\alpha$ 的外荷为 $a+b$。所有 $\eta$ 入、出半边与带标签的外腿逐点作均匀双射，得到一条从 $a$ 到 $b$ 的开放迹 $\gamma$ 及闭迹。即使 $a=b$ 也保留两条标签。用原图配分函数归一化，所得正测度 $\mu_f$ 的总质量是 $V=G_{ff'}$。记

$$
M(x)=\mu_f(x\in\gamma),\qquad
H(x,y)=\mu_f(x,y\in\gamma).
$$

对 $x,y\in L$，写

$$
\begin{gathered}
u_x=G_{fx},\qquad v_x=G_{fx'},\qquad U_x=G_{xx'},\qquad
g=G_{xy},\qquad r=G_{xy'},\\
A=u_xv_y+v_xu_y,\qquad B=u_xu_y+v_xv_y,\qquad
L_{xy}=\tfrac12\big[U_x(u_y^2+v_y^2)+U_y(u_x^2+v_x^2)\big].
\end{gathered}
$$

则

$$
\boxed{M(x)=F_{ff;xx'}\le 2u_xv_x,}
\tag{1}
$$

$$
\boxed{H(x,y)\le9\left[V(r^2+U_x U_y)+6gA+rB+L_{xy}\right].}
\tag{2}
$$

关键是短距离变量 $g$ 只出现一次。直接用移荷后的六点函数做 Wick 上界会多出 $Vg^2$。这项在下文先用非直连事件剔除，再以内积法抵消。

## 一访与双访的定向转换

固定折叠后的原图无向边副本重数并给副本加标签。每条边的颜色与原方向等价于 $\eta,\alpha$ 两套定向。先固定 $\alpha$，其余 $\eta$ 的定向与配对权独立于它。所有级数非负。换色和改向只用于质量计算，不要求在改向前后保留另一层的物理源不变。

若 $\gamma$ 访问 $x$，暂不在 $x$ 处配对。这等价于两个外端都通向 $x$，允许零长段。反转 $b$ 至 $x$ 的那一段 $\eta$ 方向，得到 $\eta$ 荷 $a+b-2x$。反向时，两条同号外端必通向 $x$。$\alpha$ 仍是 $a+b$。还原红、蓝两层，分别需 $a+b-x$ 和 $-x$，即得 (1)。单访的另一表述见[净流折叠](../../embedding/fold.md)。上界使用四腿 Wick 比较。

设 $x\ne y$。仍保持 $\alpha$ 外荷 $a+b$，另取两种 $\eta$ 外荷

$$
a-b+2x-2y,\qquad a-b-2x+2y.
$$

分别在 $x,y$ 加两条同号外端，所有标签独立。在 $\eta$ 配对中记 $N_+$、$N_-$ 为原来两端 $a,b$ 不相连的质量，已对所有数据和 $a,b$ 求和。则

$$
H(x,y)\le\tfrac92(N_++N_-).
\tag{3}
$$

**证明。** 给定 $x,y$ 之外的无向配对。除 $x,y$ 外所有顶点的配对阶乘分母不变，闭迹各有两种方向，$x$ 至 $x$ 和 $y$ 至 $y$ 的回返段亦各有两种方向。$x,y$ 的局部配对取条件概率，即对添加的源标签改变配对数后始终采用归一化的均匀双射。若外端 $a,b$ 已直接接通，原双访为零。否则它们各自通向 $x$ 或 $y$，记其余 $x,y$ 之间共有 $d$ 条段。

* 若两端均通向 $x$，$d$ 为偶数。可先在 $y$ 补配，$d$ 条段在 $x$ 处形成 $d/2$ 条经 $y$ 的回返段。补配 $x$ 时把带外端的入、出段视为一个指定段。均匀置换中，含此段的循环遇到 $d/2$ 个指定其余段中至少一个的概率恰为 $d/(d+2)$。所以原双访计数是在平衡定向总数上乘 $d/(d+2)$。取 $+2x-2y$，$d$ 条段的可定向数从中心二项式变为偏一档的二项式，比例正好是 $d/(d+2)$。来自 $a$ 的段和 $x$ 的两条新增正端在配对时可以交换，故 $b$ 与 $a$ 相连的概率至多 $1/3$。两端都通向 $y$ 时取反向移荷。
* 若 $a$ 通向 $x$、$b$ 通向 $y$，$d$ 为奇数。原开迹必双访。当 $d\ge3$ 时，取 $+2x-2y$。所需的定向差由一变为三，计数比 $(d-1)/(d+3)\ge1/3$。同样，$b$ 与 $a$ 相连的概率至多 $1/3$。当 $d=1$ 时取 $-2x+2y$，唯一连接段反向，定向数不变，$a$ 不可能到达 $b$。若 $a$ 通向 $y$、$b$ 通向 $x$，交换 $x,y$ 即可。

因此逐个固定外部配对后两种移荷的非直连总量至少为原双访的 $2/9$。外腿恰位于标记点时相应段长为零，出口的置换交换仍有效。证毕。

## 同一个删路内积

为剔除原端直接相连的质量，给出共同的正测度。先从未移荷的 $\eta$ 层披露开迹 $\gamma:a\to b$ 及其每个边副本的 $\alpha$ 方向。记披露部分在各左内点的 $\alpha$ 散度与外荷 $a+b$ 合并后为 $2q$，这是偶数向量，因为 $\eta$ 的开迹边加上两条外腿在各点总度为偶数。镜面不要求 $\alpha$ 平衡。$\eta$ 在余图的散度是零。

若某点有 $h$ 个披露配对、$n$ 个未披露配对，后者包含余下外端，使用

$$
\frac1{(h+n)!}
=\frac1{n!}\int_0^1 t^n\frac{(1-t)^{h-1}}{(h-1)!}\,dt
\quad(h>0),
$$

$h=0$ 时取 $t=1$。此式同样用于镜面上的 $\eta$ 配对。写 $p_v=\sqrt{t_v}$。余下各半边和各 $\eta$ 外端都分得一个因子 $p_v$。余边耦合改为 $K_{uv}=p_u p_v J_{uv}$。选择披露的边副本并用二项式消去其原来的标号阶乘，得到披露数据与余图各自的权。除去余图和余外腿因子，所有公共权（含 $f_a f_b$ 及原图配分函数的倒数）记作 $d\rho$。

给每个左内区荷 $Q$ 记 $Z_K(Q;m)$ 为在单侧带此内部荷的读数，以 $m$ 索引未积分镜面角的 Fourier 系数。明确地，先把镜面角固定为 $\xi$，对左内角积分 $e^{i(Q,\theta)}$ 乘单侧 Gibbs 指数（面上边取一半），再取 $e^{i(m,\xi)}$ 的系数。所有系数非负且 $Z_K(-Q;-m)=Z_K(Q;m)$。下面的内积同时对 $\rho$ 积分并对所有整数 $m$ 求和，不强行指定 $q$ 或 $m$ 的总量。令

$$
Z_0=Z_K(q;m),\quad X=Z_K(q+x-y;m),\quad
Y=Z_K(q-x+y;m),\quad P=p_xp_y .
$$

由于两侧在镜面共用角变量，卷积时第二侧的 Fourier 指标取 $-m$。将第二侧电荷取反即得到以下普通实内积，没有除以任何余图的配分函数。

* 无余外端时红、蓝两侧的内部荷是 $q,-q$，于是 $\|Z_0\|^2=V$。
* 只在 $\alpha$ 另加 $\pm2(x-y)$，$\eta$ 不加任何外端，红蓝内部荷相反，没有 $P$ 因子。因此

$$
\|X\|^2=F_{f\,x\,y';f'\,y\,x'},\qquad
\|Y\|^2=F_{f\,y\,x';f'\,x\,y'}.
\tag{4}
$$

* 只在 $\eta$ 另加 $\pm2(x-y)$，并要求 $a,b$ 直接相连。披露该直连开迹后，红、蓝荷分别为 $q\pm(x-y),-q\pm(x-y)$。四条余 $\eta$ 腿给出 $P^2$。于是

$$
N_+=F_{f\,x\,x';f'\,y\,y'}-\langle PX,PY\rangle,
\qquad
N_-=F_{f\,y\,y';f'\,x\,x'}-\langle PX,PY\rangle .
\tag{5}
$$

* 在 $\eta,\alpha$ 同时加 $x-y$，对应完整读数 $F_{fx;f'y}$。若原 $a,b$ 相连，则红、蓝荷为 $q+x-y,-q$，余 $\eta$ 外端给出 $P$。若 $a,b$ 不相连，则 $x$ 的正外端必与 $b$ 的负外端连接。翻转这条 $\eta$ 迹后 $\eta$ 总荷变为 $a+b-x-y$，$\alpha$ 仍为 $a+b+x-y$，所以该项至多为 $F_{ff;yx'}$。同时加 $y-x$ 给另一式，

$$
\langle PX,Z_0\rangle\ge F_{fx;f'y}-F_{ff;yx'},
\qquad
\langle PY,Z_0\rangle\ge F_{fy;f'x}-F_{ff;xy'}.
\tag{6}
$$

以上步骤对同位带标签外腿也成立。从固定的披露数据反向合并任意余图并恢复配对，开放迹仍完全由披露的配对决定，无须余图回避开迹上的格点。

## 消去裸平方项

使用圆周 Ginibre 不等式于 $\cos(\theta_a-\theta_{b'})$ 和 $\cos(\theta_x-\theta_y)$，得到 $(F_{fx;f'y}+F_{fy;f'x})/2\ge Vg$。由 (6) 及四点 Wick 比较，

$$
\left\langle P\frac{X+Y}2,Z_0\right\rangle\ge Vg-A .
\tag{7}
$$

对六点函数使用 Wick 上界。它可先在[匹配表示](../matching.md)中取一条红正外腿与真空蓝副本叠加，沿该外腿所连的路换色，丢掉换色后仍须相连的限制，再按负伙伴求和并递归。最后取全克隆极限。列出 (4)、(5) 所用的组合，

$$
\begin{aligned}
\tfrac12(\|X\|^2+\|Y\|^2)
&\le V(g^2+U_x U_y)+gA+L_{xy},\\
F_{f\,x\,x';f'\,y\,y'},\ F_{f\,y\,y';f'\,x\,x'}
&\le V(g^2+r^2)+g A+r B .
\end{aligned}
$$

第一行两种次序的交叉项各自贡献 $2g u_yv_x$ 和 $2g u_xv_y$，平均后恰为 $gA$。当 $V>0$ 时，由平方非负与 (7)，

$$
\begin{aligned}
\langle PX,PY\rangle
&=2\|P(X+Y)/2\|^2-\tfrac12(\|PX\|^2+\|PY\|^2)\\
&\ge 2(Vg-A)_+^2/V-V(g^2+U_xU_y)-g A-L_{xy}\\
&\ge V(g^2-U_xU_y)-5gA-L_{xy}.
\end{aligned}
$$

代回 (5)、(3) 即得 (2)。若 $V=0$，原路径质量为零。若 $x=y$，直接用 $H(x,x)=M(x)\le A$、$g=1$。

## 一次二点和足以控制平滑源的命中

以下支持[标记生存估计](../marked.md)的应用。令 $W\subset L$，$\lambda$ 为其上的概率权。写 $V_0=G_{ff}$，设 $f$ 总质量为一，并有两个尺度量 $0<B_0\le A_0$ 满足

$$
V_0\lesssim A_0,\qquad V\asymp B_0,\qquad
u_x\asymp A_0,\qquad v_x\asymp B_0,\qquad
G_{xy'}\lesssim B_0\quad(x,y\in W).
$$

上式允许 $x=y$，所以包含 $U_x\lesssim B_0$。仅假定一次二点和

$$
\boxed{\qquad \sum_{x,y\in W}\lambda_x\lambda_y G_{xy}\lesssim A_0 .\qquad}
\tag{8}
$$

由[标记单访的 Cauchy–Schwarz 下界](../marked.md)，

$$
M(x)\ge\frac{u_x^2 v_x^2}{V_0 U_x+u_xv_x}\gtrsim A_0B_0.
$$

配合 (2) 得

$$
H(x,y)\lesssim B_0^3+G_{xy}A_0B_0+B_0A_0^2
\lesssim B_0 A_0(G_{xy}+A_0).
$$

于是 $N=\sum_x\lambda_x\mathbf1_{x\in\gamma}$ 满足
$\int N\,d\mu_f\gtrsim A_0B_0$、$\int N^2\,d\mu_f\lesssim A_0^2B_0$。Cauchy–Schwarz 给

$$
\boxed{\mu_f(\gamma\cap W\ne\varnothing)\gtrsim B_0\asymp V .}
\tag{9}
$$

若 $W$ 与 $f$ 支撑不交，按[标记生存](../marked.md)中 $M_W,Q_W$ 的记号，亦得到 $M_W(f,f)\le Q_W(f,f)\le(1-c)V$。比较常数只依赖上面的输入常数。没有要求 $\sum\lambda_x\lambda_y G_{xy}^2\lesssim A_0^2$。

还有两种抽样推论。第一，若独立随机标记 $\xi_x$ 为 Bernoulli，概率 $p_x>0$，用 $\tilde N=\sum_x\lambda_x \xi_x\mathbf1_{x\in\gamma}/p_x$。对标记和路径的联合测度，一阶矩不变，二阶矩多出 $\sum_x \lambda_x^2(p_x^{-1}-1)M(x)$。只需 $\sum_x\lambda_x^2/p_x\lesssim A_0$，即得平均命中质量同阶。等权等概率时，平均标记点数达到常数倍 $1/A_0$ 即可。第二，若独立抽取 $n$ 个服从 $\lambda$ 的位置，允许重复，采用命中比例，二阶矩至多为原二阶矩加上一阶矩的 $1/n$，同样只需 $n\gtrsim 1/A_0$。以上均未声称在每个随机标记集上逐样本成立。
