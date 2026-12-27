# 颜色的反对称变换在球面散度比较中的余量

**研究推导，待复核。** 接[球面上的方差比较](../arrival/bochner.md)。把反对称颜色方向也保留在散度平方中，可以扣去整个 Hessian 平方，含每个对角块的迹。给出[磁极点上的高斯检验](../arrival/polemode.md)须满足的一个联合数值条件。尚未证明临界点违反这个条件。

## 有限图

有限零场铁磁单位球面，固定整数 $N\ge3$，$J_{ij}$ 对称且对角为零。采用所引球面方差比较的 $x_i,X,\Pi_i,\Pi_{ij},c_{ij}$。对任意实对称格点阵 $H$，写
$$
 \begin{gathered}
    C=X^{\mathsf T}H X,\qquad A=\operatorname{tr}C,\qquad
    V=\operatorname{Var} A,\qquad W=\nabla u,\qquad
    \nabla^*\nabla u=A-\mathbb E A,\qquad B_{ij}=\nabla_j W_i,\\
    \mathcal D=\mathbb E\sum_i|W_i|^2,\qquad
    \mathcal B=\mathbb E\sum_{ij}\|B_{ij}\|_{\rm F}^2,\\
    P=\mathbb E\sum_{ij}J_{ij}(1-c_{ij}^2)
                         (\Pi_{ij}W_i)\cdot(\Pi_{ij}W_j),\qquad
    Z=\mathbb E\sum_{ij}J_{ij}(1-c_{ij}^2) W_i\cdot W_j .
 \end{gathered}
$$
$C_0=C-IA/N$。置
$$
 \begin{aligned}
 a&=NV+2P-(N-2)(\mathcal D+\mathcal B),\\
 b&=V+P-(N-2)\mathcal D,\qquad d=V+2\mathcal D+Z .
 \end{aligned}
$$
则对每个实数 $r$，
$$
 \boxed{\qquad
   \left(\frac N2-\frac{2+r}N\right)^2 V^2
              \le \mathbb E\|C_0\|_{\rm F}^2
                         \left(a+2rb+r^2d\right).
 \qquad}                                                           \tag{1}
$$
此外 $a+2rb+r^2d\ge0$。例如 $a\ge0$ 直接给
$$
 (N-2)\mathcal B\le NV+
      \left(2\max_i\sum_j J_{ij}-(N-2)\right)\mathcal D.
$$
若 $b>0$，则 $d>0$，取 $r=-b/d$ 后左侧不比 $r=0$ 小，而右边可扣 $b^2/d$。

## 全矩阵计算

取颜色空间一组全部实矩阵的 Frobenius 正交归一基，分别包含对称及反对称基。记 $\lambda=1+r$，
$$
 R_i(Q)=\Pi_i Q\Pi_i+\lambda (x_i^{\mathsf T}Qx_i)\Pi_i,\qquad
                 S_Q=\nabla^*(R_i(Q)W_i)_i .
