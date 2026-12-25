# 后验双抽样消去匹配熵中的三次迹

[周期两道平面切口的低精度上界](torus.md)用三次迹控制 Gaussian 参考展开的余项。本页把它提高到四次迹，因而两道切口只需 $\Delta<3/4$。首先给任意有限维信号的估计。

## 一般报告

取有界随机向量 $U$，$U'$ 为独立同律副本，$Y=U+Z$，$Z$ 是独立标准高斯。写
$$
 B=\log\mathbb E e^{U\cdot U'},\quad M=\mathbb E UU^{\mathsf T},
 \quad m=\mathbb E[U\mid Y],\quad P=\mathbb E mm^{\mathsf T}.
$$
给定任意实对称 $A\succeq0$，令 $D_A=D(\mathcal L(Y)\Vert\mathcal N(0,I+A))$，$C=A(I+2A)^{-1}$。则

$$
 \boxed{\quad
 D_A\le B-\operatorname{Tr}(C(M+P))
          +\log\det(I+A)-\tfrac12\log\det(I+2A).\quad}              \tag{1}
$$

特别地，
$$
 D_A\le B-\operatorname{Tr}(A M)+\tfrac12\operatorname{Tr}A^2
           +3\operatorname{Tr}(A^3 M)+C_0\operatorname{Tr} A^4        \tag{2}
$$
其中 $C_0$ 为绝对常数。这里 $M$ 可以含均值项，$A,M$ 不必对易。若 $\operatorname{Tr} A M\ge\operatorname{Tr}A^2$，则所需重叠上界的主项仍是 $\frac12\operatorname{Tr}A^2$，与[纯噪声熵半因子](subtraction.md)相同。

## 证明

在给定同一个 $Y$ 后独立抽取两份后验 $V,W$。边缘分别与 $U$ 同律，但联合律通常不独立。用此联合律在 $B$ 上作熵变分，由 $V,W$ 给定 $Y$ 后条件独立，

$$
 B\ge\mathbb E V\cdot W-I(V:W)
         =\operatorname{Tr} P-2 I(U:Y)+I(V,W:Y).                    \tag{3}
$$

令 $D_0$ 为相对标准高斯的熵，有 $I(U:Y)=\tfrac12\operatorname{Tr}M-D_0$。用
$$
        L=(I+A)(I+2A)^{-1}=I-C
$$
对 $Y\mid V,W$ 取试探高斯 $\mathcal N(L(V+W),L)$，条件相对熵非负给
$$
 \begin{aligned}
 I(V,W:Y)\ge{}&-D_0+\tfrac12\operatorname{Tr}(I+M)
                 -\tfrac12\log\det L\\
 &-\tfrac12\operatorname{Tr}\big[L^{-1}(I+M)-4M+2L(M+P)\big].
 \end{aligned}
$$

最后一项用 $\mathbb E Y(V+W)^{\mathsf T}=2M$ 和 $\mathbb E (V+W)(V+W)^{\mathsf T}=2(M+P)$。设 $K=A(I+A)^{-1}$，则 $L^{-1}=I+K$，且
$$
 D_0=D_A+\tfrac12\operatorname{Tr}(K(I+M))
                         -\tfrac12\log\det(I+A).
$$
代回 (3) 即得 (1)。

用线性预测 $KY$，
$$
 P\succeq MK+KM-K(I+M)K ,
$$
因为两边之差是 $m-KY$ 的非中心二阶矩。故
$$
 \operatorname{Tr}(C(M+P))
   \ge\operatorname{Tr}(C(I+2K-K^2)M)-\operatorname{Tr}(C K^2).
$$
对于每个标量 $a\ge0$，令 $c=a/(1+2a)$、$k=a/(1+a)$，则
$$
 \begin{aligned}
 a-c(1+2k-k^2)&=\frac{a^3(3+2a)}{(1+2a)(1+a)^2}\le 3a^3,\\
 c k^2+\log(1+a)-\tfrac12\log(1+2a)&\le \tfrac12 a^2+C_0 a^4 .
 \end{aligned}
$$
第二式在零点的三次项恰好抵消，大于一时直接放大。由谱演算及 $M\succeq0$ 得 (2)。

## 两个周期切口

沿用[周期观测](torus.md)的三维 XY 假设，仍取非零全格距极限。设 $\Delta<3/4$。每个观测窗有固定多个时间层，两组相隔至少 $cR$，$D$ 是它们的并。取 $d=2$、$Z_2=R^2 a_R^2\asymp X_R/R$，$T=1+\max_{r\le R}\mathcal T_r$。该页 (1)、(2) 的结论都成立，特别有

$$
 \boxed{\quad
 \int_0^x\int_0^x\mathbb E\|C_{t,u}\|_{\rm HS}^2\,du\,dt
     \le C_{t_0}T^{1-\delta},\qquad
    0\le x\le\min(1,t_0 R/X_R).
 \quad}                                                             \tag{4}
$$

$C_{t,u}$ 是[消边报告的条件交叉协方差](../winding/read.md#消边报告与压强)。下面说明原证明中需要改变的地方。

取 $\Delta<b<3/4$。用同一分块，写 $G$ 为小自由块的单分量核直和。此时不使用 $\operatorname{Tr}G^3$，改用四步卷积，$8b/3<2$ 保证二维 $\ell^{4/3}$ 估计，
$$
                     \operatorname{Tr}G^4\le C Z_2^4 .
$$
相同的估计也适用于用共同幂核放大各步后的四步对角和。局部重叠主项的比较所需 $d+1-4b>0$ 仍成立。

小盒磁化须保留离边权。沿用小盒 $\widehat G_i$，记 $w_j=(r/d_j)^b$。对盒内每个 $x$ 和 $1\le l\le4r$，有
$$
           \sum_{|j-x|\le l,\ j\in D\cap Q_r(i)} w_j\le C l^2 w_x .
$$
当 $l<d_x/2$ 时权逐点可比，反之用[时间层避开端面](torus.md#局部重叠中的主项)后 $C l^{2-b}r^b$ 的求和界。因 $2-2b>0$，按距离求和即有 $\widehat G_i w\le C r^2 a_r^2 w$。在[双层小盒的几何级数](difference.md#小盒内真实的双层磁化)中每一步都保留这个权，最后只在中心取 $w_i\asymp1$。仍得到同一磁化上界。

于是对 $\lambda\le t_0/Z_2$，取 $U=\sqrt\lambda\,s_D$、$A=\lambda G\otimes I_2$，有
$$
  B\le\tfrac12\operatorname{Tr} A^2+C_{t_0}T^{2\theta},
 \qquad \operatorname{Tr} A M\ge\operatorname{Tr} A^2 .
$$
最后估计 (2) 的 $\operatorname{Tr} A^3 M$。在同一参考块内，$M$ 的单分量项至多为 $\lambda$ 乘以二点幂核加 $C\lambda a_R^2 T^{2\theta}$，仍用较大盒固定外部。前一部分由四步卷积支付，后一部分至多 $C\lambda^4 |D| a_R^2 T^{2\theta}\|G\|^3\le C_{t_0} T^{2\theta}$。因此 (2) 给 $D_A\le C_{t_0} T^{2\theta}$。由[旋转 Fisher 估计](../pressure/rotation.md)和参考的分块性得到互信息与旋转界，独立消边压缩即给 (4)。

若 $\Delta=3/4$，此处的二维四步卷积和边界比较都处在临界指数，尚未一致控制。对三维体积观测，[原来的三次迹估计](torus.md)已经包括该端点。
