# 半条横轴上逐段位移的恢复代价

**条件定理，研究推导待复核。** 取三维零场自由 XY 在 $\beta_\chi$ 的[非零全格距磁极限 W](../normalization.md)，另假设[二进压强前缀均值有界](../entropy/mean.md)。本页不要求[一次项的算子核心](../modulus/sum.md)或反向曲率界。

## 两整楔的读数

取 $\mathcal M=M(W)$，$W=\{u>0,v<0\}$。记 $p=P_v,\ H=P_u,\ D_a=e^{ia(p-H)}$，$a>0$，于是 $D_a$ 向负 $x$ 轴平移 $a$。在[光面测度](../action/moment.md)上令
$$
      U_g=e^{-iP_g},\qquad \alpha_g=\operatorname{Ad}U_g,
      \qquad P_g=\int g(y)\,d\mu(y).
$$
连续有界非负 $g$ 给 $\alpha_g(\mathcal M)\subset\mathcal M$。对两个抽象因子 $\mathcal M,\mathcal M'$ 的代数张量积，定义
$$
 \pi_g(X\otimes Y)=\alpha_g(X)D_a Y D_a^*,\qquad
 \omega_g(A)=\langle\Omega,\pi_g(A)\Omega\rangle .
$$
因两个算子代数对易，有星表示。可直接在最大 $C^*$ 张量积上使用，无须两整楔之间的空间张量积表示。

取任意非负连续紧支 $f$ 和 $l>0$。令
$$
          g(y)=\sum_{j\ge1} f(y+jl),\qquad
          \bar\omega_{g,f}
            =\int_1^\infty\omega_{g+s f}\,\frac{ds}{s^2}.
$$
$g$ 有界但不必紧支。前面各段可以互相覆盖。对任意效果 $0\le A\le1$ 有二值相对熵界
$$
 \boxed{\qquad
       D_{\rm bin}\big(\omega_g(A)\Vert\bar\omega_{g,f}(A)\big)
                       \le C\,l/a .\qquad}                          \tag{1}
$$
其中 $D_{\rm bin}(p\Vert q)=p\log(p/q)+(1-p)\log((1-p)/(1-q))$，常数与 $f$ 的高度、宽度和 $A$ 无关。只需在有限张量多项式的连续函数上验证，如取
$A=\chi(T^*T)$，其中 $0\le\chi\le1$ 连续。因而同一结论也适用于更小的空间张量范数能直接控制的此类效果。两整楔之间没有给出整体互信息有限的结论。

## 一边截成有限方窗

