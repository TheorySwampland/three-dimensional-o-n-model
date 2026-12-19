# 圆周副本、条件符号与四点核

本文给出有限图上的直接推导，不需临界假设。Gram 表示与[匹配的残余核极化](../sector/residue/polarization.md)有相同的四腿输出，路径与删点操作不同。下文的定量问题仍有缺口。

## 条件符号

取任意有限无向图、耦合 $J_{ij}\ge0$，自旋 $z_i=X_i+iY_i=e^{i\theta_i}$，各点先验独立 Haar，密度正比于 $\exp(\sum J_{ij}\cos(\theta_i-\theta_j))$。令 $r_i=X_i^2$，写 $X_i=\sigma_i\sqrt{r_i},Y_i=\tau_i\sqrt{1-r_i}$。条件于 $r$ 的两套符号相互独立，分别是耦合 $J_{ij}\sqrt{r_ir_j}$ 与 $J_{ij}\sqrt{(1-r_i)(1-r_j)}$ 的零场 Ising。记第一套的配分函数和条件二点为 $Z_I(r),T_{ij}(r)=\mathbb E[X_iX_j\mid r]$，则

$$
d\nu(r)\propto Z_I(r)Z_I(1-r)\prod_i\frac{dr_i}{\pi\sqrt{r_i(1-r_i)}}.
$$

$T_{ij}$ 递增，$\nu$ 有 FKG。确切地说，Ising 的第一与第二 Griffiths 不等式给出 $\log Z_I$ 对耦合的所有一阶和二阶偏导非负。不同坐标 $r_i,r_j$ 下，链式法则给出 $\log Z_I(r)$ 的混合偏导非负，$\log Z_I(1-r)$ 的混合偏导也非负。由内部矩形积分与连续性，两个配分函数之积满足格条件，再对单点弧矢律作有限网格逼近即可。自旋的符号表示可接 Edwards–Sokal 耦合，$T_{ij}$ 即 $\sqrt{r_i r_j}$ 乘上该条件 Ising 的 FK 连接概率。FKG 在这里只用于幅度和条件均值。

记 $M_X=\sum f_i X_i$，$f_i\ge0$，$V(r)=\mathbb E[M_X^2\mid r]$。由全局圆周旋转，$\mathbb E M_X^4=3\mathbb E[M_X^2M_Y^2]$。于是

$$
D_f=-\kappa_4(M_X)=-3\operatorname{Cov}_{\nu}(V(r),V(1-r))\ge0,
\qquad
\mathbb E_{\nu}[-\kappa_4(M_X\mid r)]=D_f+3\operatorname{Var}_{\nu}V.
$$

这给出幅度混合后净亏损的独立表达。直接平均条件 Ising 的下界会多出方差，不能略掉。逐系数地，

$$
D_{ab|cd}=\langle X_a X_b\rangle\langle Y_cY_d\rangle-\langle X_a X_b Y_c Y_d\rangle
=-\operatorname{Cov}_\nu(T_{ab}(r),T_{cd}(1-r))\ge0.
$$

