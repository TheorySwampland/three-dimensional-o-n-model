# 普通长圈在全部维数都超过单列判据的树上锐常数

**研究推导，待复核。** 用[单列判据](column.md)、[换边树上的锐常数](twig.md#尖锐性)和[六点低温展开](hexagon.md)。这里 $d$ 是被检验的零场球面分量数。令 $S=U^{\mathsf T} A U$，$C=\operatorname{tr} S$，$W=E S_{12}^2$，$S^0=S-I C/d$。对普通 $n$ 点圈，全部边强同为 $J$。

## 结论

有一个固定的充分大偶数 $n$，使对每个 $d\ge2$，在 $J$ 充分大时存在实对称测试 $A_J$ 满足
$$
      \boxed{\quad
            \operatorname{Var} C >
             \frac{2(d-1)}{d^2-2}\ d(d+2) W .
               \quad}                                              \tag{1}
$$
特别在 $d=4$，不能直接把 $3/7$ 当成[向高维递推](recur.md)的全图起点。这里没有否定 $d\ge3$ 存在其它 $r_d<1$。圈的大小先选好再取低温极限，和[固定单步强度上界后再取长链](wire.md)相容。

记 $p=d-1$。由 $E\|S^0\|_{\rm HS}^2=(d-1)(d+2)W$，要使 (1) 成立等价于使
$$
               \mathcal D= E\|S^0\|_{\rm HS}^2
                         -\frac{d^2-2}{2d}\operatorname{Var} C <0 .
$$
下面先计算固定有限圈上的首个非零项，再取确定的三角多项式给出负号。

## 有限圈上的首阶校正

记 $L$ 为单步权一的圈 Laplace 阵，$G=L^\dagger$。任取实对称零行和矩阵 $B$，令
$$
    A=L B L,\qquad G A G=B,\qquad
      b_i=B_{ii},\quad c_i=(A G)_{ii},\qquad
      a=c-\frac d2 L b,\qquad A_J=J A+\operatorname{diag}(a).
$$
记下列四个数，
$$
 \begin{aligned}
   \mathsf S &=\sum_{ij}(A G A)_{ij}G_{ij}^2,&
   \mathsf U &=\sum_{ij}(A G)_{ij}(A G)_{ji}G_{ij},\\
   \mathsf T &=\sum_{ij} A_{ij}G_{ij}B_{ij},&
   \mathsf P &=b^{\mathsf T}L b .
 \end{aligned}
$$
则
$$
  \boxed{\quad
     \lim_{J\to\infty} \frac{J\mathcal D}{p}
       =(d-1)\mathsf S+2\mathsf U-2d(\mathsf T-c^{\mathsf T}b)
                                  -\frac{d+2}{2}\mathsf P
       =:\mathcal E_d(B).
       \quad}                                                       \tag{2}
$$

按总自旋方向选首轴，在所有自旋接近同向的区域写成
$$
    s_i=(\sqrt{1-w_i/J},\,Z_i/\sqrt J),\qquad
        w_i=|Z_i|^2,\qquad Z_i\in\mathbb R^p,\qquad \sum_i Z_i=0 .
$$
底下的高斯期望记为 $E_0$，$Z$ 各列独立、协方差为 $G$。相对于这份高斯，密度的一阶未归一校正是
$$
       1+\frac1J\left[
          \frac{1-p/n}2\sum_i w_i-\frac18 w^{\mathsf T}Lw\right].
                                                                    \tag{3}
$$
确实给定总自旋方向的体积因子，除去常数，是
$(\sum_i\sqrt{1-w_i/J})^p\prod_i(1-w_i/J)^{-1/2}$。可对总自旋先给定其向量再沿首轴长度积分，极坐标中该长度有 $p$ 次幂，横向约束为 $\sum Z_i=0$，给出上述因子。作用去掉最大值后是
$-\operatorname{tr}(Z^{\mathsf T} L Z)/2-w^{\mathsf T}Lw/(8J)+O(J^{-2})$
于有界 $Z$ 上。固定 $n$ 时可先限制在 $|Z|\le J^{1/20}$ 展开，余项对任意固定多项式矩为 $o(J^{-1})$。事实上在同向小邻域内能量上界已有高斯衰减，其外由连通性有严格的能量损失，配分只损失固定次幂。所检验的迹和无迹模方都不读整体标架。

记 $k=\operatorname{tr}(A G)=\sum_i a_i$，$M=Z^{\mathsf T}A Z-kI_p$，$\tau=\operatorname{tr}M$，
$$
       \xi=Z^{\mathsf T}(a-Aw/2),\qquad
               \zeta=w^{\mathsf T} A w/4-a^{\mathsf T} w .
$$
则 $S-k I_d$ 的首个对角元为 $\zeta/J+O(J^{-2})$，首行的其余部分为 $\xi^{\mathsf T}/\sqrt J+O(J^{-3/2})$，余块为 $M+Z^{\mathsf T}\operatorname{diag}(a) Z/J$。因为 $E_0M=0$，计算 $\mathcal D$ 到 $J^{-1}$ 阶时只须取
$$
         E\left[\operatorname{tr}(S-kI_d)^2
                        -\tfrac d2(\operatorname{tr}(S-kI_d))^2\right].
$$
省去的均值平方项为 $O(J^{-2})$。零阶多项式
$Q=\operatorname{tr} M^2-d\tau^2/2$
在高斯下为纯四阶，即它与次数至多三的多项式正交。其均值为零，因为两个平方项的均值分别为
$p(p+1)\operatorname{tr}(A G A G)$ 和 $dp\operatorname{tr}(A G A G)$。在两个中心化二次式的乘积中作一次交叉配对，第一项的二阶投影为
$2(p+1)$ 倍中心化的 $\operatorname{tr}(Z^{\mathsf T} A G A Z)$，第二项为 $2d$ 倍，亦相消。余块中加的 $J^{-1}$ 项与 $M$ 的交叉平均为零，因为上面的零阶均值等式可对 $A$ 作极化，中心化常数不影响交叉平均。于是
$$
         \lim_{J\to\infty} J\mathcal D
               = E_0[2|\xi|^2-d\tau\zeta-Q\,w^{\mathsf T}Lw/8].
                                                                    \tag{4}
$$

给出 (4) 的三个配对计算以固定符号。由于 $G_{ii}$ 在圈上恒定，计算 $\xi$ 时可把 $w$ 换为 $w-E_0w$，计算 $\zeta$ 时也只差常数。于是
$$
 \begin{aligned}
 E_0|\xi|^2&=p(a-c)^{\mathsf T}G(a-c)+\tfrac{p^2}2\mathsf S+p\mathsf U,\\
 E_0[\tau\zeta]&=2p(\mathsf T-a^{\mathsf T}b),\\
 E_0[Q w_i w_j]&=-4p(p-1)(p+2)b_i b_j .
 \end{aligned}
$$
第一行中，三次项的一阶投影为 $-Z^{\mathsf T}c$。余下两份纯三次项配对，在 $Z_i^\alpha w_j$ 和 $Z_k^\alpha w_l$ 间，单独那根腿彼此相接时给 $2p^2 G_{ik} G_{jl}^2$，否则给 $4p G_{il}G_{jk}G_{jl}$，还要乘 $A_{ij}A_{kl}/4$。第二行用 $E_0[\tau w_i]=2p b_i$ 和
$E_0[\tau(w_i-E_0w_i)(w_j-E_0w_j)]=8p B_{ij}G_{ij}$。
第三行只取四根跨接，将 $M$ 的二阶齐次部分换成
$$
          b_i u u^{\mathsf T}+ b_j v v^{\mathsf T}
                                + B_{ij}(u v^{\mathsf T}+v u^{\mathsf T}).
$$
对 $Q$ 的该替换作用 $\Delta_u\Delta_v$ 再置零即可计全。第一项 $\operatorname{tr}M^2$ 给
$8p b_i b_j+8p(p+1)B_{ij}^2$，$\tau^2$ 给
$8p^2 b_i b_j+16p B_{ij}^2$。代入相消得到第三行。由 (4)，关于 $a$ 的部分除以 $p$ 后为
$2(a-c)^{\mathsf T}G(a-c)+2d a^{\mathsf T} b$。在 $\sum a_i=k$ 时恰在本页的 $a$ 处最小，代入即得 (2)。

## 用圆周上的光滑核选有限矩阵

在单位圆周上记
$$
        g(t)=(t^2-t+1/6)/2\qquad(0\le t\le1)
$$
并作周期延拓，故 $g''=1-\delta_0$。取实对称的有限三角多项式 $B(x,y)$，在每个变量上积分为零。令有限阵 $B_{ij}=B(i/n,j/n)$。当 $n$ 足够大时零行和恰好成立。写 $b(x)=B(x,x)$，$D=B_{xy}$，以下无标注的二重积分均在单位二维环面上，$g$ 的变量是 $x-y$。有
$$
 \begin{aligned}
  \lim n\mathsf S&=\tfrac16\int D^2-6\int B_x^2,\\
  \lim n\mathsf U&=\int gD^2-\int B_x^2-\int B_xB_y+\tfrac12\int (b')^2,\\
  \lim n(\mathsf T-c^{\mathsf T}b)
         &=\int gD^2-\int B_x^2+\int B_x B_y-\tfrac14\int (b')^2,\\
  \lim n\mathsf P&=\int (b')^2 .
 \end{aligned}                                                      \tag{5}
$$
确实 $G_{ij}=n g((i-j)/n)-1/(12n)$ 可直接按二阶差分核对。$AG=LB$，$A=L B L$，所以 $n^2 AG,n^4A$ 一致趋于 $-B_{xx},B_{xxyy}$ 的格点值。对于第一行，将矩阵乘积写为周期积分算子的迹。置 $\mathcal L=-\partial^2$，$\mathcal B$ 为核 $B$ 的积分算子，$\mathcal H$ 为卷积核 $g^2$ 的算子。Riemann 和给出的极限是
$\operatorname{tr}(\mathcal L\mathcal B\mathcal L\mathcal B\mathcal L\mathcal H)$。
因为 $-(g^2)''=\delta_0/6-1/6-6g$，在零均值空间上
$\mathcal L\mathcal H=I/6-6\mathcal L^{-1}$，给出首行。所有被求迹的项都有有限频支撑。

第二行的初始积分为 $\int g B_{xx}B_{yy}$。对 $x,y$ 各分部一次，得
$\int gD^2+\int (g_x B_y+g_y B_x)D+\int g_{xy} B_x B_y$。
第三行的初始积分为
$\int g B B_{xxyy}+\int b B_{xx}|_{x=y}$。前项同样分部，前两项相同，最后一项改为 $\int g_{xy}B D$。用
$g_{xy}=\delta_{x=y}-1$、$B_x|_{x=y}=b'/2$、$(B_{xx}+B_{xy})|_{x=y}=b''/2$，得 (5)。

合并 (2)、(5) 得到仿射式
$$
     \lim_{n\to\infty} n\mathcal E_d(B)
      =(d-1)\mathcal F(B)-4\int B_xB_y,\qquad
     \mathcal F(B)=\int(1/6-2g)D^2-4\int B_x^2-2\int B_xB_y .       \tag{6}
$$

## 一个有限 Fourier 窗

令 $q=2\pi$，$I=\{-128,\ldots,128\}\setminus\{-1,1\}$，
$$
   h_0=1,\quad h_m=\frac5{16+|m|}\ (m\ne0),\qquad
   f(t)=\sum_{m\in I}\frac{h_m e^{\mathrm i q m t}}{m^2-1},\qquad
   B(x,y)=q^{-2}\cos(q(x+y)) f(x-y).
$$
$B$ 满足前述条件。按 $x-y$ 和 $x+y$ 积分，
$$
 \begin{aligned}
   2 q^2\int B_x B_y&=\sum_{m\in I}\frac{h_m^2}{1-m^2},\\
   2 q^2\mathcal F(B)
        &=\sum_{m,l\in I}h_mh_l
             \begin{cases}
                q^2/6,&m=l,\\
                -2/(m-l)^2,&m\ne l
             \end{cases}
           -\sum_{m\in I}\frac{(2m^2+6)h_m^2}{(m^2-1)^2}.
 \end{aligned}
$$
这里 $D=\cos(q(x+y))\sum_m h_m e^{\mathrm i q m(x-y)}$，而 $1/6-2g(t)=t(1-t)$。第一行大于 $9/10$，第二行小于 $-3/100$。给出仅需有理数的检验，第二行把 $q^2/6$ 放大为 $987/150$，用 $\pi<355/113$ 即可。

```python
from fractions import Fraction as F

h = {m: F(5, 16 + abs(m)) for m in range(-128, 129) if abs(m) != 1}
h[0] = F(1)
cross = sum(x*x / (1 - m*m) for m, x in h.items())
slope = sum(x*y * (F(987, 150) if m == l else F(-2, (m-l)**2))
            for m, x in h.items() for l, y in h.items())
slope -= sum(x*x * F(2*m*m + 6, (m*m - 1)**2) for m, x in h.items())
assert cross > F(9, 10) and slope < F(-3, 100)
```

所以 (6) 的斜率和 $d=2$ 时的值都严格负。因 (2) 在有限圈上亦关于 $d$ 仿射，固定一座足够大的偶圈后，$\mathcal E_d(B)<0$ 即同时适用于全部整数 $d\ge2$。再对各自的 $d$ 取 $J$ 充分大便证 (1)。这里用到的测试不是实际边支撑的计数，$A_J$ 允许在非邻点之间有号。
