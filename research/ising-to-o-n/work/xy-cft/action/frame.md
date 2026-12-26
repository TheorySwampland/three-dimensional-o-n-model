# 两种窄横向波包的 Lorentz 极限

**研究推导，待复核。** 这里仅用磁 Hilbert 空间上的标量场给出真正的 Poincaré 表示、正能量谱和[两种缩放 (3)](beam.md#两种横向缩放)。不要求单点能量投影 $\Pi$ 保持任一固定非零质量壳。以下把 $D_n$ 的同一公式用于 $p>0$ 的全空间，先在 $y_0=0$ 作计算。

## 动量变换

动量记为
$$
      P=\begin{pmatrix}p&k/2\\ k/2&q\end{pmatrix},
                \quad p=P_v,\quad k=P_y,\quad q=P_u,\quad
                4\det P=m^2 .
$$
对 $G\in SL(2,\mathbb R)$，用 $U_G$ 表动量从 $P$ 送到 $GPG^{\mathsf T}$ 的正向 Lorentz 变换，即时空取对偶逆变换。$G,-G$ 在这里作用相同。事实上标量磁场的局部词由旋转 $2\pi$ 固定，且真空循环。

用 $r=p/\rho_n,\ w=k/n$ 作缩放前的变量。在这个表示中，$D_n$ 把输入 $h(r,w)$ 送到 $n^{-1/2}h(p/\rho_n,k/n)$。置
$$
     P_0(r,w)=\begin{pmatrix}r&w/2\\ w/2&w^2/(4r)\end{pmatrix},
$$
以 $L_G$ 表在无质量壳上按 $P_0\mapsto GP_0 G^{\mathsf T}$ 推出函数的酉，在重数变量上恒等。这里测度为 $dr\,dw/r$。有以下两种强收敛，
$$
 \boxed{\begin{aligned}
 \rho_n=1,\qquad G_n=\begin{pmatrix}1&b/n\\0&1\end{pmatrix}
       &:\quad D_n^* U_{G_n}D_n\ \longrightarrow\
                      L_{\left(\begin{smallmatrix}1&b\\0&1\end{smallmatrix}\right)},\\
 \rho_n=n,\qquad G_n=G
       &:\quad D_n^* U_G D_n\ \longrightarrow\ L_G .
 \end{aligned}}                                                     \tag{1}
$$
特别对原来重数空间内任何固定闭子空间，极限都保持它。取 [单点能量场](../modular/atom.md)的 $\mathcal V=\ker\widehat R$ 就得到 $\Pi$ 标签的结论。$y_0$ 不为零时，只须把 $U_{G_n}$ 改为绕 $(u,v,y)=(0,0,y_0)$ 的同一 Lorentz 变换，因为 $D_n$ 在最左侧多了 $T_y(y_0)$。

## 重数坐标中的小群

在 $p>0$ 部分，按质量分解 Poincaré 表示。质量平方是 Casimir，故可先对它的谱分解，再在各质量上使用[传递作用的 Mackey 定理](https://arxiv.org/pdf/gr-qc/0210100#page=8)。这里系统的投影是时空平移的联合谱投影，基底是完整正质量壳，或零质量时去原点的未来光锥。$p=0$ 的非零光射线无谱投影，因为旋转将其送到不可数多条互离光射线。质量零的真空部分不计。各轨道上的不变测度可取 $dp\,dk/p$，从正能量面上的 $\delta(4pq-k^2-m^2)$ 积掉 $q$ 即得。

明确取标准点及截面
$$
       P_*=\begin{pmatrix}1&0\\0&m^2/4\end{pmatrix},\qquad
       S(p,k)=\begin{pmatrix}\sqrt p&0\\k/(2\sqrt p)&1/\sqrt p\end{pmatrix},
                         \quad P=S P_* S^{\mathsf T}.
$$
故在 $P'=GPG^{\mathsf T}$ 处，$U_G$ 的输出为原 $P$ 处的值乘以小群元
$$
                           S(p',k')^{-1}G S(p,k)
$$
的酉表示。对角正的下三角矩阵所给的小群元恒为单位。这与[两对 Weyl 坐标](radial.md#去掉横向坐标)中楔推进与零向旋转均只改变 $p,k$ 一致。两表示间的变换在每个质量壳上只相差固定的重数酉，因它与 $p,k$ 的乘法、伸缩 $p$ 及按 $p$ 平移 $k$ 都交换。以下的强收敛可逐质量证明后用有界收敛积分，不必同时选择跨质量的小群基底。

设 $G$ 第一行为 $(a,b)$。直接乘矩阵可得小群元为
$$
 \begin{pmatrix}c&d\\-m^2 d/4&c\end{pmatrix},
              \qquad c=\frac{ap+bk/2}{\sqrt{pp'}},\quad
                      d=\frac b{\sqrt{pp'}} .
$$
其中
$$
                 p'=\frac{(ap+bk/2)^2+b^2m^2/4}{p}.
$$
这一写法在 $m=0$ 时也适用，不要求该壳上的小群表示平凡。

## 两个极限

在 (1) 第一种变换，$p=r,\ k=nw$，上式中的第一行用 $(1,b/n)$，故
$$
 p'\to r'=\frac{(r+bw/2)^2}{r},\qquad
 k'/n\to w'=w+bw^2/(2r).
$$
第二种变换，$p=nr,\ k=nw$，则 $P/n$ 逐点趋于 $P_0(r,w)$，推出后也有相应收敛。两种变换的 $d$ 均趋零，$c$ 趋于一或负一，只须去掉 $r'=0$ 的零测线，故小群表示强趋于恒等。这里使用的是实际 Lorentz 群上 $-I$ 作用为单位，不是带任意旋转相位的覆盖群表示。

对每个固定质量，取两端测试为光滑紧支函数乘固定重数向量，把内积沿输入变量写出。输出测试在变换后的点取值，按上述逐点收敛与支配收敛即得弱极限。极限仍是酉，故弱收敛就是强收敛。各质量上算子范数均为一，按质量积分给 (1)。在这一步中允许 $\Pi$ 同不同质量之间耦合，只有极限中的 $L_G$ 需要和它交换。
