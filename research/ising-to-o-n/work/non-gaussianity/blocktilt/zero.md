# 张量的精确极点、尾常数和余项零点

**研究推导，待复核。** 用[球冠矩估计](cap.md)的三维临界设定，固定有限 $N\ge3$，偶周期磁化率端点，先取热力学极限，再取 W 和可积二荷纪录的共同子列。无须指定磁核 $G$ 为单质量。以下只讨论极限律。

## 行列式外的因子

给定支在紧盒 $K$ 内的有界实对称无迹矩阵窗 $T(x)$，记 $D(T), Q(T), E(T)$ 是完整张量、磁平方及余张量的积分，即
$$
             D(T)=Q(T)+E(T),\qquad Q(T)=\tfrac\alpha2
                                     \int {:X^\top T X:} .
$$
$E$ 和整个磁场独立。用 $G$ 也表示在 $L^2(K;\mathbb R^N)$ 上逐色卷积再限制回 $K$ 的算子，记
$$
           L=\alpha G^{1/2} T G^{1/2},\qquad
           R_T(z)=\mathbb E e^{zE(T)} .
$$
则 $R_T$ 是有限阶整函数，并有
$$
       \boxed{\qquad
          \mathbb E e^{zD(T)}
               =R_T(z)\det{}_2(I-zL)^{-1/2}
                \qquad(I-\Re(z)L\succ0).
          \qquad}                                                   \tag{1}
$$
根号从 $z=0$ 的一延拓。实轴上使指数矩有限的区间恰是上述区间。将全部读数换成有限个窗的线性组合也成立。

