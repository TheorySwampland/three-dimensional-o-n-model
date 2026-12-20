# 正场根闭迹的二访三角界

取[正场闭迹](../closed.md)的任意有限无自环铁磁 XY 图，允许逐点非负纵场。沿用根 $j$、测度 $\nu=\nu_{j,h}$、剩余半径 $r_x=\sqrt{t_x}$、耗时 $\ell_x=1-t_x$、电荷 $q$ 以及未削弱图的纵向均值 $M_x$ 和横向核 $T_{xy}=\langle Y_xY_y\rangle$。测度不再归一化，$\int d\nu=1-M_j^2$。以下是研究推导，尚待复核。

## 结论

所有位置均可重合。令
$$
 U_{xy}=\frac{2\langle Y_xY_y e^{\mathrm i q\cdot\theta}\rangle_r}
                  {\langle e^{\mathrm i q\cdot\theta}\rangle_r}.
$$
下标 $r$ 将原边 $J_{xy}$ 改为 $r_x r_y J_{xy}$，场 $h_x$ 改为 $r_x h_x$。$U_{xy}$ 为实数，可以有符号。则
$$
 \boxed{\quad
  \int \big[\ell_x\ell_y+(r_xr_y U_{xy}-2T_{xy})^2\big]\,d\nu
     +4\operatorname{Cov}(X_j,Y_xY_y)^2
   \le 16 T_{jx} T_{jy} T_{xy} .
 \quad}                                                               \tag{1}
$$
尤其记 $Y=\sum_x\ell_x$，$B_j=\sum_xT_{jx}^2$，$\chi_*=\sup_x\sum_y T_{xy}$，则
$$
 \boxed{\quad
 \int Y^2\,d\nu\le16 (T^3)_{jj}\le16 B_j\chi_*,
 \qquad
 \int Y^{3/2}\,d\nu\le4\sqrt 2 B_j\sqrt{\chi_*}.
 \quad}                                                               \tag{2}
