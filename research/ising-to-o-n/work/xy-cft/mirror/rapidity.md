# 有界外输入与一枚角移位的算子范数收缩

**格点推导，待复核。** 采用[转移分式](jacobi.md#过一层的中间向量)的 $T=U V U$。图有限，最大度四，$|J_{ij}|\le\beta\le12/25$，覆盖[零磁化温区](temperature.md)。这里直接用任意有界外输入。对一枚真自旋得到一个严格小于一的系数，右侧测试在本点允许任意量子读数，邻点只作角乘子。尚缺对右侧这类测试的可迭代估计。

## 结论

令 $p>0$，$r(x)=(x-1)/(x+1)$。对任意有界算子 $B$，不要求 Hilbert–Schmidt，按 $T$ 的谱块定义
$$
         F_{ab}=r(pa/b)B_{ab},\qquad a,b>0.
$$
这里 $a,b$ 是本征值，允许全空间张量任意辅助空间。对取有限多个本征值的谱投影 $P,Q$，$FQ$ 和 $PF$ 有界。事实上 $Q$ 只取一个本征值 $b$ 时 $FQ=r(pT/b)BQ$，左端同理。将
$$
                  D(X)=P[X,F]Q
$$
理解为由这两个单侧读数定义，不需要预设整个 $F$ 有界。

固定点 $i$，以 $\mathcal A_i$ 记只在 $i$ 上取量子算子、在相邻点上取角乘子生成的代数，别处含辅助均取恒等。假设 $B$ 与 $\mathcal A_i$ 交换。例如 $B$ 可为远离 $i$ 及其邻点的任意有界算子，或不测 $i$ 的任意磁乘子。对 $Z_i=e^{i\theta_i}$ 有
$$
                 \boxed{\quad
          \|D(Z_i)\|\le .97\!
                  \sup_{W\in\mathcal A_i,\ \|W\|\le1}\|D(W)\| .
                    \quad}                                         \tag{1}
$$
换成 $Z_i^*$ 同样成立，由全图同时反射角度即可。常数不依赖图、$p$、所取能带及辅助维数。

## 局部反交织

若 $X,Y\in\mathcal A_i$ 且 $XT=TY$，则在每对谱块上有
$$
        [X,F]_{ab}+z[Y,F]_{ab}=0,\qquad z=pa/b .                     \tag{2}
$$
这是 $F T=p T(B-F)-B T$ 与 $XB=BX,\ YB=BY$ 的直接结果。乘积中若经过中间能带，可先取有限谱和后取极限，因 $F$ 与一侧固定谱块的乘积有界。

记 $N_i=-i\partial_{\theta_i}$，$A_i=\frac12\sum_{j\sim i}J_{ij}\cos(\theta_i-\theta_j)$。用
$$
        b_n=\log\frac{v(n)}{v(n+1)},\qquad
        h(n)=\frac{1}{1+z e^{b_n}} .
$$
取 $X=U Z_i h(N_i)U^{-1}$，$Y=U^{-1}Z_i e^{b_{N_i}}h(N_i)U$。二者均有界，由 Fourier 移位直接验得 $XT=TY$。在 $X+zY$ 中只留与 $i$ 相碰的横边，得到
$$
 X+zY=Z_i-Z_i\sinh(\operatorname{ad} A_i)
                         \tanh\!\left(\frac{\log z+b_{N_i}}{2}\right).
$$
在此处及下文，$\sinh(\operatorname{ad} A_i)$ 作用于其后的算子，等于按 $e^{A_i}$ 和 $e^{-A_i}$ 共轭之差的一半。

置
$$
            W_t=Z_i\sinh(\operatorname{ad} A_i)\exp(i t b_{N_i}),
                          \qquad t\in\mathbb R.
$$
由 $\tanh(x/2)=\operatorname{pv}\int -i e^{itx}\,dt/\sinh(\pi t)$，在 (2) 中逐谱块合并得
$$
      D(Z_i)=\int_{\mathbb R}
          \frac{-i p^{it}}{\sinh(\pi t)}
                         T^{it}D(W_t)T^{-it}\,dt .                    \tag{3}
$$
分式的 Fourier 公式也见 [Huang，第十七章](https://hexagonmath.org/2612.02399v1)。可先在任意固定的两枚本点 Fourier 指标间按主值公式取矩阵元，或先把 $\tanh$ 对角元的积分对称截断。后一种做法的一致有界性来自正弦积分，对任意向量可强取极限。以下界给 $\int\|W_t\|/|\sinh(\pi t)|\,dt<.97$，故 (3) 在配对后绝对收敛且推出 (1)。

## 只在一枚圆上作平方估计

固定所有邻角，平移本点角后 $A_i=h\cos\theta$，此处 $0\le h\le2\beta$。去掉左端的 $Z_i$，所得算子在 Fourier 基是复斜对称矩阵，因为 $\cos\theta$ 的矩阵实对称。对这样的 Hilbert–Schmidt 算子 $K$，
$$
                         \|K\|^2\le\tfrac12\|K\|_{\rm HS}^2.
$$
确实任取单位 $u$ 使 $Ku\ne0$，则 $u$ 和 $\overline{Ku}/\|Ku\|$ 正交，后者的像在 $\bar u$ 方向模长恰为 $\|Ku\|$。

置
$$
       d_n=\tfrac12(e^{it b_n}-e^{it b_{n-1}}),\qquad
       a=b_0>0,\qquad B(t)=\sin^2(at)+t^2/2 .
$$
由[同侧比值差界](jacobi.md#三对角型的常数)，
$$
   \sum_n |d_n|^2\le B(t),\qquad
     \sum_{n\ge1}\log^2((n+1)/n)\le\int_1^\infty x^{-2}dx=1 .
$$
后一式在各单位区间用 Cauchy–Schwarz。相位乘子的核对两角差 $x$ 作 Fourier 和，乘上 $(1-e^{ix})/2$ 即为 $\widehat d(x)$。这是分布恒等式，故与 $\sinh(h(\cos\theta-\cos\theta'))$ 相乘消去分母后给出平方可积的核。对平均角积分并用上述半平方界得到
$$
       \|W_t\|^2\le
        \int_{-\pi}^\pi
            \frac{I_0(4h\sin(x/2))-1}{4\sin^2(x/2)}
                          |\widehat d(x)|^2\,\frac{dx}{2\pi}.         \tag{4}
$$
这里只对本点圆算子用 Hilbert–Schmidt 范数。对邻角取上确界即可，未对其它点取迹。

记 $H=2\beta$，$C_0=(I_0(4H)-1)/4$，$C_1=(C_0+H^2)/2$。由正级数，(4) 至多 $C_0 B(t)$。若
$$
                |t|(a+\tfrac12\log2)\le\pi/2 ,
$$
还可换成 $C_1 B(t)$。确实各 $d_n$ 除了同一常相位外，辐角为 $t(b_n+b_{n-1})/2$，振幅为 $|\sin(t(b_n-b_{n-1})/2)|$。上述范围内相邻辐角差至多 $\pi/2$，故
$$
    \int\sin^2(x/2)|\widehat d(x)|^2\,\frac{dx}{2\pi}
          =\tfrac12\sum_n(|d_n|^2-\Re d_n\bar d_{n-1})
          \le\tfrac12 B(t).
$$
在 (4) 的 Bessel 级数中，常数项至多 $H^2$，其余每项至少含一个 $\sin^2(x/2)$，得所称改进。

## 对实时间积分

若 (4) 上界写成 $C(t) B(t)$，则
$$
   \left(\int\frac{\|W_t\|}{|\sinh(\pi t)|}\,dt\right)^2\le
       \int\frac{|t|C(t)}{|\sinh(\pi t)|}\,dt\,
                         \left(\log\cosh a+\frac14\right).           \tag{5}
$$
这里用 Cauchy–Schwarz 与
$$
   \int\frac{|t|}{|\sinh(\pi t)|}\,dt=\tfrac12,\qquad
   \int\frac{\sin^2(at)}{|t\sinh(\pi t)|}\,dt=\log\cosh a ,
$$
分别从 $\tanh$ 的 Fourier 式在零处及对参数积分得到。

有 $\cosh a\le d_*(\beta)=1/\beta+3\beta/8$，见[角势估计](star.md#带权平方收缩)。$\beta^2(\log d_*+1/4)$ 在本区间递增，因 $\beta d_*'/d_*\ge-1$，而 $d_*>2$。$C_0/\beta^2,C_1/\beta^2$ 也递增。故对固定时间分区只需在温区的右端估计。

* $\beta\le .4$ 时全取 $C_0$，右端点 $C_0<1.19$，$\log d_*+1/4<1.23$，故 (5) 右边小于 $.74$。
* $.4\le\beta\le .48$ 时，$a\le\log(2/\beta+\beta/4)\le\log 5.1$，故 $|t|\le.75$ 可用 $C_1$。在 $.48$ 有 $C_0<2.213$，$C_1<1.568$，$\log d_*+1/4<1.068$。又
  $$
     \int_{|t|>.75}\frac{|t|\,dt}{|\sinh(\pi t)|}
         \le \frac{4 e^{-.75\pi}}{1-e^{-1.5\pi}}
                        (.75/\pi+1/\pi^2)<.131 .
  $$
  因此 (5) 至多 $(.784+.131(2.213-1.568))1.068<.97^2$。

这里的 $I_0(y)$ 上界可把 $\sum_{j\ge0}(y/2)^{2j}/(j!)^2$ 求到 $j=8$，以后用比 $1/20$ 的几何级数。由此完成 (1)。