左楔 $W'_a=D_a W'$ 的任一紧内区 $O$ 可取在[方窗实现](../action/unit.md#真时间与局域性)的 $O_\square(D)$ 内，$D$ 为 $x<-a/2$ 中一块轴向方形。若 $L$ 为其边长，$\mathcal B=M(O)$，在空间张量积 $\mathcal M\bar\otimes\mathcal B$ 上有正规真空联合态 $\rho$，且
$$
          S(\rho\Vert\omega_{\mathcal M}\otimes\omega_{\mathcal B})
                     \le C(1+L/a).                                  \tag{2}
$$

为说明正规性，先从二进压强均值取一条[局域能量核性](../equality/phase.md#局部向量的有效维数)所需的带权压强有界列。确实对任意 $\alpha>0$，$\sum_{j=2}^N 2^{-\alpha(N-j)}\Pi_{2^j}$ 在 $N$ 上仍有有界前缀均值。取其有界的无穷列，W 给同一个真磁网。$O$ 与整楔在一段实时间内对易，所以[正规张量表示](../equality/phase.md#只要求实时间有一个空档)适用。这里的物理时间平移由 $p+H$ 生成。

为得 (2) 的线性上界，按[长边估计](../modular/density.md#方环给出的长边上盖)另取一列格距，原格方窗与整外部互信息至多 $C(1+L/a)$。对此次上界只须把真空及两边缘乘积在任意固定有限张量多项式及其二次式上传给原格。楔侧先取任意大固定有界内区，两侧在相应格点因子中作有界强星实现，即得各多项式的收敛。沿用[相对熵二次式 (3)](../action/information.md#相对熵二次式)，格点的 $Q_u$ 下极限不小于真磁 $Q_u$，因为每个固定 $u$ 皆可先取这些多项式的上确界。对强星稠密性，用内区穷竭及 Kaplansky 稠密，正规性保证这些测试足够。取非负积分的下极限得 (2)。此处使用量子联合态，单靠二值记录的信息比较尚不够。

## 一步的恢复通道

记 $\theta=\alpha_f\otimes{\rm id}$ 为 $\mathcal M\bar\otimes\mathcal B$ 的保幺正规同态。它保持忠实乘积参考态 $\sigma=\omega_{\mathcal M}\otimes\omega_{\mathcal B}$，忠实性由真空分离性得到。对任意正规态 $\eta$ 且 $S(\eta\Vert\sigma)<\infty$，有
$$
 \begin{aligned}
 &S(\eta\Vert\sigma)-S(\eta\circ\theta\Vert\sigma)\\
 &\hspace{1em}\ge
 D_{\rm bin}\left(
          \eta(A)\,\Big\Vert\,
            \int_1^\infty \eta\big((\alpha_{sf}\otimes{\rm id})(A)\big)
                               \frac{ds}{s^2}\right).
                                                                    \tag{3}
 \end{aligned}
$$
这里用 [Hollands 的定理 1 及式 (98)、(100)、(105)–(106)](https://arxiv.org/pdf/2102.07479#page=18)。说明其恢复通道在本情形的取值。右楔一侧的 $\alpha_f$ 在标准向量上由酉 $U_f$ 实现。故其 KMS 伴随在真空向量上的实现为 $J_W U_f^* J_W=U_f$，见[半侧模公式](../action/horizon.md#取交与取并)。也即把 $\alpha_f$ 自身代入上述 (100) 在 $t=0$ 的等式即可。另一因子取恒等。以参考模群把伴随共轭后，$U_f$ 变成 $U_{e^{2\pi t} f}$，由[切口的模缩放](../action/horizon.md#结论)得到。再与原通道合成得到 $s=1+e^{2\pi t}$，积分密度 $\pi/(\cosh(2\pi t)+1)$ 变成 $s^{-2}\,ds$。测量相对熵支配任何二值效果的相对熵，可先取效果所生成的交换代数再作经典随机化。于是有 (3)。

## 沿横向求和

先设 (1) 的 $A$ 只由有限多项式及连续函数取得，第二槽的每个算子共轭 $D_a$ 后都在一个这样的 $O$ 内。用横移 $jl$ 复制这份试验，$j=1,\ldots,k$。左侧所有算子可在同一方形中实现，边长至多 $L+kl$，用负 $x$ 方向补足深度。因此可在 (2) 用同一份 $\rho,\sigma$。各个横移试验不需要彼此对易，连第二槽也如此。

从 $\eta=\rho$ 开始，第 $j$ 步用 $f_j(y)=f(y-jl)$，然后将 $\eta$ 换作 $\eta\circ(\alpha_{f_j}\otimes{\rm id})$。对第 $j$ 份横移效果用 (3)，各步左端求和至多 $C(1+(L+kl)/a)$。在右端把坐标移回原处，前 $j-1$ 步的总剖面是
$$
                    g_j(y)=\sum_{m=1}^{j-1} f(y+ml).
$$
所以相应的概率恰为 $\omega_{g_j}(A)$ 和 $\bar\omega_{g_j,f}(A)$。两边同除 $k$，令 $k\to\infty$。由 $g_j$ 一致有界、逐点趋于 $g$，$U_{g_j}$ 强收敛，概率收敛。二值相对熵的下半连续性及 Cesàro 平均给 (1)。

最后把左楔的每个算子用其有界内区上的算子作一致有界强星逼近。对每个固定剖面，两侧多项式在对应表示上强星收敛，连续函数也强收敛。支配收敛处理 $s$ 平均，再取下半连续极限。这说明多项式的连续效果都可使用，并不要求逼近所需内区大小有先验上界。最大 $C^*$ 张量积上的一般效果可先按范数逼近平方根，再平方及截在 $[0,1]$。
