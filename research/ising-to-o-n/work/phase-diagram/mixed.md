# Q1　能量和磁化的混合响应在各动量之间的约束

[反射面证明](normal.md)中的平移可与半径伸缩和纵场扰动同时做。这样保留了真实的热导数。下面给出一个逐动量的二阶矩阵不等式。它使每一步的正贡献显式化，也给抵消它的余项以限制。研究证明尚待复核。

## 一　结论

取三维偶周期立方体，边长 $L\ge4$，分量数 $N\ge3$，逆温 $\beta>0$，另加均匀无量纲外场 $H X_i$，$X_i=v\cdot s_i$，$|v|=1$。令
$$
 B_i=\tfrac12\sum_{j\sim i}s_i\cdot s_j,\quad m=\langle X_i\rangle,
 \quad u=\langle s_i\cdot s_{i+e_1}\rangle .
$$
以 $C(k)$ 记 $(B,X)$ 的中心化傅里叶和的协方差除以体积，用复共轭配对。由反射它为实矩阵。写
$$
 C(k)=\begin{pmatrix}Y(k)&F(k)\\F(k)&\chi(k)\end{pmatrix},\qquad
 C(0)=\nabla^2_{\beta,H}\big(V^{-1}\log Z\big),\qquad F(0)=\partial_\beta m.
$$
特别 $\chi(k)>0$，在 $\boldsymbol\pi=(\pi,\pi,\pi)$ 有 $Y=F=0$，因为每条边两个端点的贡献恰好相消。

令 $x_i=2-2\cos k_i,\ \lambda=\sum_i x_i$，写 $k\preceq k'$ 表示所有 $x_i\le x_i'$。定义
$$
 b=\frac{2\beta}{N+2\beta u},\quad
 J_{rr}=u-b,\quad J_{rx}=m(1-b),\quad J_{xx}=1-bm^2,\quad
 c=\frac{J_{rx}}{2\beta}.