事实上由[球冠估计 (1)](cap.md#结论)对一个固定矩阵基上的各系数分别应用，$E(T)$ 有 $\mathbb E e^{t |E(T)|^\sigma}<\infty$，任意 $t>0$、$1<\sigma<(3+\rho)/(3\rho)$。Young 不等式给 $R_T$ 的阶至多 $(3+\rho)/(3-2\rho)$。算子 $L$ 是 Hilbert–Schmidt，因为 $G$ 也是，平方根在四阶 Schatten 类。对 $L$ 的特征值列 $\lambda_j$，磁平方与
$$
                   \frac12\sum_j\lambda_j(\xi_j^2-1)
$$
同律，$\xi_j$ 为独立标准正态，先对平滑的有限秩形式计算再用 Hilbert–Schmidt 收敛即可。逐项积分并使用独立性，得 (1) 和所称实轴区间。该区间内不用另加余张量指数矩条件。

## 大值的常数

设 $L$ 的最大正特征值 $\lambda$ 重数为 $m$，写 $k=m/2$。则当 $u\to+\infty$，
$$
 \begin{aligned}
      \Pr\{D(T)>u\}\sim{}&
     \frac{(u/\lambda)^{k-1}e^{-u/\lambda-k}}{\Gamma(k)}
         R_T(1/\lambda)
         \prod_{\lambda_j<\lambda}
          \frac{e^{-\lambda_j/(2\lambda)}}{\sqrt{1-\lambda_j/\lambda}} .
 \end{aligned}                                                      \tag{2}
$$
这里仅把最大特征值的全部重数拿掉。若 $D(T)$ 换成 $Q(T)$，只需去掉 $R_T(1/\lambda)$。因此尾概率之比趋于该数，若 $\operatorname{Var}E(T)>0$ 则极限严格大于一。

为证 (2)，将顶模写成 $\lambda(H-k)$，$H$ 为形状 $k$、率一的 Gamma 变量。其余量 $W$ 包括 $E(T)$，与 $H$ 独立，且 $\mathbb E e^{(1/\lambda+\epsilon)W}<\infty$ 对某个 $\epsilon>0$ 成立。在 $W\le u/2$ 上，用 Gamma 尾积分
$\Pr(H>s)\sim s^{k-1}e^{-s}/\Gamma(k)$，除以 $(u/\lambda)^{k-1}e^{-u/\lambda-k}$ 后由 $C(1+|W|)^k e^{W/\lambda}$ 支配。$u/2<W\le u$ 时同一比值至多为 $C(1+u)^{|k-1|+k} e^{W/\lambda}$，这部分及 $W>u$ 部分由多出的小指数压掉。余量的指数矩就是 (2) 末尾两个因子。

特别取固定非负非零 $v$，$T=v(aa^\top-nn^\top)$，$a,n$ 正交单位轴。$D(T)$ 和 $Q(T)$ 分别关于零对称。由正谱半径 $\lambda=\alpha\|\sqrt v G\sqrt v\|_{\rm op}$ 及 (2)，有
$$
          \lim_{j\to\infty}
              \frac{\mathbb E D(T)^{2j}}{\mathbb E Q(T)^{2j}}
                        =R_T(1/\lambda).                            \tag{3}
$$
确实将两份正尾积分，从固定大值起比较，小值段的指数幂相对全矩趋零，因为 $Q(T)$ 无界。通过颜色平面内转角，也可把两边各自改成相应复二荷的模的 $2j$ 次矩。该比值补充了[平面读数的指数半径](../rotation/radius.md#结论)。

## 如果余项非零，必有额外复零点

固定两根轴 $a,n$，记 $A=E_{aa^\top-nn^\top}$。对任意给定的非空开球 $B$，有
$$
  \boxed{\quad
     E=0
       \ \Longleftrightarrow\
     \mathbb E e^{zA(v)}\ne0
       \quad\text{对所有 }z\in\mathbb C,\quad
                  0\le v\in C_c^\infty(B).
           \quad}                                                   \tag{4}
$$
当 $N\ge5$，在余项非零时由此得到的零点必同时有非零实部和虚部。这里的零点专指余因子，不要求位于 (1) 的绝对收敛带中。

假设右侧成立。整函数 $R(z)=\mathbb E e^{zA(v)}$ 在零取一，存在整对数 $P$，在零取零，实轴上为实。由有限阶，$\Re P(z)\le C(1+|z|^l)$ 对某固定整数 $l$ 成立。在中心为零的圆上 $\Re P$ 的平均为零，故绝对值的平均也有同阶上界。看圆上各 Fourier 系数，送半径到无穷，知 $P$ 是多项式。由对称性它是偶多项式且在实轴非负。若次数 $d\ge4$，首项系数必正，在射线 $z=r e^{2\pi\mathrm i/d}$ 上送 $r\to\infty$，会违反
$\Re P(z)\le P(\Re z)$，后者由实随机变量的指数积分取绝对值得到。故 $A(v)$ 必为中心高斯，允许恒零。

于是 $B$ 内任意有限表的 $A$ 联合高斯。先对非负测试作正系数的线性组合，三阶及以上的联合累积量多项式在正开集上为零，故恒为零。再作有号线性组合并用矩确定性即可。在 $B$ 内取分居一张坐标面两侧的非负光滑窗 $u,v$，用[单侧上界 (1)](rotation.md#任意方向的单侧上界)，在负侧乘 $e^{t Z(v)}$，$t>0$，再除以其期望。由高斯平方的负倾斜、$E$ 与磁场独立及 $A$ 的联合高斯性，得到
$$
      t\,\mathbb E[A(u)A(v)]
             \le \frac\alpha2 \int u(x)G(x-\theta x)\,dx .
$$
具体地，负倾斜时正侧的 $-\alpha{:X_n^2:}(u)/2$ 均值非负，见[平面上负倾斜的计算](../onset/reflection.md#反侧的指数倾斜)，故可去掉。由 (1) 的余项整性和高斯负平方积分可在一切正剂量放开截断。送 $t\to\infty$，因 $K_0\ge0$，这些跨面配对全为零。故球内正距二点全为零，且没有对角质量。平移与局部单位分拆使 $A$ 处处为零，内部旋转再给所有 $E=0$。

最后当 $N\ge5$，由[无色圈的独立染色](../coloring/limit.md#无色表与独立染色)，对实 $\tau$ 有
$$
   \mathbb E e^{\mathrm i\tau D(T)}
     =\mathbb E\prod_\gamma
             \left[1-\frac2N(1-\cos(\tau L_\gamma(v)))\right]>0 .
$$
每因子至少 $1-4/N>0$，且 $\sum_\gamma L_\gamma(v)^2$ 几乎处处有限，故无限乘积仍严格正。$Q(T)$ 的特征函数由成对的两轴相反谱给出，也处处严格正。因此 $R_T$ 在虚轴无零点，实轴正性由定义即知。

(4) 目前只是判据。原图对磁源的实锥无零定理并未给出在整个复平面上的余因子无零性。单独的次线性矩增长也允许非高斯整函数有零点。
