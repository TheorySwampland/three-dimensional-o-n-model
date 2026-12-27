# 发散平方迹下的后验重叠白噪声

**研究推导，待复核。** [多份真实后验的配分](matrix.md)中，若两条磁边的迹发散，逐点重叠另有一个白噪声单位。给定任意有界总精度的记录后，先减去高斯回归均值再相乘，则这项极限不需 W。它也与每个有界个数的有界范数磁读数解耦。在 W 下可改为先相乘，只扣高斯预测的二次项。

## 结论

用[矩阵耦合](matrix.md#结论)的三维零场最近邻模型、固定有限 $N\ge3$、偶周期磁化率端点的指定热力学极限及 $3/2<\rho<2$ 宽二荷纪录。$D$ 为有界长方体，位置 $x\in RD\cap\mathbb Z^3$，$U_x=\sqrt{2/(R^3g_R)}s_x$，$A=\mathbb E UU^{\mathsf T}$。令
$$
       v_R=R^{-3}\sum_{|z|_\infty\le R}
                              [G(0,z)/g_R]^2 .
$$
本页假设 $v_R\to\infty$。按引文取总精度至多 $T I$ 的自适应报告，允许预给有固定正空带的真面。仍用 $\mathcal F$ 表全部资料，$m,H$ 表匹配高斯的后验均值和协方差，$h$ 份独立真实后验样本记为 $U_i$，$X_i=U_i-m$。

对 $1\le i<j\le h$，定义矩阵值分布
$$
           \mathcal W_{ij,R}
          =v_R^{-1/2}\sum_{x\in RD} X_{i,x} X_{j,x}^{\mathsf T}
                                                     \delta_{x/R}.
$$
给定 $\mathcal F$ 后，这些分布联合趋于 $D$ 上相互独立的标准实白噪声，各个矩阵元也彼此独立。具体地，取任意有限份 Lipschitz 矩阵测试 $F_{ij}$，令
$$
       V_R=\sum_{i<j}\langle F_{ij},\mathcal W_{ij,R}\rangle,\qquad
       \sigma^2=\sum_{i<j}\int_D\sum_{a,c} F_{ij}(x)_{ac}^2\,dx .
$$
这里测试用逐项相乘求和，复数取双线性。允许在记录上再选确定个数的磁读数，合并写成 $B=\sum_i w_i^{\mathsf T}X_i$。对任意给定有限 $p\ge1$，$\max_i\|w_i\|_2$ 充分小时，对固定紧集上的复数 $z$ 有
$$
 \boxed{\quad
     \left\|
       \mathbb E_P[e^{B+zV_R}\mid\mathcal F]
          -e^{z^2\sigma^2/2}\mathbb E_P[e^B\mid\mathcal F]
                           \right\|_{L^p(P)}
                     \lesssim v_R^{-1/2}.
      \quad}                                                       \tag{1}
$$
可以对 $z$ 及各个 $w_i$ 的有界方向取固定阶导数。特别地，任意固定次数的条件联合矩都有相同的解耦，单位方向在取导后不需要小。

若另有 W，可改用以下读数，仍有各固定次数条件矩的同一极限，此处只声称收敛，
$$
      \widetilde V_R=
      v_R^{-1/2}\sum_{i<j}
             \left[U_i^{\mathsf T}P_{ij} U_j
                      -\operatorname{tr}(P_{ij}(A-H))\right],
      \qquad (P_{ij}u)_x=F_{ij}(x/R)u_x.                           \tag{2}
$$
输出的白噪声收敛可在任意包含 $\overline D$ 的大环面 $H^{-s}$ 空间中读取，$s>3/2$，意为条件概率律按弱拓扑依概率收敛。

## 只有两步的圈

对两个 Lipschitz 测试 $F,L$，对应逐点矩阵 $P_F,P_L$，直接求和得
$$
       \operatorname{tr}(A P_F A P_L^{\mathsf T})
                =v_R\int_D\sum_{a,c} F_{ac}(x)L_{ac}(x)\,dx+O(1).
                                                                    \tag{3}
$$
确实在一条位移 $z$ 上把两端移到同一点，且把求和首点的盒界恢复，误差体积至多 $C(1+|z|)/R$。乘归一二点平方后按位移壳求和有界，因为在定标距离 $a$ 的壳只付 $C a^{4-2\rho}$。截断半径与盒径相差的固定倍数壳只付常数。剩下的单点 Riemann 和误差也有界，因 $v_R\lesssim R^{2\rho-3}$。由 (3) 可见这里的发散恰与 $\operatorname{tr} A^2\to\infty$ 等价。

由[条件协方差的差](weighted.md#自适应中心的代价)，$H-A$ 的 Schatten $3/2$ 范数有界，而 $A,H$ 的三范数有界。故 (3) 两处的 $A$ 可同时换成 $H$，仍只付 $O(1)$。对参考后验，置 $\Sigma=H^{\oplus h}$，$\mathcal P$ 为以各个 $P_{ij}$ 作上三角块的对称阵，对角块零。高斯配分的对数在 $a=z/\sqrt{v_R}$ 处为
$$
  -\tfrac12\log\det(I-a\Sigma\mathcal P)
       +\tfrac12 w^{\mathsf T}(I-a\Sigma\mathcal P)^{-1}\Sigma w
       =\tfrac{z^2}2\sigma^2+\tfrac12 w^{\mathsf T}\Sigma w
                                      +O(v_R^{-1/2}).
$$
其中三步以上的迹由三范数支付，$w$ 为各份 $w_i$ 的拼接。对复测试，将其实部虚部分别作独立参数。也可以先取实线性组合再极化。以下给出同时用多个矩阵的细节。

[矩阵耦合 (1)](matrix.md#结论)允许把每个 $t_{ij}P_{ij}$ 换成任意固定多项之和，只需把小常数缩小固定倍。确实在该文 (5) 中的交叉项
$$
               P A L^{\mathsf T} + L A P^{\mathsf T}
$$
通过 $P+L,P-L$ 的平方极化即可，行列绝对和仍有固定上界。因而真实配分除以参考配分的比值是 $a$ 的解析函数，在一个固定圆盘上有统一的 $L^p(P)$ 界。由 Cauchy，从 $a=0$ 移至 $z/\sqrt{v_R}$，该比值的改变量在 $L^p$ 至多 $C v_R^{-1/2}$。在 $a=0$ 没有要求这份比值趋于一。代入上面的高斯式即给出 (1)，取小圆周也得到导数结论。

## 从中心积回到真积

给出 (2) 的证明。对任一预定的有界算子 $L$，不需要它是逐点乘法，有
$$
       \|m^{\mathsf T} L m-\operatorname{tr}(L(A-H))\|_{L^p(P)}
                          \le C_{p,T,b}\|L\|_{\rm op}.              \tag{4}
$$
先在参考模型补足精度至 $TI$，记最后的均值、协方差为 $m_T,H_T$。$H_T$ 确定。由条件二阶矩的塔式公式，左侧的记录函数是
$m_T^{\mathsf T} L m_T-\operatorname{tr}(L(A-H_T))$ 在参考下给定原资料的条件期望。给定预先真面时，$m_T=m_0+\xi$，其中 $m_0$ 为真面预测，$\xi$ 是协方差为 $C-H_T$ 的中心高斯。这里 $C=A-B_0$，$B_0$ 为真面预测协方差。没有预给真面时取 $m_0=B_0=0$。因 $0\preceq C-H_T\preceq TC^2$，它的二范数一致有界。高斯二次中心矩和交叉项均有固定阶界，$\|m_0\|^2$ 还有[指数矩](renyi.md#逆矩与真面预测)，$\operatorname{tr} B_0$ 有界。故 (4) 在参考下成立，再按[匹配似然幂](renyi.md#结论)传到真实记录律。

由 (4) 取 $L=I$，$\|m\|/\sqrt{v_R}$ 在所有固定阶范数有界。对于混合项，逐个实部虚部处理，先取预定实矩阵 $L=P_{ij}$ 或其转置。由 $H\preceq A$，
$$
            \|m^{\mathsf T}L H L^{\mathsf T}m\|_{L^p(P)}
                        \lesssim_{p,T,b}\|L\|_{\rm op}^2 .
$$
用 (4) 于 $L A L^{\mathsf T}$ 即可，迹项由三范数和 $3/2$ 范数支付。假设 W 后，[条件 Wick 矩列 (2)](weighted.md#结论)在不加权时给出
$$
            \left\|\left\|\mathbb E_P[XX^{\mathsf T}\mid\mathcal F]
                                     -H\right\|_{\rm HS}\right\|_{L^p(P)}
                                        \longrightarrow0 .
$$
结合以上两式和 Hölder，$\mathbb E_P[|m^{\mathsf T}L X|^2\mid\mathcal F]/v_R$ 在任意固定阶范数趋零。更高偶数次的有界性来自 (1) 中只对线性场取导或直接用条件 Wick 矩列，将 $L^{\mathsf T}m$ 除以其范数即可。故归一混合项在所有固定阶范数趋零。展开 $\widetilde V_R$ 并用 (4) 得到所称条件矩比较。

## 分布收敛

(1) 在 $B=0$ 给所有有限维测试的条件特征函数收敛。对大环面上任一个 Fourier 测试，还有不依赖频率的二阶矩界。确实有界测试代替 Lipschitz 测试时，仍有 $|\operatorname{tr}(A P_F A P_F^*)|\le C v_R\|F\|_\infty^2$，对小耦合的行列式和解析比值使用相同估计即可。这里 $*$ 是复共轭转置。真积版本也有此界，按 (4) 及混合项估计。于是无条件的 $H^{-s'}$ 二次矩一致有界，$3/2<s'<s$。投影至固定有限个 Fourier 模后，余项在 $H^{-s}$ 的均方范数一致趋零。条件期望收缩及 Markov 使这项误差依概率趋零，在每个有限投影上则由特征函数和二阶矩控制取条件弱极限。得到全部结论。