同分量四阶亏损是三种 $D_{ab|cd}$ 之和，可由全局旋转后比较四次齐次多项式的系数证明。这种由异分量负相关得到 Lebowitz 界的做法与 [Chayes 的 Ashkin–Teller 论证](https://doi.org/10.1016/S0378-4371%2899%2900516-6)相关。

## 两副本的四色坐标

取独立副本 $X',Y'$，定义

$$
u=(X+X')/\sqrt2,\quad v=(X-X')/\sqrt2,\quad
p=(Y+Y')/\sqrt2,\quad q=(Y'-Y)/\sqrt2.
$$

每点有 $uv=pq$，两副本能量等于四个实坐标的同色边能量之和。写 $\theta=\alpha-\delta,\ \theta'=\alpha+\delta$，其中先验的两角独立 Haar。令 $A=(\cos\alpha,\sin\alpha)$ 与 $B=(\cos\delta,\sin\delta)$，则

$$
\begin{pmatrix}u&q\\p&v\end{pmatrix}=\sqrt2 A B^{\mathsf T}.
$$

因此固定边重数展开 $\exp(2\sum J_{ij}(A_i\cdot A_j)(B_i\cdot B_j))$ 后，两组角积分完全分开。对同一个权 $f$ 用大写字母表示四个坐标的加权和，则

$$
D_f=6\mathbb E[UVPQ],
\qquad \mathbb E[u_a p_b\sin(2\alpha_x)]=\langle X_a X_x\rangle\langle X_b X_x\rangle.
$$

第二式用 $\sin(2\alpha_x)=Y_x X'_x+X_xY'_x$ 与反射对称。前式中的四个坐标恰要求两组角积分的外腿配对不同，见[定向计数](../switch/identity.md)。后式的标记来自跨副本的一个二次谐波，实际开迹的单访与双访见[删环证明](../ising-i/trace.md)。

## 一条跨色开迹给出的 Gram 表示

记 $Z_J(P)$ 为插入 $e^{i(P,\theta)}$ 的配分函数，$Z=Z_J(0)$，$G_{ab}=Z_J(a-b)/Z=2\langle X_aX_b\rangle$。顶点亦指单位电荷。记

$$
F_{ac;bd}=Z_J(a+c-b-d)/Z,\qquad
L_{ac;bd}=\frac{G_{ab}G_{cd}+G_{ad}G_{cb}-F_{ac;bd}}2 .
$$

**命题。** 固定任意 $a,c$，则 $(L_{ac;bd})_{b,d}$ 为完全正矩阵，即非负向量的外积之和或其极限。外腿可以同址。特别地，固定 $h,k\ge0$，任意实 $v$ 均有 $L_{hk;vv}\ge0$。若 $f\ge0$，写 $V=G_{ff}$，则

$$
L_{ff;ff}=V^2-\tfrac12\mathbb E\left|\sum_a f_a z_a\right|^4=\tfrac43 D_f.
$$

**开迹。** 取独立两套有向流，源 $a-b$ 与 $c-d$。把第二套箭头反向后与第一套合并成 $\alpha$ 层，保留原方向的和记作 $\delta$ 层。两层电荷是 $a-b-c+d$ 与 $a-b+c-d$。每条边副本两层方向的组合等同于原先给定副本颜色和方向，边权为 $J_e/2$。同一无向边的 $n$ 个副本区别编号，再除以 $n!$。对应顶点处加上 $\alpha$ 层端头，在每点的正负半边之间取均匀双射。以 $Z^{-2}$ 归一，全部样本质量为 $G_{ab}G_{cd}$。

记 $P=ab|cd,Q=ac|bd,R=ad|bc$。若 $W_P,W_Q,W_R$ 是固定总边重数下的无向开迹配对权（每闭圈乘 $2$，除以逐顶点的配对阶乘），则三种平衡电荷的定向数为 $n_P=W_Q+W_R$ 及其循环置换，详见[定向计数](../switch/identity.md)。上述样本中，$\alpha$ 开迹把 $a$ 接到 $c$ 的质量在固定总图上为 $W_Q n_Q$ 乘共同的边权。因 $2W_Q=n_P+n_R-n_Q$，求和后此事件的质量恰为 $L_{ac;bd}$。这里标签与空间点分开处理，$a=c$ 时可有零长开迹。

**披露。** 只披露从 $a$ 到 $c$ 的这条有向开迹 $\gamma$ 及其每条边在 $\delta$ 层的方向。将路径的 $\alpha$ 外电荷记为 $a-c$，披露部分在 $\delta$ 层的对应电荷记为 $s$，采用同一流向约定。逐点有 $s\equiv a+c\pmod 2$，令

$$
r=\frac{a+c-s}{2}.
$$

这一步的 $r$ 是总和为 $1$ 的整电荷，与上文的幅度变量分开使用。余图两层电荷分别为 $d-b,2r-b-d$，还原成独立圆周流，正好是 $r-b,r-d$。剩余端头 $b,d$ 和所有余边不受其他限制。

设披露的路径在 $v$ 经过 $h_v$ 个配对，含其外腿，余图的配对数为 $m_v$，含尚未披露的外腿。若 $h_v>0$，用

$$
\frac1{(m_v+h_v)!}=\frac1{m_v!}
\int_0^1 t_v^{m_v}\frac{(1-t_v)^{h_v-1}}{(h_v-1)!}\,dt_v .
$$

若 $h_v=0$ 取 $t_v=1$。记 $p_v=\sqrt{t_v}$，则 $t_v^{m_v}$ 为每个剩余半边及端头贡献 $p_v$。故余图的耦合为 $K_{ij}=p_ip_jJ_{ij}$，余端头另贡献 $p_b p_d$。边副本的编号通过选择披露子集的二项系数把原阶乘分为披露与余图的两个阶乘。指定开迹及其有序边副本、在两层的方向后，任意余图配对都能唯一补回样本，没有对余图避开某个顶点的限制。

将披露数据的权、上述 $t$ 积分权和 $Z^{-2}$ 合为正测度 $\rho_{ac}$，不含余配分函数与余端头因子。该测度仅依赖 $a,c$ 及原图耦合。遂有

$$
\boxed{\displaystyle
L_{ac;bd}=\int p_b Z_K(r-b)\,p_d Z_K(r-d)\,d\rho_{ac}.}
$$

电荷配分函数均非负，各项在原指数的绝对收敛展开内求和。构造从不除以余图配分函数，稀疏图也无遗漏。由对角有限及 Cauchy–Schwarz 可对有符号的有限测试求和。

## 局部读数与尺度

对两端点 $a,c$ 固定总边重数，记 $n=N_{a-c}$，$b_x=N_{a+c-2x}$。用[拆点计数](../switch/identity.md)有 $0\le b_x\le n$。在两副本边权下，$F_{ac;xx}$ 是 $b_x^2$ 的和，$G_{ax}G_{cx}$ 是 $n b_x$ 的和。于是 $0\le F_{ac;xx}\le G_{ax}G_{cx}$，得到

$$
\tfrac12 G_{ax}G_{cx}\le L_{ac;xx}\le G_{ax}G_{cx}.
$$

另一种配对给出精确式 $L_{ax;cx}=G_{ax}G_{cx}/2$，因为 $|z_x|^2=1$。令 $m_x=G_{fx}$，$f\ge0$，可写出

$$
L_{ff;ff}=\left\|\sum_x f_x B_x\right\|^2,
\qquad
\tfrac12 m_x^2\le\|B_x\|^2\le m_x^2,
\qquad B_x\ge0,
$$

其中 $B_x=p_x Z_K(r-x)$，底测度是 $\sum_{a,c}f_af_c\rho_{ac}$。故无条件有

$$
D_f\ge \tfrac38\sum_x f_x^2 m_x^2.
$$

每个 $B_x$ 都非负，故得以保留平方和的对角。若 $f$ 是大盒指示，这个估计通常只给方差平方的逆体积倍数。仅依靠逐点非负与 Gram 性还不能推出

$$
\left(\sum_x w_x m_x^2\right)^2
\ \lesssim\ D_f\sum_{x,y}w_xw_yG_{xy}^2,\qquad w\ge0.
$$

例如在抽象 Hilbert 空间里，具有指定范数的 $B_x$ 可以有两两不交的支集。上式需要进一步控制不同端点的残余电荷函数之间的重叠。也不能将 $L_{ac;bd}$ 直接当作以 $(a,c)$ 与 $(b,d)$ 为指标的半正定矩阵。取只有一条边的两点图和 $g=(1,-1)$，强耦合下 $|z_1-z_2|^2$ 是相角差平方的一阶近似，$\mathbb E|z_1-z_2|^4/G_{gg}^2\to3$，故 $L_{gg;gg}<0$。严格说，角差 $u\in[-\pi,\pi]$ 密度正比于 $e^{-J(1-\cos u)}$，换元 $v=\sqrt J u$，以 $2u^2/\pi^2\le1-\cos u\le u^2/2$ 作支配收敛即可得到该比值。强耦合反例针对任意实系数的整体半正定性，尚未排除非负探针与对角读数的特定比较。

以上固定有限外腿的关联不等式均能沿自由盒的任意局部弱收敛子列传递。Gram 公式在此直接作为有限图证明，不预设极限中仍有一条有限路径。
