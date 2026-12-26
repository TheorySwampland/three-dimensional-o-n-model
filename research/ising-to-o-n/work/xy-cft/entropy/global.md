# 全空间真实白报告的高频指数有严格增益

**研究推导，待复核。** 三维零场自由 XY 在 $\beta_\chi$ 的磁场满足 W。记实分量二点为 $G(x)=|x|^{-q}$，$1<q=2\Delta<3/2$。以下只用[三维体积熵](../concentration/dyadic.md)、[弱消矩表的同协方差比较](polymer.md)和[终端预测的投回](beam.md#终端强度的预测)。不加柱曲率或单盒恢复。

## 结论

读全空间的实际报告 $Y=\Phi+W_0$，$W_0$ 为独立标准双色白噪声。以 $M$ 表给定完整报告或任意私有降级后的预测，$m=M\Phi$。有只依赖该场的 $\epsilon>0$，使任意位置 $x,y$ 满足
$$
         \boxed{\qquad
           \|m(x)-m(y)\|_2
                 \le C |x-y|^{3/4-\Delta+\epsilon}.
                \qquad}                                            \tag{1}
$$
指数严格超过[后验多份抽样](../concentration/reconstruct.md)直接给出的指数。这里每个位置的范数在实际报告下计算，因而没有体积费用。由同文四阶界插值，每个 $2\le p<4$ 在 $p$ 阶上也有某个正增益。这里不对四阶宣称同样增益。

## 一张辅助表

固定 $K=8$。在半径 $h\le1$ 的尺度上取 $n$ 个中心，在任一半径 $h$ 的球中至多固定个。令
$$
      A_i=h^\Delta\prod_{j=1}^K(T_{h v_{ij}e}-1)
                 \Phi^{a_i}(\psi_{i,h}),\qquad |v_{ij}|\le C_0 ,
$$
$e$ 为共同坐标方向，$\psi_{i,h}(x)=h^{-3}\psi_i((x-x_i)/h)$，各 $\psi_i$ 在固定球内有固定幅度上界。给独立的标准高斯 $N$，辅助表为 $Z_t=\sqrt t A+N$。设 $C_A=E AA^{\mathsf T}$。有统一的 $c_0>0$ 使
$$
 \begin{aligned}
       \|C_A\|_{\rm op}&\le C,\\
       D_{\rm KL}\big(\mathcal L(Z_t)\Vert
                      \mathcal N(0,I+t C_A)\big)
                  &\le C n t^{2+c_0},\qquad 0<t\le1 .               \tag{2}
 \end{aligned}
$$

首先伸缩至 $h=1$。用一枚窗的 $K$ 个差作用在 $G$ 上，另窗展开，单位距离以内按绝对值积分，得
$|(C_A)_{il}|\le C(1+|x_i-x_l|)^{-q-K}$，其中中心也已伸缩。行和给第一式。将窗沿 $e$ 切片，每片的面窗磁读数有一致次高斯尾。按[有限差截裁](film.md#截裁和有限差)取截裁值 $t^{-\eta}$，$0<\eta$ 充分小，先截裁再取差。这是[有界消矩表 (1)](polymer.md#表和结论)中的 $L\le C t^{-\eta}$。所得熵上界 $C t^{-B\eta} n t^{2+c}$ 可保留正幂。该截裁证明中的实际报告熵和同协方差高斯熵的变化各至多 $C n t e^{-c' t^{-2\eta}}$。于是 (2) 成立。所用 $c_0$ 可固定小于一。

## 已有资料和附加表的高斯比较

设已有任意有限高斯报告表 $Y_*$，所有新噪声独立于已有噪声。以 $\mathcal E(Y_*,Z_t)$ 表两表联合报告对同协方差高斯的相对熵。记
$$
       F(Y_*)=D_{\rm KL}(\mathcal L(Y_*)\Vert\text{同维标准高斯}),
$$
$Y_*^{(u)}$ 表把其信号乘 $\sqrt u$，噪声不动。对 $0<\alpha\le1/2$、$0<t\le1/2$，有
$$
    \boxed{\quad
        \mathcal E(Y_*,Z_t)
           \le \alpha F(Y_*^{(1/\alpha)})
                             + C n(\alpha t^2+t^{2+c_0}).
          \quad}                                                    \tag{3}
$$
确实由[精度凸性](../isolation/volume.md#单位体积的信息)，
$$
        F(Y_*,Z_t)\le \alpha F(Y_*^{(1/\alpha)})
                         +(1-\alpha)F(Z_{t/(1-\alpha)}).
$$
左边减去两表联合高斯对纯噪声的熵，恰是 $\mathcal E(Y_*,Z_t)$。所减去的熵至少为只给辅助表高斯时的
$$
                J(t)=\tfrac12\operatorname{Tr}
                          (t C_A-\log(I+t C_A)).
$$
由 (2) 的算子界，$J'(t)\le C n t$。所以
$(1-\alpha)J(t/(1-\alpha))-J(t)\le C n\alpha t^2$。另一部分用 (2) 第二式，得到 (3)。这里所减掉的高斯熵不能省去，否则 (3) 中的 $\alpha t^2$ 要换成 $t^2$。

令 $P_* A=E[A\mid Y_*]$，$L_* A$ 为用相同读数的最佳线性预测。则
$$
       \boxed{\quad
         E\|P_* A-L_* A\|^2
                         \le C t^{-1}\mathcal E(Y_*,Z_t).
            \quad}                                                  \tag{4}
$$
以 $U_s=s A+W_s$ 在 $0\le s\le t$ 增读，其中 $W_s$ 是独立的标准布朗运动。$P_s$ 为在已有 $Y_*$ 后再给这些读数的预测，$L_s$ 为用同协方差高斯公式的线性预测。由[真实与高斯预测之差](../ports/matched.md#真实预测和高斯预测的差)，
$$
              \mathcal E(Y_*,Z_t)-\mathcal E(Y_*)
                      =\tfrac12\int_0^t E\|(P_s-L_s)A\|^2 ds .
$$
这里只用有限个次高斯信号，可先截断后由高斯卷积或条件鞅取极限。令 $C_*=E[(A-L_* A)(A-L_* A)^{\mathsf T}]$。高斯参考中的新增预测为
$$
            L_s A=L_* A+C_*(I+s C_*)^{-1}(U_s-s L_* A).
$$
投回原表，得到
$$
                P_*(P_s-L_s)A=(I+s C_*)^{-1}(P_*-L_*) A .
$$
因 $0\le C_*\le C_A$，右端矩阵的最小特征值有固定正下界。积分得 (4)。这一步只需新增表的协方差有界，允许已有表的信号和辅助表共用同一份原场。

## 三个费用

取 $L\ge1$，$Y_*$ 为边长 $L$ 的立方体内完整白报告的任意有限正交投影。取 $n\asymp L^3 h^{-3}$。由[体积熵 (1)](../concentration/dyadic.md#结论)，
$$
                \alpha F(Y_*^{(1/\alpha)})
                         \le C L^3 \alpha^{-\rho},
                       \qquad \rho=q/(3-q)<1 .
$$
而每枚 $L_* A_i$ 的平方均值至多 $C h^{3-q}$。确实已有报告协方差至少为一，故只需上盖 $A_i$ 与全部可测磁窗交叉项的平方和。由 Bessel，这个和至多
$$
            h^{-q}\int_{\mathbb R^3}
                   C(1+|x-x_i|/h)^{-2q-2K}\,dx .
$$
这是 (2) 所用的同一个确定核差。合并 (3)、(4) 得
$$
 \frac1n\sum_i E|P_* A_i|^2
        \le C\left(h^{3-q}
                +h^3\alpha^{-\rho}/t+\alpha t+t^{1+c_0}\right).
                                                                    \tag{5}
$$
取
$$
       a=\frac{3}{2+c_0(1+\rho)},\qquad
            t=h^a,\qquad \alpha=h^{a c_0}.
$$
只须考虑充分小的 $h$。后三个幂相同，等于
$$
          \xi=\frac{3(1+c_0)}{2+c_0(1+\rho)},\qquad
                       \frac32<\xi<3-q .
$$
故 (5) 至多为 $C h^\xi$。两处严格性都用到 $q<3/2$。

## 取单根预测

固定一枚 $A$ 和任意有界域内的完整报告。选 $L$ 足够大，把报告和这枚窗一起平移，使窗心遍历长 $L/2$ 立方体内的 $h$ 方格。整批报告都可由一个边长 $L$ 的立方体内的完整报告生成。对这张表先穷尽 (5) 中的有限投影，每处预测二阶范数都上盖原目标。故
$$
                        \|M A\|_2\le C h^{\xi/2}
$$
对全空间报告也成立，用有界域穷尽和鞅收敛即可。再作任意私有降级只会减小该范数。

使用[逐点重构](../concentration/reconstruct.md#只用同一轴上的差分)的 $N=3K+1$，逐档保留同一轴上的 $K$ 个位移差，其余有界位移按总变差积分。用上述界并恢复磁窗的 $h^{-\Delta}$，得
$$
      \|M H_h(x)\|_2 + h\|M\nabla H_h(x)\|_2
                     \le C h^{\xi/2-\Delta},
       \qquad H_h=(\chi_h-\chi_{2h})*\Phi^a .
$$
低频用先验二阶界，按位移大小分段求和，得到 (1)，可取 $\epsilon=(\xi-3/2)/2$。这仍未达到[一侧报告边缘](swell.md)允许的全部 $r<3/2-q$。
