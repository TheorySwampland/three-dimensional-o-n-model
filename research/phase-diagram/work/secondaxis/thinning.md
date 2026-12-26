# 随机读取整批有向次数后的绕孔相位

**研究推导，待复核。** 在[独立删边的比较](../erosion/dilution.md)中把荷矩换为相位配分比的任意固定次幂。这样可以同时读取随机键集上所有实际有向次数。厚方环中，取开温带内的典型温度，读数规模可以严格超过面积阶，绕孔奇偶的归一化偏差仍趋于零。即使取固定小正密度，也有一致的判别错误下界。这里抽样遍布体积，与[同时读取一张薄层的完整半径](../solid/holonomy.md#厚方环的典型切口)使用的几何和信息不同。

## 给定有向表

有限零场 XY，$0\le J_e\le B$，$A$ 为任意实边相位。记
$$
           X=e^{\mathrm i A\cdot I},\qquad
           D_J=\mathbb E X=\frac{Z_J(A)}{Z_J(0)}>0,\qquad
           H_J=-\log D_J ,
$$
$I$ 为真空有向 Taylor 流净数。每条键以概率 $q_e$ 独立抽中，所得集合 $S$ 与真空流独立。读出 $S$ 及每条入选键的两向全部次数，记 $\mathcal R$。对任意 $m\ge1$，有只依赖 $m,B$ 的 $C_m$ 使
$$
 \boxed{\quad
     \mathbb E\,|\mathbb E[X\mid\mathcal R]|^m
        \le \mathbb E_S D_{J\setminus S}^m \le D_{J'}^m,\qquad
                  J'_e=J_e(1-q_e)^{C_m}.
 \quad}                                                              \tag{1}
$$
$J\setminus S$ 将 $S$ 键强度变为零。第一步对任意固定集合逐份记录都成立。事实上余图中只留下一个确定的整数散度，读出的相位仅乘模一数。用[任意整数荷的相位比较](common.md#任意子图上的同一规范类)即可。该步对固定带荷流也成立，但下文的定心使用真空。

## 将硬删除换成小幅降温

只看一条键的强度 $t$，其它键固定，写 $D(t),H(t),\Delta(t)=H'(t)$。由[任意相位的双角平方](../../../ising-to-o-n/work/lee/phase/rayleigh.md#任意偏移的比较)，$Z_t(0)Z_t(A)\Delta(t)$ 是关于 $t$ 的非负系数级数。两个配分在 $[0,t]$ 的变化倍数分别至多 $e^t$，故
$$
           0\le H(t)-H(0)\le t e^{2B}\Delta(t),\qquad
                         H(t)-H(0)\le 2B.
$$
对 $f(t)=D(t)^m$，因此
$$
                 0\le f(0)-f(t)\le C_m t(-f'(t)),
             \qquad C_m=e^{2(m+1)B}.
$$
置 $P(t,u)=e^{-u}f(t)+(1-e^{-u})f(0)$。有 $\partial_u P\le-C_m t\partial_t P$，沿 $t(v)=t\exp[-C_m(u-v)]$ 从零至 $u$ 积分，得
$$
                   P(t,u)\le f(te^{-C_mu}).
$$
取 $u=-\log(1-q_e)$，依次对每键使用，独立性给 (1)。$q_e=1$ 用连续性。此处先对每张删图取归一配分比，未对图的取样律另加配分权。

## 厚环中超过面积阶的读数

用[自由厚环](annulus.md#结论和输入) $V_r$，厚度比例固定，$A$ 在切口取 $\pi$，其余处为零，$X=(-1)^W$。设 $\kappa>0$ 满足[厚环上界 (5)](../solid/holonomy.md#厚方环的典型切口)，即
$$
                         0\le H_{\beta_c}\le C r^{1-\kappa}.
$$
取任意 $0<\gamma<\kappa$，以共同概率 $q=r^{-1+\gamma}$ 抽取，$|\mathcal R|$ 若按键计则以趋一概率为 $\Theta(r^{2+\gamma})$。在几乎每个 $\beta\in(0,\beta_c)$，沿二进 $r\to\infty$，有
$$
       \left\|\frac{\mathbb E_\beta[X\mid\mathcal R]}{D_\beta}-1\right\|_m
                                      \longrightarrow0
                         \qquad(1\le m<\infty).                      \tag{2}
$$
这里期望包含抽样。事实上由 (1)，左侧中未减一的变量 $Y$ 满足
$$
       \mathbb E Y=1,\qquad
       \mathbb E|Y|^m\le
          \exp\{m[H_\beta-H_{\beta(1-q)^{C_m}}]\}.
$$
方括号非负，其关于 $d\log\beta$ 从 $0$ 到 $\beta_c$ 的积分至多
$C_m[-\log(1-q)]H_{\beta_c}\lesssim_m r^{\gamma-\kappa}$，只需平移积分变量。故在二进 $r$ 上可和。取所有整数 $m\ge2$ 的共同满测集，先由 $\mathbb E|Y-1|^2\to0$，再用任意高阶矩有界插值，得到 (2)。

特别在 $\beta_\chi<\beta<\beta_c$ 的上述典型温度，取[同一批厚环尺度](annulus.md#结论和输入)，有 $1-D_\beta\ge c$。绕孔为奇与为偶时 $\mathcal R$ 的条件律总变差趋零。因为它恰为
$$
                 \frac{\mathbb E|\mathbb E[X\mid\mathcal R]-D_\beta|}
                           {1-D_\beta^2}.
$$
该式控制的是整个对象，不能由逐键边缘的总变差直接推出。

## 固定密度时仍有误判

对任意固定 $\beta>\beta_\chi$，取 $B\ge\beta$，选 $q_0>0$ 使 $\beta(1-q_0)^{C_1}\ge\beta_\chi$。此处不需要 $\beta\le\beta_c$，也不需要在温度上舍去零测集。在上述厚环尺度列，对全图共同抽取概率 $q\le q_0$，根据 $\mathcal R$ 所作的任意奇偶判断都满足
$$
    \Pr(\text{判断错误})
       \ge \frac{1-\mathbb E|\mathbb E[X\mid\mathcal R]|}{2}
       \ge \frac{1-D_{\beta(1-q)^{C_1}}}{2}\ge c>0.                    \tag{3}
$$
对任意角 $t$，还可以用 (1) 和[任意绕角上界 (7)](annulus.md#任意绕角)得到
$\mathbb E|\mathbb E[e^{\mathrm i tW}\mid\mathcal R]|\le e^{-c(1-\cos t)}$。

(2) 和 (3) 都可用于同一批候选键上的较少信息，例如逐键只读净数或只读部分箭头，也可在其中按已读结果选取后续读数。这里要求全部信息都来自原记录和独立辅助随机数。还可在抽取方向前先给全图的桥半径，详见[先读全部时钟的估计](../solid/holonomy.md)。(3) 在这种加强下仍成立。若强制读取同一张完整切面，则它必然直接给出奇偶，本页没有把体积内独立取样换成这样的整面读数。
