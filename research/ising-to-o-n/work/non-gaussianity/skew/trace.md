# 单枚 Laplace 磁窗的真实预测没有大值集中

**研究推导，待复核。** 三维最近邻铁磁球面，固定有限 $N\ge2$，取[偶周期磁化率端点](../../continuity/endpoint.md)的平移不变零场，先送偶周期图热力学极限。这里用[相对磁振幅](../arrival/radial.md)和真实整面条件化。无需 W 或二荷纪录。

## 结论

令 $R=2^j$，$L=-\Delta_{\rm lat}$，
$$
       m=\frac{M_j-M_{j+1}}{M_j},\qquad
       X(f)=\frac{R^2}{R^{5/2}\sqrt{M_j}}
                      \sum_x (L[f(\cdot/R)])(x) \,s_x^1 .
$$
在距原点 $O(R)$ 的一张坐标整面处作镜射 $\Theta$，记 $\mathcal P$ 为面上及背面全部真实自旋，$f$ 为正面固定紧盒中的实 $C^2$ 函数，到镜面有固定正比例的距离，二阶以内导数有共同常数界。记
$$
  U(f)=\mathbb E[X(f)\mid\mathcal P],\qquad
  Q(f,g)=\mathbb E[X(f)X(g)\mid\mathcal P]-\langle X(f)X(g)\rangle .
$$
存在固定 $\delta>0$，使得
$$
 \boxed{\quad
     \mathbb E[U(f)^2+Q(f,f)^2]\lesssim m,\qquad
     \mathbb E[|U(f)|^p+|Q(f,f)|^p]\lesssim_p m^{1+\delta}
                                            \quad (4\le p<\infty).
        \quad}                                                       \tag{1}
$$
允许将条件改为 $\mathcal P$ 的任意子信息，此时对新的 $U,Q$ 分别用条件 Jensen 即可。更具体，有非负 $B$ 及固定 $\epsilon>0$ 使
$$
           |U(f)|+|Q(f,f)|\lesssim m^\epsilon+B,\qquad
                    \|B\|_2\lesssim m^{1/2+\epsilon}.               \tag{2}
$$
费用是一根 Laplace 磁腿的真实预测误差，在 $m\to0$ 时，对只发生在小概率事件上的常数级读数，(1) 比直接使用反射平方多出一项幂次。这里没有得到 $m^{-1/2}U(f)$ 的统一四阶矩。

## 跨面配对和指数