$$
$T^3$ 是矩阵立方。在三维自由盒的齐次正场下，$\chi_*\le M(h)/h$。全空间取极限只需上界，无需构造闭迹的无限体积律。[最后配对引理](pairing.md#去掉访问点数的空间截断)将这两个矩上界的量级推到实际访问点数。

## 两个横向插入

写
$$
 R_p=F_{q+p}(r;h)/F_q(r;h),\quad
 D_x=(R_x-R_{-x})/2,\quad W=\langle X_jY_xY_y\rangle,\quad T=T_{xy}.
$$
格点也代表单位荷。两个独立物理副本的角写成 $\theta=\delta+\alpha$、$\theta'=\delta-\alpha$。固定根插入 $H_j=2\sin^2\alpha_j=1-X_jX'_j-Y_jY'_j$。由[闭迹的配对展开](../closed.md#两个局部插入)，凡只在 $\alpha$ 层添第一色腿的插入，删去根的第二色闭迹时，每条这种腿在其位置多乘一个 $r$。$\delta$ 层的插入不改。还原后两份均有相同荷 $q$，各个 Fourier 读数按 $R_p$ 求值。

先插入 $(Y_x+Y'_x)(Y_y+Y'_y)=4\sin\delta_x\sin\delta_y\cos\alpha_x\cos\alpha_y$，得到
$$
 \int r_xr_y (U_{xy}-2D_xD_y)\,d\nu
   = 2(T-M_j W-T_{jx}T_{jy}).                                           \tag{3}
$$
因为每份的 $Y_x$ 读数是 $-\mathrm iD_x$。右端来自将 $H_j$ 乘开，两个横向坐标同在一份时给 $T-M_j W$，分在两份时给 $-T_{jx}T_{jy}$。

再插入两次 $-2Y_xY'_x$，位置分别为 $x,y$。物理两份的读数为
$$
 4\langle H_jY_xY'_xY_yY'_y\rangle=4(T^2-W^2),
$$
因为 $\langle Y_jY_xY_y\rangle=0$。在双角变量中，每个 $-2Y_xY'_x=\cos 2\delta_x-\cos 2\alpha_x$ 经过删迹后变成
$$
 \ell_x+\cos 2\delta_x-t_x\cos 2\alpha_x .
$$
这里对 $\cos2\alpha_x$ 先用 $2\cos^2\alpha_x-1$，故两个插入即使在同一点也可直接相乘。记
$$
 A(t)=\begin{pmatrix}1&-t\\-t&1\end{pmatrix},\qquad
 a_x=(R_{\epsilon x})_{\epsilon=\pm1},\qquad
 a_{xy}=(R_{\epsilon x+\eta y})_{\epsilon,\eta=\pm1},
 \qquad K_x=\tfrac12 a_x^{\mathsf T} A(t_x)a_x .
$$
$\cos 2\delta_x$ 把两份的荷同时加一或同时减一，$\cos 2\alpha_x$ 把两份的荷反向改变。因此
$$
 4(T^2-W^2)=\int \left[
   \ell_x\ell_y+\ell_x K_y+\ell_y K_x+
   \tfrac14 a_{xy}^{\mathsf T}\big(A(t_x)\otimes A(t_y)\big)a_{xy}
 \right]d\nu .                                                         \tag{4}
$$
$A(t)$ 半正定。对于 $v=(1,-1)^{\mathsf T}$，$A(t)v=(1+t)v$，又 $(v\otimes v)^{\mathsf T}a_{xy}=-2U_{xy}$。故 (4) 中最后一项至少为 $(1+t_x)(1+t_y)U_{xy}^2/4\ge t_x t_y U_{xy}^2$。

将 (3) 乘 $-4T$ 加到 (4) 的相应不等式，再加 $4T^2(1-M_j^2)$ 完成平方，得
$$
 \begin{aligned}
 &\int\big[\ell_x\ell_y+\ell_x K_y+\ell_y K_x+(r_xr_y U_{xy}-2T)^2\big]d\nu
       +4(W-M_jT)^2\\
 &\qquad\le 8T\left(T_{jx}T_{jy}-\int r_x r_y D_x D_y\,d\nu\right).
 \end{aligned}                                                         \tag{5}
$$
由[单点横向平方公式](../closed.md)有 $\int D_x^2d\nu\le T_{jx}^2$。Cauchy–Schwarz 即证 (1)。各式也适用于场有零坐标的情形，处理分母时先乘回测度中的 $F_q^2$ 即可。对 $x,y$ 求和后，由 $2T_{jx}T_{jy}\le T_{jx}^2+T_{jy}^2$ 得 (2) 的第一式。第二式用 $\int Y\,d\nu\le2 B_j$。

在零场，$D_x=0$，故 (5) 右端恰为 $G_{jx}G_{jy}G_{xy}$，其中 $G=2T$ 是零场点积核。特别地，零场二访可取三角乘积前的常数一。

## 沿不同空间尺度计费

记 $Y_S=\sum_{x\in S}\ell_x$。相同推导给
$$
 \int Y_S^2\,d\nu\le
 16\sum_{x\in S} T_{jx}^2\sup_{u\in S}\sum_{v\in S}T_{uv}.
$$
任意中心的半径 $R$ 盒 $S$ 在三维自由盒里可用 $X_{2R}/2$ 控制最后一项，$X_s$ 为全空间零场点积核的半径 $s$ 盒和。这用到正场横向核不超过零场单分量核，以及零场自由盒向全空间的单调性。若 $S$ 位于距根至少 $r$ 的壳层，还可只用该壳的横向平方和。

对整条闭迹有
$$
 \int_{Y>K\chi_*}Y\,d\nu\le16 B_j/K,
 \qquad
 \int Y\,\mathbf1_{\{Y_S>u\}}\,d\nu
 \le \frac{16}{u}\sum_{x\in S} T_{jx}(T^2)_{jx}\quad(u>0).
$$
两条均直接从 (1) 求和。这些上界保留了根与各个访问点之间的三条横向关联，单独用两个一次访问概率作 Cauchy–Schwarz 不给出第三条关联。

## 一访的纵向下界

还有对任意非负场成立的夹逼。令 $L_{jx}=\operatorname{Cov}(X_j,X_x)$，则
$$
 \boxed{\qquad
 \frac{L_{jx}^2}{1-M_x^2}\le\int\ell_x\,d\nu\le2 T_{jx}^2 .
 \qquad}                                                              \tag{6}
$$
事实上，将[单点公式](../closed.md)的第二行减去第三行的两倍，记 $A_x=(R_x+R_{-x})/2$，即得
$$
 2 L_{jx}^2=\int\left[
 \ell_x(1+R_xR_{-x}-2M_x^2)-2(A_x-r_xM_x)^2\right]d\nu.
$$
$R_xR_{-x}\le1$，这是将场接到共同鬼点后在[带荷余图比较 (4)](../../infrared/charged.md#证明)中取两个端点都为 $x$，中间点为鬼点。也可将 $F_{q+x}F_{q-x}$ 和 $F_q^2$ 按双定向展开，和向净荷相同，差向在 $x$ 与鬼点间输送两单位的定向数不超过平衡定向数。有限场有 $1-M_x^2>0$，故得 (6)。对所有位置求和，这给出闭迹总耗时的纵向平方和下界，未要求有场时两个分量的二点函数同阶。