$$
反对称部分与 $C_0$ 正交，对称部分按[颜色求和](../arrival/bochner.md#两次对称矩阵求和)做分部积分。因
$\sum_{Q=Q^{\mathsf T}} (x_i^{\mathsf T}Qx_i)QW_i=0$，
$\operatorname{tr}(\sum Q S_Q)=(1+\lambda)(A-\mathbb EA)$，得到
$$
   \mathbb E\sum_Q S_Q(Q:C_0)=
                  \left(\frac N2-\frac{1+\lambda}N\right)V.
$$
以下证 $\sum_Q\mathbb E S_Q^2\le a+2rb+r^2d$，Cauchy 即得 (1)。

现在可用全部矩阵的求和式 $\sum_Q Q_{ab}Q_{ef}=\delta_{ae}\delta_{bf}$。置 $c_*=N-1+\lambda^2$。对固定 $(i,j)$ 记 $c=c_{ij}$、$w=W_i\cdot W_j$、$p=x_j\cdot W_i$、$q=x_i\cdot W_j$。逐项收缩得
$$
 \begin{aligned}
   \sum_Q |R_i(Q) W_i|^2 &=c_*|W_i|^2,\\
   c_* w-\sum_Q R_i(Q) W_i\cdot R_j(Q) W_j
              &=(1+\lambda^2)(1-c^2)w+2\lambda c p q .
 \end{aligned}
$$
第二式中两边都取 $\Pi Q\Pi$ 给 $(N-2+c^2) w$，混合项各给 $-\lambda c p q$。又 $(1-c^2)w+c p q=(1-c^2)(\Pi_{ij}W_i)\cdot(\Pi_{ij}W_j)$，故[散度平方恒等式 (5)](../arrival/bochner.md#散度平方)中势的贡献，扣去 $c_*$ 倍原式后为 $2\lambda P+(\lambda-1)^2 Z$。

只余导数。把 $B=B_{ij}$ 延成 $N$ 阶矩阵，$B=\Pi_i B\Pi_j$。当导数全落在 $W$ 上时，每块需要扣去
$$
 \begin{aligned}
  L_{ij}
   &=c_*\|B\|_{\rm F}^2-\sum_Q\operatorname{tr}
                                 (R_i(Q) B R_j(Q) B^{\mathsf T})\\
   &=(c_*-\lambda^2 c^2)\|B\|_{\rm F}^2-\operatorname{tr}(B^2)
                      -\lambda(|B x_i|^2+|B^{\mathsf T}x_j|^2)\\
   &\ge (N-2)\|B\|_{\rm F}^2 .
 \end{aligned}                                                     \tag{2}
$$
事实上用[两切空间的基](../cascade/coercive.md#点态矩阵界)，写 $B$ 的切块为
$\left(\begin{smallmatrix}t&v^{\mathsf T}\\ w'&M\end{smallmatrix}\right)$，首方向内积为 $-c$，其余为同一正交基。减去末行右端后得到
$$
    (1-\lambda)^2(1-c^2)t^2
    +[1+(\lambda^2-\lambda)(1-c^2)](|v|^2+|w'|^2)+2c v\cdot w'
    +(1+\lambda^2(1-c^2))\|M\|_{\rm F}^2-\operatorname{tr}(M^2).
$$
中括号至少为 $|c|$，故非负。平行情形直接由第二行可见。

当 $i=j$ 时导数还会落在 $R_i$ 上。设 $e=\Pi_i Qx_i,\ e'=\Pi_i Q^{\mathsf T}x_i$，这部分是
$$
       -(e'\cdot W_i)I-eW_i^{\mathsf T}
                                  +\lambda W_i(e+e')^{\mathsf T}.
$$
与 $R_i B_{ii}$ 的混合项因对角块和非对角块正交而消失。$\sum_Q ee^{\mathsf T}=\sum_Q e'e'^{\mathsf T}=\Pi_i$、$\sum_Q ee'^{\mathsf T}=0$，故对上式求平方的迹再求和得 $(N-2N\lambda+2\lambda^2)|W_i|^2$。总计
$$
      \sum_Q\mathbb E S_Q^2=c_* V+2\lambda P+(\lambda-1)^2 Z
                      +(N-2N\lambda+2\lambda^2)\mathcal D
                                  -\mathbb E\sum_{ij} L_{ij}.
$$
代入 (2) 和 $\lambda=1+r$ 即证。

## 在近似标量矩阵上

三维最近邻模型，取偶周期磁化率端点 $\beta_*$ 的指定周期热力学极限，假设 W 及[可积二荷纪录](../arrival/polemode.md#固定增边参数)。在所引有限图上取 $H=F F^{\mathsf T}-\operatorname{diag}(H_i)$，这里 $F_i,H_i$ 为增边后权。则 $V\to2N$、$\mathbb E\|C_0\|_{\rm F}^2\to0$。由[对称方向的比较 (1)](../arrival/bochner.md#能量与无迹张量)和[梯度控制](../cascade/coercive.md#结论)有 $\mathcal D\to\infty$，且 $(P-(N-2)\mathcal D)/\mathcal D$ 有严格正下界。确实原图有固定正强邻边，新增秩一耦合行和为 $O(1/(R^3g_R))$，故梯度控制的常数一致。对称方向的散度平方必须趋于无穷而不超过 $C_N V+\tfrac32(P-(N-2)\mathcal D)-\mathcal K$，其中 $\mathcal K$ 是该文的交换子平方和。

因而 $b>0$，且 (1) 迫使 $a-b^2/d\to\infty$。特别对
$$
   (p,z,k)=\lim (P,Z,\mathcal B)/\mathcal D
$$
的任一聚点，
$$
 \boxed{\qquad
 p>N-2,\qquad z>-2,\qquad
      (N-2)(1+k)+\frac{(p-N+2)^2}{2+z}\le 2p .
 \qquad}                                                           \tag{3}
$$
这里 $a/\mathcal D$ 有界且 $b/\mathcal D$ 有正下界，所以 $d/\mathcal D$ 也有正下界。各聚点存在的有界性由行和及 (1) 给出。(3) 同时限制邻点梯度和整个 Hessian，尚须结合临界图的其它信息。