由[振幅界 (1)、(5)](../arrival/radial.md#结论)，可取固定 $\lambda=-\log_2\rho<1/4$，使对 $0<r\le1$、$rR\ge 10$ 有
$$
 \begin{aligned}
  \frac{1}{M_j}\sum_{|x|\le CrR} G(x)
           &\lesssim R^2 r^{2-\lambda},\\
  \frac1{M_j}\sup_{|x|\ge c rR}|L^2G(x)|
           &\lesssim R^{-5}m\,r^{-5-\lambda}.
 \end{aligned}                                                       \tag{3}
$$
第一式用该页的 $A$ 的相邻比。第二式沿最大坐标方向用[两点 Laplace 的轴向界](../summable/laplacian.md#离开原点的界)及 $e_{j+\lfloor\log_2 r\rfloor-C}^2/M_j\lesssim r^{-\lambda}m$。只需 $j$ 充分大及 $rR$ 大于固定常数。以下 $r$ 取 $m$ 的小幂，由 $m\gtrsim R^{-2}$ 自动满足。

先对一个实窗 $X=X(g)$ 记 $\sigma^2=\langle X^2\rangle$。要求 $g$ 支在上述固定盒内，与镜面有原来的一半以上间隙，$g$ 及其二阶以内导数至多 $A\ge1$。有
$$
 \begin{aligned}
 \left\|\mathbb E\big[e^{zX-z^2\sigma^2/2}\mid\mathcal P\big]
             -1-z U(g)-z^2Q(g,g)/2\right\|_2
     &\lesssim m^{3/4} (A |z|)^3
                      &&(A |z|\le c m^{-1/4}),\\
       \|U(g)\|_2&\lesssim A\sqrt m,\qquad
       \|Q(g,g)\|_2\lesssim A^2\sqrt m .
 \end{aligned}                                                       \tag{4}
$$
$z$ 可以为复数。说明第二、三阶以后的比较。固定盒中任何按 $R^{-5/2}/\sqrt{M_j}$ 计的有界实窗，固定阶磁矩一致有界。特别对非负窗 $w$ 其单色生成函数在零点的对数第 $2k$ 次系数，$k\ge2$，至多
$$
                          C^{2k}m^{k/2}
$$
取绝对值。事实上其四阶亏损为 $O(m)$，用[四窗控制](../summable/average.md#两对变量的正性)及 $d_j/M_j^2\lesssim m$。沿 $w$ 的根展开将第 $2k$ 次系数的模写成根参数的 $k$ 次和除以 $k$，至多为二次和的 $k/2$ 次幂。固定阶可从有限图传极限，指数亦在紧集收敛。对一枚实带号窗，以正、负部分为基，把二者前面的两个系数限制在 $[0,1]$，再以多项式系数界延至复单位盘，代价仍是 $C^{2k}$。例如在每个变量上用 Chebyshev 展开，基多项式在任一固定复盘上的模至多为固定常数的次数次幂。对有限张窗和它们的镜像同理。

因此对
$$
          \left\langle e^{zX-z^2\sigma^2/2}
                        e^{w\,\Theta X-w^2\sigma^2/2}\right\rangle
$$
的对数，除二次系数 $\langle X\Theta X\rangle=O(m A^2)$ 外，高次系数均受上界额外乘 $A^{2k}$ 支配。二次项由 (3) 移动两枚 $L$ 得到。故在 $|z|,|w|\le c_0 m^{-1/4}/A$ 的复双盘上生成函数有绝对常数界。由[整层条件独立](../../ising-ii/plane.md#整层-markov-性)，$[z^k w^k]$ 系数正是单侧指数中 $[z^k]$ 系数在 $\mathcal P$ 上投影后的二阶范数平方。Cauchy 估计和几何级数求和即证 (4)。

## 远片二次项

在单位坐标中作网格间距 $r$ 的光滑分割，将 $f=\sum_{i=1}^n f_i$，$n\lesssim r^{-3}$。每片支在以其网格点为心、半径 $C_0 r$ 的小盒内，有界重叠，$f_i$ 的 $k\le2$ 阶导数 $O(r^{-k})$。写 $X_i=X(f_i)$，$Q_{il}=Q(f_i,f_l)$，$C_{il}=\langle X_i X_l\rangle$。称网格距离不超过 $100(C_0+1)r$ 为近片，其余为远片。本文允许在不同式子中使用不同的正绝对指数 $C_1$。对远片有
$$
                   \|Q_{il}\|_2\lesssim m^{5/8}r^{-C_1}.             \tag{5}
$$

反射平方是 $X_i,X_l,\Theta X_i,\Theta X_l$ 的四阶累积量加两份跨面二点积。后者至多 $O(m^2 r^{-C_1})$。四个小盒中有一处可用坐标或面对角镜面隔开，间隙至少 $c rR$。若法坐标差足够大，则取离原面较远的一枚，直接沿法向隔开。若某一切向坐标差足够大，则用原法向加或减该切向，使较深的一枚在新方向上同时占优。两枚原像与两枚镜像间仍有原定间隙，镜面可取格点允许的最近位置。

对这枚外露标签作[四星估计](../arrival/tangent.md#四枚带星插入)。具体地，单枚反射平方至多 $C m r^{-C_1}$，由 (3) 即可。另一侧将三枚相乘并减去三个内部二点乘余下一枚的项。其反射平方中仅剩三对跨面二点、一枚跨面二点与四阶累积量的积，以及六阶累积量，依次至多为 $C r^{-C_1}$ 乘 $m^3,m^2,m^{3/2}$，使用 (3) 和上节对数系数界。故四阶累积量至多 $C m^{5/4}r^{-C_1}$。开方得 (5)。

## 负二次场给出迹的上界

协方差矩阵的算子范数满足
$$
                    \|C\|_{\rm op}\lesssim r^{1-\lambda}.
$$
确实近片的每项由 (3) 的格球总量至多 $C' r^{1-\lambda}$。远片用两枚差分移到二点，每一项至多 $C' r^6 d^{-5-\lambda}$，$d$ 为网格点的实际距离。按以 $r$ 为起点的二进壳，每行绝对和仍为 $O(r^{1-\lambda})$。

令 $h=C_2 r^{1-\lambda}$，取 $C_2$ 充分大使 $0\preceq C\preceq hI/2$，取独立于真实自旋的 $n$ 维高斯 $u\sim N(0,h^{-1}I)$。有逐样本的非负性
$$
     \mathbb E_u \exp\big(\mathrm i u\cdot X+u^{\mathsf T}Cu/2\big)
           = \det(I-C/h)^{-1/2}
                 \exp[-X^{\mathsf T}(hI-C)^{-1}X/2] \ \ge 0,
$$
这里 $X$ 表各分片变量的列。给定 $\mathcal P$，用 (4) 在该式左端按 $u$ 积分。常数和二次项给 $1-\operatorname{tr}Q/(2h)$，奇次项消失。因此有
$$
         \operatorname{tr}Q\le 2h+B_1,\qquad
             \|B_1\|_2\lesssim m^{3/4}r^{-C_1}.                    \tag{6}
$$
详述尾项。在 $|u|\le r^{-4}$ 时用 $g=\sum_i u_i f_i$，$A\lesssim r^{-6}$，只要 $r=m^a$ 中固定 $a>0$ 足够小，(4) 在 $z=\mathrm i$ 适用。域外指数模至多为 $e^{h|u|^2/4}$，故积分至多 $4^{n/2}e^{-hr^{-8}/8}$。一、二次项由 (4) 在 $L^2$ 中至多多项式增长，所付尾项仍比 $m$ 的任意固定幂小。这里取 $m$ 充分小，其余情形可直接以固定高矩估计。

## 拼回整窗

对任意 $g=f_i\pm f_l$ 或 $f_i$，应用 (4) 的两种实参数 $z=\pm r^{-3}$，条件指数均非负，故
$$
        Q(g,g)\ge -2r^6-B_g,\qquad
                   \|B_g\|_2\lesssim m^{3/4}r^{-C_1}.
$$
由差窗式 $2Q_{il}\le Q_{ii}+Q_{ll}+2r^6+B_{f_i-f_l}$。每片只有有界多枚近片，且对角负部的总和至多 $O(r^3)$ 加同类型误差。对近片应用此式，对远片直接用 (5)。计入片数只需进一步放大 $C_1$。结合 (6) 得
$$
                     Q(f,f)\le C_3 r^{1-\lambda}+B_2,
               \qquad \|B_2\|_2\lesssim m^{5/8}r^{-C_1}.
$$
下界用 $g=f$ 的相同实参数即可。最后再在 (4) 取 $g=f$，两种实参数 $z=\pm r^{-(1-\lambda)/2}$。条件指数非负给
$$
   |U(f)|+|Q(f,f)|
            \lesssim r^{(1-\lambda)/2}+B_3,\qquad
                          \|B_3\|_2\lesssim m^{5/8}r^{-C_1}.
$$
因此取 $a$ 充分小，令 $r=m^a$，即得 (2)。

对 $T=|U(f)|+|Q(f,f)|$，(4) 给 $\mathbb E T^2\lesssim m$，全部固定高矩由无条件磁窗矩和条件 Jensen 有界。在 $T\le C_4m^\epsilon$ 上，$\mathbb E[T^p\mathbf1]\lesssim_p m^{1+2\epsilon}$；在补集上取 $C_4$ 充分大，则 $T\lesssim B$，先以 (2) 控制二阶，再与足够高的固定矩插值即得 $O_p(m^{1+\epsilon})$。这就证明 (1)。
