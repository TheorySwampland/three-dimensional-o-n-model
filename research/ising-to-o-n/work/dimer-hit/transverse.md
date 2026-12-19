# 两个横向颜色与大实场的高斯涨落

本页给出三、四分量模型中不借助复场零点的中心极限定理。沿[实场偏差尺度](vector.md#以实场偏差定位极点窗口)放大实场后，宏观线性读数减去高斯预报值，其涨落仍有精确的高斯逼近。另得双层临界压力的首项夹逼。三、四分量需要两个不同的横向颜色，XY 的另一种方法见[双层临界窗口](crossover.md)。

## 实场定理

先取[点积比较](vector.md)的有限图或有限窗口，$N=3,4$，$Y_i$ 为正系数乘自旋，单分量零场协方差 $K$，$Kv=v>0$，$\|v\|_2=1$，$\|K\|_{\rm op}=1$。令
$$
M=\sum v_iY_i,\qquad
p(a)=\log\mathbb E\exp\left(\sum_i a_i Y_i^1\right),\qquad
\psi(s)=s^2/2-p(sv).
$$
取一列 $h\to\infty$，满足固定 $\delta>0$ 上 $\psi((1+\delta)h)\le C$。用 $\mathbb E_h$ 表示在 $h v$ 方向加实场。对任意向量值测试 $b_i\in\mathbb R^N$ 满足 $|b_i|\le C'v_i$，有
$$
\boxed{
\mathbb E_h\exp\left(\sum_i b_i\cdot(Y_i-h v_i e_1)\right)
=\exp\left(\tfrac12\sum_{ij} K_{ij} b_i\cdot b_j\right)+O(1/h).
}
\tag{1}
$$
常数只须依赖 $C,C',\delta,N$。因此任意有限组这样的线性观测沿协方差收敛的子列趋于相应高斯读数，且矩也收敛。

## 径向调整

记 $a$ 场下的纵向均值、中心化纵向协方差和横向协方差为 $m_a,L_a,T_a$。由[正场比较](vector.md#扰动的四点和正场输入)，
$$
0\le L_a\le T_a\le K,\quad m_a=T_a a,\quad
a\mapsto T_a(i,j)\text{ 逐项递减}\qquad(a\ge0).
$$
所以 $E(a)=a^{\mathsf T}K a/2-p(a)$ 的每个偏导非负，且 $\psi$ 非负、非减、凸。对于任意固定 $C_0$，在 $|s-h|\le C_0$ 时有 $0\le\psi'(s)\le C_1/h$。于是若 $|a_i-h v_i|\le C_0v_i$，则
$$
|E(a)-\psi(h)|=O(1/h),\qquad
v^{\mathsf T}(K-T_a)v=O(h^{-2}).
\tag{2}
$$
第二式用 $T_a\ge T_{(h+C_0)v}$ 和 $\psi'(s)=s\,v^{\mathsf T}(K-T_{s v})v$。

令 $b_i=d_i e_1+c_i$，$c_i\perp e_1$，$w_i=c_i/v_i$。合并外场后其模长与单位方向为
$$
a_i=|h v_i e_1+b_i|=h v_i+d_i+\frac{v_i |w_i|^2}{2h}+O(v_i/h^2),
\qquad \omega_i=(h v_i e_1+b_i)/a_i.
$$
由 (2)，
$$
p(a)-p(hv)-h v^{\mathsf T}d
=\tfrac12 d^{\mathsf T}K d+\tfrac12\sum_i v_i^2 |w_i|^2+O(1/h).
\tag{3}
$$
余下需要读出非平行场相对于已对齐场的配分比。

## 有标记的两条横向路

对 $a$ 场的指数和内部边指数作幂展开，再用球面偶矩配对。每条内圈给权 $N$，每条开放路径的两端来自外场，一律沿 $e_1$ 时内积为一。先用此非负权归一化得到路径概率，路径集合记作 $\mathcal P$，包含零长度的外端配对。把外场方向改成 $\omega_i$ 后，配分比精确为
$$
\mathbb E_{\mathcal P}\prod_{\gamma\in\mathcal P}
 (\omega_{i_\gamma}\cdot\omega_{j_\gamma}).
\tag{4}
$$
这只需球面矩的 Kronecker 配对展开，见[分量聚簇](../os/vector/cluster.md#振幅单调差与正链权)。真实权重中的 $a_i$ 对应 $Y_i^1$ 的系数，若用原始单位自旋展开，须同时带上 $Y_i$ 的缩放因子。

对任意一致有界非负实数列 $u_i$，写 $a u$ 表示逐点乘积，
$$
S(u)=\frac2{h^2}\sum_{\gamma\in\mathcal P}u_{i_\gamma}u_{j_\gamma}.
$$
将两条外腿改成第二分量，两者必须互连，因其余外端均为第一分量。每个标记路径有两种外腿次序。若同时标记两条不同路径，则第一条用第二分量，第二条用第三分量，故不能发生交叉配对。由标签对指数阶乘的消去，
$$
\begin{aligned}
\mathbb E S(u)&=h^{-2}(au)^{\mathsf T}T_a(au),\\
\mathbb E S(u)^2
&=h^{-4}\mathbb E_a\left[(Y_{au}^2)^2(Y_{au}^3)^2\right]
+2h^{-2}\mathbb E S(u^2).
\end{aligned}
\tag{5}
$$
这里 $Y_z^j=\sum_i z_iY_i^j$，$u^2$ 是逐点平方。后一式的最后一项是两次选择同一条路径的对角贡献。已加入第一方向的实场，横向仍有 $O(N-1)$ 对称性，故第一项等于 $\mathbb E_a[(Y_{a u}^2)^4]/(3h^4)$。

这个单横向第四矩不超过零场值。确实在三、四分量的振幅分块中，把第二分量放在与实场不同的方向块，给定振幅后其单轴矩随本块振幅递增，另一块的磁化均值方向相反。由 FKG 得到四阶矩对于每个纵向实场坐标的导数非正。于是单轴 Wick 给
$$
\mathbb E S(u)^2\le
\left(h^{-2}(au)^{\mathsf T} K (au)\right)^2+O(h^{-2}).
$$
由 (2)、(5) 和逐项比较，$\operatorname{Var}S(u)=O(h^{-2})$。对有符号 $u$，写成正负部分后极化，可得
$$
S(u)=(vu)^{\mathsf T}K(vu)+O_{L^2}(1/h) .
\tag{6}
$$
同样允许极化的两个有界测试不同。

最后 $\omega_i\cdot\omega_j=1-|w_i-w_j|^2/(2h^2)+O(h^{-3})$ 一致成立。由 (5) 的 $u=1$，路径条数的期望为 $O(h^2)$。取对数后使用 (6) 的极化版，
$$
\sum_{\gamma\in\mathcal P}\log(\omega_{i_\gamma}\cdot\omega_{j_\gamma})
=-\tfrac12\sum_i v_i^2|w_i|^2+
\tfrac12\sum_{ij} K_{ij} c_i\cdot c_j+O_{L^1}(1/h).
$$
这里每项内积对充分大 $h$ 为正，左边及确定性主项均非正。指数在负半轴为一 Lipschitz，故可回到 (4)。与 (3) 相加证明 (1)。对有限窗的局部极限，固定每个窗再取有限图近似，所有估计可由其零场及有限实场矩传递。也可在有限图中对缩放单位和 Perron 向量作逼近，正性保证最大特征值简单时的连续性。

## 双层在极点处的区间

以下取[三维端点](../os/vector/endpoint.md)上的方窗，且满足[平方尾部条件](highpass.md#临界自由态上的充分输入)。沿一列窗口假设实场尺度 $T_*$ 趋于无穷，$\psi(T_*)=1$。按非减函数的子列选择，进一步使
$$
e^{-\psi(T_* s)}\longrightarrow L(s)\qquad (s>0\text{ 几乎处处}).
$$
这里 $0\le L\le1$，在 $0<s<1$ 时 $L(s)\ge e^{-1}$，在 $s>1$ 时 $L(s)\le e^{-s^2}$，且允许它在有限点之后恒为零。记 $1=\ell_1\ge\ell_2\ge\cdots$ 为当前窗口 $K$ 的特征值，$Z=\mathbb E e^W$，$W=\sum Y_i\cdot Y_i'$，$M'=\sum v_iY'_i$，$Z_0=\mathbb E e^{M\cdot M'}$。则
$$
\begin{aligned}
\lim\frac{Z_0}{T_*^N}
&=(2\pi)^{-N/2}\int_{\mathbb R^N} L(|u|)^2\,du,\\
\liminf\frac{Z}{T_*^N\prod_{j\ge2}(1-\ell_j^2)^{-N/2}}
&\ge (2\pi)^{-N/2}\int_{\mathbb R^N} L(|u|)^2\,du,\\
\limsup\frac{Z}{T_*^N\prod_{j\ge2}(1-\ell_j^2)^{-N/2}}
&\le (2\pi)^{-N/2}\int_{\mathbb R^N} L(|u|)\,du.
\end{aligned}                                                       \tag{7}
$$
以下证明两端都有相同的高斯余模式行列式。没有把第二、三式的常数判为相同。

### 余模式的实场逼近

固定 $s>0$ 为收敛点，且稍大的某个收敛点仍有 $L>0$。令 $h=T_*s$。则 (1) 适用。由其高斯矩收敛，$v^{\mathsf T}(K-L_{hv})v\to0$，再用与 [XY 局部实场](crossover.md#大实场的局部误差)相同的带外和带内估计，得
$$
\|K-L_{h v}\|_{\rm F}+\|K-T_{h v}\|_{\rm F}\to0.
$$
另有 $\|m_{hv}-h v\|_2\to0$。为在实场尺度可能存在有限截止时应用核心源平移，要使平移后放大常数可以任意接近一。确实
$$
\lim_{\epsilon\downarrow0}\limsup_R
\sup_{|i-j|_\infty\le\epsilon R}\sqrt n\,\|K_{i,:}-K_{j,:}\|_2=0 .
$$
按相对距离小的近带和截断到 $M/n$ 的核分开，近带用平方尾部，截断核沿位移的每条坐标线总变差至多 $2M/n$，故行差的归一化平方至多 $C M^2\epsilon+o_R(1)$。由 $v=Kv$ 和 $v_i\asymp n^{-1/2}$ 得到所需比值。定义 $D_i(b)=(K b)_i-m_i(b)$，则 $0\le\partial_j D_i\le K_{ij}$。移去相对宽 $\epsilon$ 的边条损失至多 $Ch v_i\sqrt\epsilon$，再在 $c\epsilon^3 n$ 个允许的平移上平均，平移源被 $(1+\delta/2)h v$ 支配。由 $\psi'((1+\delta/2)h)=O(1/h)$，
$$
\sup_i \frac{D_i(hv)}{hv_i}\le C\sqrt\epsilon+C_{\epsilon}/h^2=o(1)
$$
按先 $R$ 后 $\epsilon$ 解释。结合 $v^{\mathsf T}D(hv)=O(1/h)$ 得到所述二范数收敛。仅需平移零场无限体积态的有限空间源。

取 $P=I-vv^{\mathsf T}$、$H=K-vv^{\mathsf T}$、$Z_h=Y-hv e_1$。在两份独立同一方向的场下，进一步抽取使 $\ell_j\to l_j$。平方尾紧给出 $\ell^2$ 收敛。由 (1) 和上述二阶逼近，按[分块测试](crossover.md#正场下的中心化读数)有
$$
(M-he_1,M'-he_1,W-M\cdot M')
\ \Rightarrow\ (G_1,G'_1,\sum_{j\ge2} l_j G_j\cdot G'_j),
\tag{8}
$$
右侧所有 $G_j,G'_j$ 是独立标准高斯向量。此处 $P$ 消去场的平移量。还需单层结论
$$
Q(H)=\sum_{ij} H_{ij} Z_{h,i}\cdot Z_{h,j}
\ \Rightarrow\ \sum_{j\ge2} l_j^2 |G_j|^2 .
\tag{9}
$$

为证 (9)，用块平均 $P_k$ 将 $K$ 换成 $P_k K P_k$，保持 $vv^{\mathsf T}$ 不动。固定 $k$ 时是有限组 (1) 的读数。对 $E=K-P_k K P_k$，上面的行二范数平移模和对称性给出 $\|E\|_{\rm F}=o(1)$ 及 $|E| v\le o(1)v$，这里先 $R$ 后 $k$，$|E|$ 逐项取。后一行界也可从每一行在列方向作块平均时的同一带内截断、带外总变差估计直接得到。记任一个逐项正部或负部为 $A$，故 $Av\le o(1)v$。

对任意固定 $b>0$ 及充分细的块，有
$$
\mathbb E_h \exp\left(\tfrac b2 Q_A(Z_h)\right)
\le e^{\psi(h)}\det(I-bKA)^{-N/2},\qquad
Q_A(Z_h)=\sum A_{ij}Z_{h,i}\cdot Z_{h,j}.
\tag{10}
$$
证明把右侧实场改为 $h(v-bAv)\ge0$，并在单层先加 $bQ(A)/2$。其配分比由[点积 Wick](vector.md#任意阶点积比较)控制，实场矩母函数由单轴 Wick 与协方差比较解 $K(I-bAK)^{-1}$ 控制。该比较解把 $v-bAv$ 映成 $v$，故展开 $Q_A(Z_h)$ 中的确定项与场的高斯项恰好消去 $h^2/2$。因 $\|A\|_{\rm F}\to0$、$\|K\|_{\rm F}$ 有界，固定 $b$ 时行列式因子趋一。另一方面 $\mathbb E_h Q_A(Z_h)\ge0$，因为各中心化协方差逐项非负，且第一分量的均值差同为非正。利用 $x_+\le2e^{b x/2}/b$，先取两步上极限再令 $b\to\infty$，得到 $\mathbb E_h|Q_A(Z_h)|\to0$。故误差趋零。高斯对照也有相同的分块逼近，直接用 Wick 与 Frobenius 范数即可。沿谱基展开高斯二次型便得 (9)。

### 两种高斯积分

对 $Z_0$ 用[秩一辅助场](crossover.md#秩一倾斜的辅助场)的恒等式
$$
e^{M\cdot M'}=\pi^{-N/2}\int
e^{-|h|^2+h\cdot(M+M')-|M-M'|^2/4}\,dh .
$$
取 $h=T_* u$，按整体旋转应用 (8)，并用 $e^{-2\psi(T_*|u|)}$ 的可积上界，得 (7) 第一式。将正因子 $e^{W-M\cdot M'}$ 同时乘入，只需 Fatou 即得下界，因 (8) 的余模式独立于 $G_1,G'_1$，其指数矩为所示行列式。$L$ 在正轴为非增，故上述需要稍大收敛点的限制只遗漏零权部分和至多一个端点。

对上界，由[一层高斯化](vector.md#任意阶点积比较)，$Z\le\mathbb E e^{Q(K)/2}$。线性化 $vv^{\mathsf T}$ 项，得到
$$
\frac{\mathbb E e^{Q(K)/2}}{T_*^N}
=(2\pi)^{-N/2}\int e^{-\psi(T_*|u|)}\,
\mathbb E_h e^{Q(H)/2}\,du .
$$
取固定 $0<\alpha<1$ 使 $B=K-\alpha vv^{\mathsf T}$ 逐项非负。取 $p>1$ 且 $p(1-\alpha)<1$。由于 $0\preceq H\preceq B$，有 $Q(H)=Q_H(Z_h)\le Q_B(Z_h)$。式 (10) 对 $A=B$、$b=p$ 同样成立，行列式因子一致有界。因此在 $L(|u|)>0$ 的内点，上式期望可由 (9) 传递到高斯指数矩。在全空间，被积函数均由 $C e^{-(1-1/p)\psi(T_*|u|)}$ 控制，故在 $L=0$ 处趋零，且有可积上界。由支配收敛得到 (7) 上界。最后两式沿任意谱收敛子列成立，所以可用当前窗口的行列式给出原列的界。

若能像[XY 单模式剖面](profile.md)一样控制真正双层在极点处的 $\operatorname{tr} B_{12}-v^{\mathsf T}B_{12}v$，则相对熵会给出 (8) 乘入指数后的统一可积性，使 (7) 的第二式成为等式。这一额外输入尚未在三、四分量证明。

只对一个或两个分量施加竖边时，可用未耦合的横向分量证明所需余迹界。见[投影临界剖面](projected.md)，其中给出双侧窗口的精确主项。
