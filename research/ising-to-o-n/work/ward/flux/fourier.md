# XY 切向剪切的电荷计算与低能压缩障碍

平移定标中最直接的切向模板是 [斜键差](calibration.md)。本节给出它的精确角动量公式。在只含一个非零角动量的子空间上，它恰好生成中心差分。在有横向相互作用的层上，任何次指数多个这样的裸 Fourier 状态在真实低能窗中的总权重却至多为横截面积的指数小量。这个障碍不涉及临界指数。

## 有向系数

沿用 [转移定义](transfer.md)。取横向周期边长至少为三，竖向耦合为常数 $\beta>0$，横向耦合 $J>0$。记 $M=|\Lambda|$，$Z_x=e^{i\theta_x}$ 为乘法算子，$|m\rangle=e^{i\sum m_x\theta_x}$，$m\in\mathbb Z^\Lambda$，$\delta_x$ 为在 $x$ 上取一的单位向量。竖向核满足

$$
V|m\rangle=v_m|m\rangle,\qquad
v_m=\prod_x I_{m_x}(\beta),\qquad
Z_x|m\rangle=|m+\delta_x\rangle .
$$

总电荷 $q=\sum_x m_x$ 与 $T$ 对易。取正向邻对 $y=x+e_j$，对切向候选 $C$ 去掉两侧横向权重，定义 $S=-i\lambda U^{-1} C U^{-1}$。由余弦展开，

$$
S=\frac14\sum_{x,\,y=x+e_j}
 \left(Z_x V Z_y^*+Z_x^* V Z_y
       -Z_y V Z_x^*-Z_y^* V Z_x\right).
$$

在 $m$ 到 $m+\delta_x-\delta_y$ 及 $m-\delta_x+\delta_y$ 的两个方向上，矩阵元分别为

$$
f_x^+(m)=\tfrac14(v_{m-\delta_y}-v_{m+\delta_x}),\qquad
f_x^-(m)=\tfrac14(v_{m+\delta_y}-v_{m-\delta_x}).
$$

由 $I_{k-1}(b)-I_{k+1}(b)=2k I_k(b)/b$，得到

$$
\sum_x f_x^+(m)=\frac q{2\beta}v_m,
\qquad
\sum_x f_x^-(m)=-\frac q{2\beta}v_m .
\tag{1}
$$

递推由 $e^{b\cos\theta}$ 的导数作 Fourier 变换即得。特别地，每个固定电荷块内全部有向系数之和为零，两个方向分开看则有精确净值。

令 $\Pi$ 为 $\{|\delta_x\rangle:x\in\Lambda\}$ 的张成空间投影，$P_j|\delta_x\rangle=|\delta_{x+e_j}\rangle$。写 $\rho=I_1(\beta)/I_0(\beta)$。逐项代入可得

$$
\Pi V\Pi=\rho I_0(\beta)^M\Pi,\qquad
\Pi i S\Pi=-\frac{1-\rho^2}{2\rho}\,\Pi V\Pi\,\frac i2(P_j-P_j^*).
\tag{2}
$$

这是去掉 $U$ 后压到裸单电荷态的公式。总电荷为一的空间远大于这里的 $M$ 维空间，它允许任意多个正负电荷对。

## 正系数不足以保留有向下界

给非负实向量 $u_m$，考虑 $\sum_{m,x}u_m f_x^+(m)u_{m+\delta_x-\delta_y}$。即使 $u$ 在 $q=1$ 块且平移不变，也不能把 (1) 的正号照搬到这项二次型。

在相邻 $x,y$ 取 $m_x=m_y=-1$，在另一点 $z$ 取 $m_z=3$，其他为零。令 $m'=m+\delta_x-\delta_y$。则 $q=1$，而 $f_x^+(m)$ 的符号是 $I_2(\beta)-I_0(\beta)<0$。在 $m,m'$ 及其全部平移上令 $u=1$，其他为零。唯一的取值三的位置用作标记，不同平移之间没有单个 $\delta_x-\delta_y$ 跃迁。每个平移内只有上述正向跃迁，反向不属于同一正方向，因为边长至少为三。所以这个二次型严格为负。这并不排除对特定的转移本征向量有额外正性。

## 匹配导致的 Fourier 分散

下面的结论不需要横向周期边界。取横向不交边匹配 $\mathcal M$，大小为 $k$。置 $b=J/2$，

$$
r=\min\{I_1(b)/I_0(b),1/b\}>0.
$$

对任一 Fourier 系数皆非负的向量 $u\in \mathcal H$，任一 $m$ 满足

$$
\boxed{\quad \|Uu\|^2\ge
 (1+2r^2)^k\,|\widehat{Uu}(m)|^2.\quad}
\tag{3}
$$

证明如下。对每个匹配边 $e=\{x,y\}$，记 $d_e=\delta_x-\delta_y$，$D_e$ 表示 Fourier 系数列上取 $m\pm d_e$ 两点平均的算子。因 $I_{-n}=I_n$ 及 (1) 中的递推，

$$
\tfrac12\big(I_{n-1}(b)+I_{n+1}(b)\big)\ge r I_n(b)
\quad(n\in\mathbb Z).
$$

$D_e$ 作用在横向乘子 $e^{b\cos(\theta_x-\theta_y)}$ 的系数上正是这个相邻平均。其余层内乘子与 $u$ 的系数非负，卷积保持不等式。对匹配的任一子集 $L$ 同时操作，得

$$
2^{-|L|}\sum_{\epsilon_e=\pm1}
 \widehat{Uu}\left(m+\sum_{e\in L}\epsilon_e d_e\right)
 \ge r^{|L|}\widehat{Uu}(m).
$$

匹配边不共享端点，故不同子集及符号选择给出不同动量。平方后用 Cauchy–Schwarz，再对所有 $L$ 求和，得到 $\sum_L 2^{|L|}r^{2|L|}=(1+2r^2)^k$，即 (3)。无限级数可对非负系数的有限截断先证明再取极限。

## 全低能窗的稀疏投影

记 $P_{\le E}=1_{[0,E]}(H)$，$P_F$ 为任意有限动量集 $F$ 的坐标投影。则

$$
\boxed{\quad
\|P_F P_{\le E}\|^2\le \|P_F P_{\le E}\|_2^2
\le |F| e^E(1+2r^2)^{-k/2} .
\quad}
\tag{4}
$$

第二个范数为 Hilbert–Schmidt 范数。事实上，常函数 $1$ 是单位向量。$V U1$ 的 Fourier 系数非负，故由 (3) 取 $m=0$，

$$
\lambda\ge\|T1\|\ge (1+2r^2)^{k/2}\langle1,T1\rangle.
$$

另一方面，$T$ 的角度核处处正且 Fourier 基函数模为一，因此对所有 $m$，

$$
0\le\langle m|T|m\rangle\le\langle1,T1\rangle.
$$

由谱序 $P_{\le E}\le e^E T/\lambda$，在 $F$ 上取迹即得 (4)。对有 $k\ge cM$ 大匹配的横截面，若 $E=o(M)$ 且 $\log|F|=o(M)$，则这个上界随面积指数衰减。特别地，单电荷的 $M$ 个坐标不可能近似任意单位低能态。

投影定理只排除了裸角动量坐标的稀疏截断。它不排除先以真空态作局部修饰，或让每个格点保留固定数目的谐波从而使总状态数随面积指数增长。式 (1) 给出的净值是在全电荷空间中的未加权行程，(4) 则说明在平移定标时不能忽略虚电荷对。
