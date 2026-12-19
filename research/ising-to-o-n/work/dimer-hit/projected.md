# 只耦合一、二个分量时的临界剖面

三、四分量模型可以利用未耦合的横向分量，把[大实场夹逼](transverse.md#双层在极点处的区间)中的下界升级为等式。关键是一个有限图 Ward 恒等式和带有微小参数偏移的相对熵估计。结果也给出极点两侧的窗口。

## 记号与结论

取零场各向同性铁磁单位球面自旋，$N=3,4$。先在有限图上，或取有限图的局部极限。沿用[点积比较](vector.md)的窗口记号，$Y_i$ 是自旋乘正系数，单分量协方差 $K$ 满足 $Kv=v>0$、$\|v\|_2=\|K\|_{\rm op}=1$。取独立副本 $Y'$，写 $M=\sum_i v_iY_i$，$M'$ 同理。以 $[m]$ 表示向前 $m$ 个坐标的正交投影，$m=1,2$。记
$$
W_m=\sum_i Y_i^{[m]}\cdot {Y'_i}^{[m]},\quad
U_m=M^{[m]}\cdot {M'}^{[m]},\qquad
Z_m(q)=\mathbb E e^{qW_m},\quad Z_{0,m}(q)=\mathbb E e^{qU_m}.
$$
用 $\mathbb E_q$ 表示 $e^{qW_m}/Z_m(q)$ 加权。记
$$
A_{ij}=\mathbb E_q Y_i^1 Y_j^1,\quad
B_{ij}=\mathbb E_q Y_i^1 {Y'_j}^1,\quad b=v^{\mathsf T} B v.
$$

**有限图结论。** 对所有 $q\ge0$，逐项成立
$$
\boxed{B\le q K A,\qquad A\le K+q K B.}                            \tag{1}
$$
若有常数 $\alpha>0$、$L_0<\infty$ 满足 $K_{ij}\ge\alpha v_i v_j$、$(K^2)_{ij}\le L_0 v_i v_j$，则对 $1\le q\le1+c_0$，
$$
0\le\operatorname{tr}B-b\le C\big[1+(q-1)b\big],\qquad
Z_{0,m}(q)\le Z_m(q)\le C Z_{0,m}(1+C(q-1)).                       \tag{2}
$$
常数仅依赖 $\alpha,L_0,N$。

**三维结论。** 取[大实场夹逼](transverse.md#双层在极点处的区间)的假设，即三维高温端点态的立方体窗、[平方尾部条件](highpass.md#临界自由态上的充分输入)，以及沿一列窗口
$$
\psi(s)=s^2/2-\log\mathbb E e^{s M^1},\qquad
\psi(T_*)=1,\qquad T_*\to\infty,\qquad
e^{-\psi(T_* s)}\longrightarrow L(s)\quad(s>0\text{ 几乎处处}).
$$
记 $1=\ell_1\ge\ell_2\ge\cdots$ 为当前窗口 $K$ 的特征值。则存在 $c>0$，使固定 $|s|<c$ 时
$$
\boxed{
\frac{Z_m(1+s/T_*^2)}
 {T_*^m\prod_{j\ge2}(1-\ell_j^2)^{-m/2}}
\longrightarrow
(2\pi)^{-m/2}\int_{\mathbb R^m} e^{s|u|^2}L(|u|)^2\,du .
}                                                                    \tag{3}
$$
在 $q=1$ 的双层权下，
$$
\big(M^{[m]}/T_*,{M'}^{[m]}/T_*,W_m/T_*^2\big)
\ \Rightarrow\ (u,u,|u|^2),\qquad
u\sim\frac{L(|u|)^2\,du}{\int_{\mathbb R^m}L(|w|)^2\,dw} .
\tag{4}
$$
特别 $W_m/T_*^2$ 的各阶矩收敛。此定理是对单层近高斯序列的条件性推论，未证明此类序列确实存在。

## 利用未耦合分量

先证 $m=2$。把两层所有格点的分量分成 $2+1$ 或 $2+2$。在条件于各点第一块长度平方的分解中，第一块是有竖直边的 XY，另一块是没有竖直边的 Ising 或 XY。振幅边缘仍满足 FKG，因为每块的方向配分函数的混合对数导数仍非负，见[振幅分解](../os/vector/cluster.md#振幅单调差与正链权)。给定振幅，第一块任意两个顶点的单分量二点是条件点积均值的一半，随该块振幅递增；第三分量的任意二点方向相反。由条件独立与 FKG，
$$
\mathbb E_q[Y_i^3 Y_x^3 X_j^1 X_k^1]
\le\mathbb E_q[Y_i^3 Y_x^3]\,\mathbb E_q[X_j^1 X_k^1],
$$
其中每个 $X$ 均可取任一层。对第三分量二点关于 $q$ 求导，应用同一负关联并取竖边和，得
$$
0\le T_{ix}:=\mathbb E_q Y_i^3 Y_x^3\le K_{ix}.
$$
这里的 $K$ 是原来未加竖边的单层协方差。

只旋转第一层的第一、第三分量，方向取 $D Y_i^3=Y_i^1$、$D Y_i^1=-Y_i^3$。原单层律不变，并有 $D W_2=-\sum_x Y_x^3 {Y'_x}^1$。分别用 $Y_i^3{Y'_j}^1$、$Y_i^3Y_j^1$ 对加权积分求导，得
$$
\begin{aligned}
B_{ij}&=q\sum_x\mathbb E_q[Y_i^3 Y_x^3 {Y'_x}^1{Y'_j}^1],\\
A_{ij}&=T_{ij}+q\sum_x\mathbb E_q[Y_i^3 Y_x^3 {Y'_x}^1Y_j^1].
\end{aligned}
$$
各项用上述负关联，利用层交换对称即得 (1)。

对 $m=1$，在原单层上先作同样的旋转。用 $X_i=Y_i^1$、$V_i=Y_i^3$，$I$ 为任意有标签的格点列。由零场旋转不变性、
[异轴负关联](../os/vector/cluster.md#常数-1-的范围)，
$$
\mathbb E X_i X_I
=\sum_{j\in I}\mathbb E V_iV_j X_{I\setminus j}
\le\sum_{j\in I} K_{ij}\mathbb E X_{I\setminus j}.
$$
在竖边指数展开的第一层用这一式。第二层的各单轴矩非负。若 $i$ 与某个竖边标签相配，选取该标签消去相应的指数阶乘，带来 $q K_{ix}$ 和留在第二层的 $X'_x$；若同层另有一个外腿 $j$，与该腿配对给出 $K_{ij}$ 乘分母。求和并除配分函数得 (1)。该证明包含 $N=4$，无需对 $1+3$ 分块的振幅断言 FKG。以上有限图推导均适用于固定窗的局部极限。

## 略超临界的余迹

由幂级数或方向分解，$A,B$ 对称且逐项非负。$B$ 还半正定，因为竖边指数是两副本之间的正核，对任意线性读数的跨层配对可写成平方和。类似地 $Z_m(q)\ge Z_{0,m}(q)$，在矩张量内积中把每条空间恒等核替换成正交投影 $vv^{\mathsf T}$ 只能降低各阶系数。于是 $\operatorname{tr}B\ge b\ge0$。

由 (1)，置 $R=qK^2+q^2K^2 B-B$，则 $R$ 逐项非负。记 $h=Bv$，$\|u\|_{1,v}=\sum_i v_i|u_i|$。有
$$
v^{\mathsf T}R=qv^{\mathsf T}+(q^2-1)h^{\mathsf T},
\quad
(I-q^2 K^2)(B_{\cdot j}-v h_j)
=q(K^2)_{\cdot j}-R_{\cdot j}+(q^2-1)v h_j .
$$
在 $v^\perp$ 上 $K$ 的加权一范数收缩因子至多 $1-\alpha$，因为可减去 $\alpha v v^{\mathsf T}$ 后逐项取上界。取 $c_0$ 使 $(1+c_0)^2(1-\alpha)^2<1$。对 $1\le q\le1+c_0$，几何级数给出
$$
\|B_{\cdot j}-v h_j\|_{1,v}
\le C(v_j+(q-1)h_j).
$$
用 $(K^2)_{ji}\le L_0 v_j v_i$，在 $\operatorname{tr}(K^2 B)$ 中把第 $j$ 列替换为 $v h_j$，总误差至多 $C(1+(q-1)b)$。替换后的迹恰为 $b$。在 $R\ge0$ 中取迹，利用 $\operatorname{tr}K^2\le L_0$，即得 (2) 的余迹界。$q=1$ 时还可沿用[单模式剖面](profile.md#逐列的平稳分解)的其余逐项及加权界。

取 $q'=1+C_1(q-1)$，以 $\nu_q,\nu_{0,q'}$ 分别表示两种倾斜概率。相对熵非负给出
$$
\log\frac{Z_m(q)}{Z_{0,m}(q')}
\le m q(\operatorname{tr}B-b)-m(q'-q)b .
$$
固定充分大的 $C_1$ 可使右边至多为常数。这证明 (2)，包括略超临界的情形。在 $q=1$ 还有
$$
D_{\rm KL}(\nu_1\Vert\nu_{0,1})
=m(\operatorname{tr}B-b)-\log\frac{Z_m(1)}{Z_{0,m}(1)}\le C .
$$
所以 $e^{W_m-U_m}$ 在 $\nu_{0,1}$ 下一致可积，因为密度比具有一致的熵界且两个配分函数之比有界。

## 临界窗口

在上述三维假设下，(2) 的矩阵条件成立，且次谱有统一间隙、特征值平方尾一致紧。沿任一子列可再取使 $\ell_j\to l_j$ 且在 $\ell^2$ 收敛的子列。对秩一耦合使用恒等式
$$
e^{q U_m}=\pi^{-m/2}\int_{\mathbb R^m}
e^{-|h|^2+\sqrt q\, h\cdot(M^{[m]}+{M'}^{[m]})-q|M^{[m]}-{M'}^{[m]}|^2/4}\,dh .
$$
取 $q=1$，$h=T_*u$。沿着 $u$ 方向倾斜两层后，用[大实场余模式极限](transverse.md#余模式的实场逼近)式 (8)，只保留前 $m$ 个坐标。该式的证明直接适用，因为块近似逐分量成立。对几乎处处满足 $L(|u|)>0$ 的 $u$，极限的余模式
$$
\mathcal R_m=\sum_{j\ge2} l_j G_j\cdot G'_j
$$
独立于两层最高模式涨落，这里 $G_j,G'_j$ 是相互独立的标准 $m$ 维高斯向量。辅助场积分的防发散因子 $e^{-2\psi(T_*|u|)}$ 在单位球外至多 $e^{-2|u|^2}$，差模式因子极限均值为 $2^{-m/2}$。因此
$$
\frac{Z_{0,m}(1)}{T_*^m}\to(2\pi)^{-m/2}\int L(|u|)^2\,du .
$$
同一积分插入有界连续测试，得 $\nu_{0,1}$ 下 (4) 左侧与 $W_m-U_m$ 联合趋于 $(u,u,|u|^2,\mathcal R_m)$，其中 $u$ 与 $\mathcal R_m$ 独立。使用上面的统一可积性，可将 $e^{W_m-U_m}$ 乘入极限。其期望极限为 $\prod_{j\ge2}(1-l_j^2)^{-m/2}$，由统一谱隙和平方尾可换回当前窗口的特征值。于是得到 (4) 与 $s=0$ 的 (3)。

最后，对 $1\le q'\le1+\epsilon/T_*^2$，取 $0<\epsilon<1$，在秩一辅助场积分中略去差模式因子，得到
$$
Z_{0,m}(q')\le
\pi^{-m/2} T_*^m\int_{\mathbb R^m}
\exp\{(q'-1)T_*^2|u|^2-2\psi(\sqrt{q'}T_*|u|)\}\,du
\le C T_*^m .
$$
末步在 $|u|\ge1$ 使用 $\psi(s)\ge s^2/T_*^2$ 对 $s\ge T_*$ 成立。由 (2)，固定充分小的 $c>0$ 使 $\mathbb E_1 e^{c W_m/T_*^2}$ 一致有界。对任意固定 $s<0$，充分大窗口满足 $\mathbb E_1 e^{2s W_m/T_*^2}\le1$，因为 $Z_m$ 在非负实轴非减。因此每个固定 $s<c$ 时 (4) 可传递到指数矩，证明 (3) 并将它扩展到全部负参数。

## 全分量仍缺的输入

若 $m=N$，第一层旋转时被选作第三分量的竖边也随之改变。在 $B$ 的 Ward 等式中会多出 $-q\sum_x\mathbb E_q[Y_i^3Y_x^1{Y'_x}^3{Y'_j}^1]$，而原来控制 $T\le K$ 的递减性也随之丧失。所需的较弱输入仅为 $q=1$ 时 $\operatorname{tr} B-b=O(1)$，这已足以给[全分量压力的下界](transverse.md#双层在极点处的区间)等式与 (4)。若再要两侧窗口，全分量已另有[微小超临界上界](vector.md#以实场偏差定位极点窗口)，在当前平方尾假设下其上界证明只用次谱隙和有界二次迹。

还有一条可直接保留的比较。将 $N$ 个分量分成大小 $m=2$ 及 $k=N-2$ 的两块，在两层振幅的独立乘积测度上，条件于振幅的两块竖边指数均值分别递增和递减。于是对 $0\le t\le1$，
$$
\mathbb E e^{W_m+t(W_N-W_m)}\le Z_m(1) Z_k(t).
$$
当 $t=1-s/T_*^2$ 后再取 $s\to+\infty$，两块秩一主项中第二块被限制到 $O(s^{-1/2})$ 的半径。若能控制全耦合下放大后的跨层分量矩阵 $T_*^{-2}\sum_i Y_i {Y'_i}^{\mathsf T}$ 的非首特征方向，这种单块扰动与整体旋转或可代替余迹估计。此处只有分块上界，未从中推出全耦合结论。