$$
在任意 $k\preceq k'$ 且 $\Delta=\lambda'-\lambda>0$ 时，用撇表示在 $k'$ 读数，则 $d=J_{xx}-\beta\Delta\chi'>0$，且
$$
 \boxed{\quad R(k,k')=
 C(k)-C(k')+\frac{\Delta J_{rr}}{4\beta}
             \begin{pmatrix}1&0\\0&0\end{pmatrix}
  -\frac{\beta\Delta}{d}
       \binom{F'+c}{\chi'}\begin{pmatrix}F'+c&\chi'\end{pmatrix}
 \succeq0 .\quad}                                                     \tag{1}
$$

特别在 $0<\beta<N/2$、$H>0$ 时 $c>0$，覆盖候选重入窗口。确实在主值立方体内 $\lambda\ge4|k|^2/\pi^2$，把 $|k|^{-2}$ 的积分区域换为等体积中心球只会增大它，故 $G(0)\le(6\pi^2)^{1/3}/8<1/2$。取 $k=0,k'=\boldsymbol\pi$ 得
$$
 \boxed{\qquad
 \partial_\beta m=
 \frac{6m(1-b)\chi(\boldsymbol\pi)}
      {1-bm^2-12\beta\chi(\boldsymbol\pi)}
       +R(0,\boldsymbol\pi)_{12}.
 \qquad}                                                              \tag{2}
$$
矩阵正半定本身允许非对角元为负。下面还给出进一步划分频率之后的可加估计。

## 二　调整反射二次型

任取三个实数 $r,x,a$ 和实格点函数 $f$。在交换权
$\exp(-\frac\beta2\sum_{ij}|s_i-s_j|^2)$ 中把 $s_i$ 换成
$$
           s_i+\epsilon f_i(r s_i+xv).
$$
场项独立地改为 $(H+\epsilon a f_i)X_i$，用原自旋。令 $Q(f)$ 为新配分对数在零点的二阶导数取负。记 $E(f)=\sum_{ij}(f_i-f_j)^2$。设
$$
             K(f)=Q(f)-\beta b(r+mx)^2 E(f).                        \tag{3}
$$

沿一对相对的键反射面剖开，按[法向导数证明第二、三节](normal.md)使用每切边一个标准高斯 $y_e$，零处半盒向量仍记 $F_0$，$\|F_0\|^2=Z$。半盒的导向量是该半数据 $f_\pm$ 的线性函数 $D(f_\pm)$。记 $U=D(f_+)-D(f_-)$，$f^\pm$ 是两次反射复制。对数的二阶项给
$$
 Q(f)-[Q(f^+)+Q(f^-)]/2
       =\|U\|^2/Z-|\langle U,F_0\rangle|^2/Z^2 .
$$
第一项来自配分二阶导数，第二项正好减去一阶导数平方的差。

取 $P_e=\Delta_{y_e}-\beta$，伴随用乘积高斯测度。因为零处 $P_eF_0=0$，各 $P_e^* F_0$ 与 $F_0$ 正交且彼此正交。由 $[P_e,P_e^*]$ 的计算，
$$
 \|P_e^* F_0\|^2/Z=2N+4\beta u,\qquad
 \langle U,P_e^*F_0\rangle/Z
    =2\beta(f_{+,e}-f_{-,e})(r+mx).
$$
末式是对 $\beta|s_i+\epsilon f_i(r s_i+xv)|^2$ 求导，再把两半合回。投影到这些向量所得的平方，恰为 (3) 中扣除项的反射差。故 $K$ 的反射差就是剩余投影的模平方除以 $Z$。

将 $K$ 也用作其平移不变核的记号。若 $f$ 只在一半有支撑，$\Theta$ 表示该反射，则
$$
                      -K(f,\Theta f)\ge0.                           \tag{4}
$$
确实把 $f$ 代入反射差，一次复制为 $f+\Theta f$，另一次为零。对复函数按实部虚部分别应用即可。

## 三　把反射正性变成频率顺序

固定其余两维频率，沿第一轴的第 $n$ 个核系数取负记为 $a_n$（已作横向傅里叶变换）。对第一层和第零层之间的反射，(4) 给出
$$
                   (a_{i+j+1})_{0\le i,j<L/2}\succeq0 .
$$
于是线性泛函 $z^{n-1}\mapsto a_n$，$1\le n<L$，在次数至多 $L-2$ 的所有实线上非负的多项式上非负。事实上这种多项式分解实根与共轭根后是两个次数至多 $L/2-1$ 的实多项式的平方和。

对环面频率 $v_1$，记 $t=\cos v_1$。有
$$
     P_t(z)=\sum_{n=1}^{L-1} z^{n-1}\cos(nv_1)
       =\frac{(1+z^L)t-z-z^{L-1}}{1-2zt+z^2}.
$$
固定实 $z\ne\pm1$，右端对 $t\in[-1,1]$ 的导数为
$(1-z^2)(1-z^L)/(1-2zt+z^2)^2\ge0$。故离散的 $t\ge t'$ 使 $P_t-P_{t'}$ 在实线上非负，$\pm1$ 处由多项式连续性补上。应用上述泛函，并用轴反射使正弦部分消失，可知 $\widehat K$ 随 $2-2\cos v_1$ 不减。逐轴重复便得
$$
             \widehat K(k')\ge\widehat K(k)\qquad (k\preceq k').
$$

## 四　消去平移参数

计算 (3) 的符号。一次对数权导数为
$$
 \sum_i f_i\{2\beta r(B_i-3)+aX_i-\beta x(\mathcal L X)_i\}.
$$
负的二次对数权导数的均值为
$$
 \beta\left[6(1-u)r^2\sum_i f_i^2+
           (u r^2+2mrx+x^2)E(f)\right].
$$
这里 $\mathcal L$ 是正格点 Laplace 算子。故略去无关频率的常数，写 $C[z,w]=(z,w)C(z,w)^{\mathsf T}$，有
$$
 \widehat K(k)=\beta\lambda(J_{rr}r^2+2J_{rx}rx+J_{xx}x^2)
                    -C(k)[2\beta r,a-\beta\lambda x] + {\rm const}.
$$
令 $z=2\beta r,\ w=a-\beta\lambda x$，则任意 $z,w,x$ 均有
$$
  (C-C')[z,w]+\frac{\Delta J_{rr}}{4\beta}z^2
     +2\beta\Delta x\big((F'+c)z+\chi' w\big)
     +\beta\Delta d x^2\ge0 .                                       \tag{5}
$$
取 $z=0,w=1$，因 $\chi'>0$ 必有 $d>0$。对 $x$ 取最小值即得 (1)。

## 五　分段检验余项

定义三个实函数
$$
 \begin{aligned}
 U(k)&=1/\chi(k)-\beta\lambda/J_{xx},\\
 V(k)&=(F(k)+c)/\chi(k),\\
 W(k)&=(F(k)+c)^2/\chi(k)-Y(k)+\lambda J_{rr}/(4\beta).
 \end{aligned}
$$
则有
$$
 \begin{pmatrix}W'&-V'\\-V'&U'\end{pmatrix}
   \succeq\begin{pmatrix}W&-V\\-V&U\end{pmatrix}
           \qquad(k\preceq k').                                    \tag{6}
$$
为看清符号，令 $\widetilde C[z,w]=C[z,w]+2czw$。将 (5) 写成
$$
 \widetilde C[z,w]\ge
     \widetilde C'[z,w-\beta\Delta x]
        -\Delta J_{rr} z^2/(4\beta)-\beta\Delta J_{xx} x^2 .
$$
两边先变成 $2wt$ 减去相应二次型，再对 $w$ 取上确界。右边出现的 $2\beta\Delta xt+\beta\Delta J_{xx} x^2$ 取 $x=-t/J_{xx}$，得到 (6) 在 $(z,t)$ 上的二次型。这里 $J_{xx}>0$ 已由 $d>0$ 保证。

从零到 $\boldsymbol\pi$ 取任意逐坐标递增的频率列 $k_0,\ldots,k_s$，写 $\Delta_i U=U(k_{i+1})-U(k_i)$，其它同理。由 (6)，
$$
 \partial_\beta\log m\ \ge\
    -\frac c m+\frac{\chi(0)}{m}
        \left\{\frac c{\chi(\boldsymbol\pi)}
                -\sum_i\sqrt{\Delta_i U\,\Delta_i W}\right\}
                  \qquad(H>0).                                     \tag{7}
$$
其中 $U,W$ 增量均非负，细分只会减小根号和。也可在有限频率格上对所有这些列取最小值。若 $(\alpha,\theta)$ 两端发生重入，取趋零的正场与趋于无穷的偶周期盒，使两端磁化分别趋于 $m_*(\alpha)$ 与零（可用[正场逼近](../continuity/face.md)或压力割线选列）。沿此列 (7) 强迫
$$
   \int_\alpha^\theta\frac{\chi(0)}m
        \left\{\min_{\{k_i\}}\sum_i\sqrt{\Delta_i U\,\Delta_i W}
                 -\frac c{\chi(\boldsymbol\pi)}\right\}d\beta
                \ \longrightarrow\ +\infty ,
$$
因为 $c/m=(1-b)/(2\beta)$ 一致有界。这里 $\chi$ 是纵向读数。这个限制仍允许两个递增量在相同的低频区间集中，尚缺对其共同增量的估计。
