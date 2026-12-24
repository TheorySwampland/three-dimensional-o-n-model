# 横向行列式的割点拼接与六点环反例

**研究推导，待复核。** 采用[单轴算子](hessian.md#有限图问题)的 $\mathcal J(H)$。它在任意自由树上非正，且对所有实对称 $H$ 的结论可沿割点拼接。另一方面，任意图任意边强的版本**不成立**。反例只用六个单位圆自旋，正边强相同。其边强不在三分量周期端点的条件角图范围内，也没有考虑 $H$ 必须是单轴势的 Hessian 或只需对一根真实坐标取平均。

## 抽掉一片叶子

写 $S$ 为各行是各点实自旋的矩阵，$M=S^{\mathsf T}HS$，$q(M)$ 为左上两行两列的行列式。因旋转不变性，
$$
                 \mathcal J(H)=\mathbb E q(M)-q(\mathbb E M).
$$
可以把 $M$ 加任意确定矩阵，不改这个差。确定半径先吸收到 $H$ 和各边中，以下用单位向量。

固定除某一点 $y$ 以外的全部自旋，取两份条件独立的 $y,y'$。写 $M(y)=M_0+ya^{\mathsf T}+ay^{\mathsf T}+b yy^{\mathsf T}$。则
$$
   M(y)-M(y')=(y-y')w^{\mathsf T}+w(y-y')^{\mathsf T},
                \qquad w=a+b(y+y')/2 .
$$
其任一二级主子式都非正，左上角者为
$-[(y_1-y_1')w_2-(y_2-y_2')w_1]^2$。因 $q$ 为齐次二次型，故这一步的条件平均有
$$
                \mathbb E[q(M)\mid\text{其余}]
                        \le q(\mathbb E[M\mid\text{其余}]).
$$
若该点为叶子，只有父点 $x$，则 $\mathbb E[y\mid x]=c x,\ \mathbb E[yy^{\mathsf T}\mid x]=u I+v xx^{\mathsf T}$，三个标量均为常数。条件均值仍是删去叶子的图上的同类二次型加常数矩阵，删叶后也保持原图在剩余边上的 Gibbs 律。孤点同理。逐点消去即完成森林情形。一般多邻点情形中这些标量可能依赖其余自旋，不能这样直接迭代。

## 沿一个割点拼接

设零场两图只交于一个点，自旋为 $z$。给定 $z$ 后两侧条件独立，边缘各为自身的零场模型。若两侧分别对任意实对称矩阵满足 $\mathcal J\le0$，则合并后也成立。

将左侧各非公共行替为自旋减其给定 $z$ 的均值，记为 $X$。因该均值是 $z$ 的固定倍数，此代换可逆且线性。右侧同样得到 $Y$。故 $M=M_A+M_B+W+W^{\mathsf T}$，其中 $M_A,M_B$ 各只用一侧及 $z$，$W=X^{\mathsf T}K Y$。两侧给定 $z$ 后的均值各为常数矩阵加常数倍的 $zz^{\mathsf T}$。从 $M_A,M_B$ 分别扣去各自条件均值，所得仍为两侧各自允许的二次型加常数矩阵。它们和 $W+W^{\mathsf T}$ 两两条件正交，因 $X,Y$ 各自条件均值为零。把 $M$ 的条件均值加回来时，它的波动只给 $\mathcal J$ 增加一个非正量，因 $q(zz^{\mathsf T})=0$。

剩下只须看交叉项。给定 $z$，$X$ 的任两行的乘积均值矩阵关于内部颜色对称，因沿 $z$ 及其正交补是标量。$Y$ 同样，故给定 $z$ 时 $\mathbb E W_{11}W_{22}=\mathbb E W_{12}W_{21}$。于是
$$
          \mathbb E q(W+W^{\mathsf T})
                       =-\mathbb E(W_{12}-W_{21})^2\le0 .
$$
完成拼接。这一步与[高通二次型的割点方法](../../dimer-hit/highpass.md#在单点拼接下闭合)有关，此处保留了真实横向矩。

## 单圈已足以反转

在 $\mathbb Z/6\mathbb Z$ 的单位圆最近邻图上取每边强度 $6$，$w_i=e^{\mathrm i\theta_i}$，点从零开始编号。取
$$
    H=\begin{pmatrix}
        8&2&-4&-6&-4&2\\
        2&-4&-4&-4&3&8\\
        -4&-4&-4&2&8&3\\
        -6&-4&2&8&2&-4\\
        -4&3&8&2&-4&-4\\
        2&8&3&-4&-4&-4
    \end{pmatrix}.
$$
沿每条循环对角线的矩阵元之和为零，所以 $\mathbb E w^*H w=0$。直接计算得
$$
       \boxed{\quad
         0.400999<\operatorname{Var}(w^* H w)
                    -\mathbb E|w^{\mathsf T} H w|^2<0.401002 .
             \quad}                                                  \tag{1}
$$
即 $4\mathcal J(H)>0$。以下用[圆环 Fourier 展开](../../dimer-hit/cubic/xy-cycle.md#fourier-展开)给整数证书。

令 $b_m=\sum_{l\ge0}3^{2l+m}/(l!(l+m)!)$。写 $h_j=1_{j\ge a}-1_{j\ge b}+1_{j\ge c}-1_{j\ge d}$，则
$$
   P(a,b,c,d)=\sum_{k\in\mathbb Z}\prod_{j=0}^5 b_{|k+h_j|},\qquad
   \langle w_a\bar w_b w_c\bar w_d\rangle
                              =P(a,b,c,d)/P(0,0,0,0).
$$
因在每条边作 Fourier 展开后，角积分迫使扣掉上述标签的流为常数。由 $\lvert h_j\rvert\le2$，截到 $|k|\le32$ 后只用 $m\le34$。每个 $b_m$ 截到 $l\le48$，余项小于 $2\cdot3^{98}/(49!)^2<10^{-77}$。$b_m\le e^6<500$，因此这部分对每份 $P$ 的误差小于 $65\cdot6\cdot500^5\cdot10^{-77}$。若 $m\ge31$，则
$b_m\le 3^m e^{9/(m+1)}/m!$，这一上界在 $31$ 处小于 $10^{-18}$，相邻比小于 $1/10$。六因子尾和因而小于 $10^{-106}$。分母至少一，分子的系数绝对和至多 $2\cdot 6^4\cdot8^2$。下列输出为 $401000$，上述误差足以保留 (1)。

```python
from itertools import product
from math import factorial, prod
H = [[8,2,-4,-6,-4,2], [2,-4,-4,-4,3,8], [-4,-4,-4,2,8,3],
     [-6,-4,2,8,2,-4], [-4,3,8,2,-4,-4], [2,8,3,-4,-4,-4]]
D = factorial(48)*factorial(82)
b = [sum(3**(2*l+m)*(D//(factorial(l)*factorial(l+m)))
         for l in range(49)) for m in range(35)]
def P(a,b0,c,d):
    w = [int(k>=a)-int(k>=b0)+int(k>=c)-int(k>=d) for k in range(6)]
    return sum(prod(b[abs(q+x)] for x in w) for q in range(-32,33))
Z=P(0,0,0,0)
F=sum(H[a][b]*H[c][d]*(P(a,b,c,d)-P(a,c,b,d))
      for a,b,c,d in product(range(6),repeat=4))
print(F*10**6//Z)
```

只要求原图每边很弱，同时不限制度数，也仍有反例。把环上每条边换成 $k$ 条内点互异的二步路，各小边强度取 $\sqrt{12/k}$。积分每个内点，给两端 $s,t$ 的权为 $1+6(1+s\cdot t)/k+O(k^{-2})$，余项一致。取 $k$ 次幂并归一化就趋于原环强度六。$H$ 在所有新点补零，故充分大 $k$ 时仍有严格反号。此构造不保留格点度数。
