# 两种星形探针与有号读数

**研究推导，待复核。** 用[常数定标](unit.md)的 W 及所列上游。格点为 $\mathbb Z^3$，全格自由态。记
$$
    A_D=\operatorname{diag}(1,-1,0),\qquad
    A_F=(e_1e_2^t+e_2e_1^t)/2,\qquad
    d_D=e_1,\quad d_F=e_1+e_2.
$$
以下双镜各自固定第三轴。$D$ 型用 $x_1=x_2$ 和 $x_1=-x_2$，$F$ 型用 $x_1=0$ 和 $x_2=0$。对中心在第三轴的四点轨道，以 $++$ 标记正腔代表 $x$，一个符号反号表示关于相应镜面作反射，取
$$
    (A,B,C,D)(x)=\tfrac14
        \sum_{\sigma,\tau=\pm1}(1,\sigma,\tau,\sigma\tau)s_{x_{\sigma\tau}} .
$$
下文 $D(x)$ 取双奇字符本身。与[Ising III 的约定](../ising-iii/transfer.md#双镜正项法的精确障碍)相差一个负号。对每种几何，取两族同向的探针
$$
       S_k=s_0\cdot D(kd),\qquad
       Y_k=A(kd)\cdot D(kd)
          =\tfrac18(s_{++}\cdot s_{--}-s_{+-}\cdot s_{-+}),
          \qquad k\ge1 .
$$
$d=d_D$ 或 $d_F$。$A\cdot D=-B\cdot C$，只用四个自旋等长。

## 最近邻的精确关系

以 $L_X$ 记对应极化的有号常数，故 $n^3 X$ 给 $-L_X T(A_\tau)$。等式
$$
 \boxed{\quad J=2S_1^{D},\qquad L_{F_{12}}=2L_{S_1^{F}},\qquad
                       L_{Y_k}=\tfrac14 L_{S_{2k}} .\quad}           \tag{1}
$$
第一项逐个样本成立，后两项在[平移不变的投影](../xy-cft/stress/dual.md#共同平移没有应力系数)上成立。具体地，面元 $D_{12}(0)$ 的两条对角线可各自平移成从零出发的点积，位移为 $e_1+e_2,e_1-e_2$。四个面元平均保持此差。$S_1^F$ 恰取两位移及反向的带号和除以四，给这个差的一半。$Y_k$ 的两条对角线在平移后同理，位移长度多一个因子二，分母改为八。

星形探针确实只用相应立方型。面元型的三份 $S_k^F$ 在坐标反号下按指标乘积变换，坐标置换互换三份。对角型的 $2 S_k^D$ 是两轴对称键之差，三个轴的差有同一条线性关系。$Y_k$ 的两种情形完全相同，因反射及轴交换只置换两端。

## 同一条测量轴

令 $a_\tau=A_\tau:A_\tau$，即 $a_D=2,\ a_F=1/2$，取 $X=S_1$。对任意固定 $k$，
$$
 \begin{aligned}
 n^6 E[X(0)Y_k(n e_3)]&\longrightarrow a_\tau C_T L_X L_{Y_k},\\
 n^6 E[Y_k(0)Y_k(n e_3)]&\longrightarrow a_\tau C_T L_{Y_k}^2 .
 \end{aligned}                                                       \tag{2}
$$
这是[常数定标 (1)](unit.md)的两槽分离核，第三轴反演保持极化。由[远处逐分量读数 (1)](../xy-cft/stress/sign.md)及 (1)，每个充分大而固定的 $k$ 都有 $L_{Y_k}>0$。选定任一这样的 $k$，则
$$
 \boxed{\qquad
 L_X>0\quad\Longleftrightarrow\quad
     \limsup_{n\to\infty}
       \frac{E[X(0)Y_k(n e_3)]}{E[Y_k(0)Y_k(n e_3)]}>0.
       \qquad}                                                       \tag{3}
$$
右端比值实际趋于 $L_X/L_{Y_k}$。分母由[平面反射严格正](../ising-iii/transfer.md#平面自相关严格正)也逐个为正。这里仅要求一枚固定探针和一列无界轴距。两端自相关的正性本身未给 (3)。

还可只检验符号和一个衰减率。对[严格余幂](../xy-cft/stress/ratio.md)给出的 $\eta>0$，若
$$
             \limsup_{n\to\infty} n^{6+\eta}
                            E[X(0)Y_k(n e_3)]=+\infty ,               \tag{4}
$$
则 $L_X>0$。确实 $L_X<0$ 时 (2) 直接排除 (4)。$L_X=0$ 时，$m_r(X)=O(r^{-3-\eta})$，而 $m_r(Y_k)=O_k(r^{-3})$。取 $r=\lfloor n/16\rfloor$，按[分离两盒](../xy-cft/stress/fixed.md#用一阶预测控制全分离核)先预测再切盒，(4) 的表达式有界。反向仍由 (2) 得到。

## 另一种仅在投影后成立的表达式

对 $F$ 型，取 $p=e_1,q=e_2$。对 $D$ 型，取方心 $c=(e_1+e_2)/2$，$p=(e_1+e_2)/2,\ q=(e_1-e_2)/2$。在 $F$ 型取 $c=0$。令
$$
           H=\tfrac14(s_{c+p}-s_{c-p})\cdot(s_{c+q}-s_{c-q}).
$$
投影时在原点取[矩阵元投影](../xy-cft/stress/moving.md#移动的磁点对)，或直接用[矩阵值有号泛函](../xy-cft/stress/dual.md)。逐项平移即得 $L_H=-L_{S_1}$，即使方心为半整数亦然。每个 $H$ 只读两条镜面上的自旋。该替换不保留任意有限图上的配对。下面的[有限图障碍](obstruction.md)直接对 (3) 的星形和四点轨道计算。
