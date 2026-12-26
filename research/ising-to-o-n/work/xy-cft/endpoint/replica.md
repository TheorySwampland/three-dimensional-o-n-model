# 匹配参考下的多副本磁报告

**有限图定理，研究推导待复核。** 以下把[两副本远腿比较](noise.md#两张正图)写到任意固定整数阶，容许分离的角荷标签。应用时同时使用二阶和四阶。

取有限零场铁磁 XY 图，记 $s_i=(\cos\theta_i,\sin\theta_i)$，$K_{ij}=E[s_i\cdot s_j]/2$。设 $\Lambda$ 是非负对角阵，$U=\sqrt\Lambda s$，$A=\sqrt\Lambda K\sqrt\Lambda$，令 $Z$ 为独立标准平面高斯表。固定整数 $k\ge2$ 和常数 $b\ge k$。取
$$
      S=A(I-bA)^{-1},\qquad
      Q=\mathcal N(0,(I+S)\otimes I_2),\qquad
      B=S(I+kS)^{-1}=A(I-(b-k)A)^{-1}.
$$
设 $\|A\|\le c_{k,b}$ 充分小，$S,B$ 均半正定且逐项非负。给定自旋后，$U+Z$ 相对 $Q$ 的密度记 $l(s,y)$。

## 正图上界

用上标 $a=1,\ldots,k$ 表独立的原图。记
$$
      W=\sum_{a<d} U^a\cdot U^d,\qquad
      D=\frac{k-1}{2}\Big(\sum_a U^a\Big)^{\mathsf T}
                           (B\otimes I_2)\Big(\sum_a U^a\Big).
$$
记 $E_+$ 为在 $k$ 层上加 $W+D$ 后的真实平均。这是正图，因对角项可忽略。若 $F$ 是任意非负系数的余弦角荷和，则
$$
  \boxed{\quad
    \left| E\left[F\int\prod_a l(s^a,y)\,dQ(y)\right]\right|
          \le \exp(C_{k,b}\operatorname{Tr} A^4)\, E_+ F .
      \quad}                                                        \tag{1}
$$
常数项也可以。对角上的 Dirac 核可先按各点的 Poisson 核作正则化，再取极限。

高斯积分给
$$
        \int\prod_a l(s^a,y)\,dQ(y)
            =\frac{\det(I+S)^k}{\det(I+kS)} e^{W-D}.
$$
在 $E_1$ 表示增边 $W$ 后的平均时，有
$$
       |E_1[F e^{-D}]|\, E_1 e^D
                         \le E_1[F e^D]\, E_1 e^{-D}.
$$
确实另取独立副本。对单个 $F=\cos P$，把两套角写成 $\alpha+\beta,\alpha-\beta$。在两套边的同一重数上，$F+F'$ 插入 $2\cos P(\alpha)\cos P(\beta)$，$F-F'$ 插入 $-2\sin P(\alpha)\sin P(\beta)$，各个 $D-D'$ 标记也都用正弦对。因而对 $F+F'$ 取偶数枚差、对 $F-F'$ 取奇数枚差都有非负的平方，另一奇偶性由交换副本为零。将 $(F\pm F')e^{D-D'}$ 展开即得。下文只须验证 (1) 在 $F=1$ 时的界。

## 二次与三次迹

先算行列式，有
$$
 \log\frac{\det(I+S)^k}{\det(I+kS)}
   =\frac{k(k-1)}2\operatorname{Tr} A^2+
           k(k-1)\Big(b-\frac{k+1}3\Big)\operatorname{Tr} A^3
              +O_{k,b}(\operatorname{Tr} A^4).
$$
这是 $k\operatorname{Tr}\log(I-(b-1)A)-(k-1)\operatorname{Tr}\log(I-bA)-\operatorname{Tr}\log(I-(b-k)A)$ 的展开。置 $P=\mathbf1\mathbf1^{\mathsf T}-I_k$。对 $W$ 的正指数用逐色 Wick 上界，两个高斯颜色给
$$
     \log E e^W\le -\log\det(I-P\otimes A)
       \le\frac{k(k-1)}2\operatorname{Tr} A^2+
                \frac{k(k-1)(k-2)}3\operatorname{Tr} A^3+
                         C_k\operatorname{Tr} A^4 .                 \tag{2}
$$

设 $C_x$ 是加 $xW$ 后各层 $U$ 的单色核，$0\le x\le1$。由[普通边导数](../../large-charge/derivative.md#非负实场中横向二点的普通边导数)，
$$
    C_x\le (I-x P\otimes A)^{-1}(I_k\otimes A)
                         \quad\text{逐项}.
$$
这是 $C_x'\le C_x(P\otimes I)C_x$ 的非负比较解。写 $C_x^{ad}$ 为其实际核的块，$a\ne d$。因交叉块的比较解从二次幂开始，
$$
            \operatorname{Tr} BA C_x^{ad}\lesssim_{k,b}\operatorname{Tr} A^4.
$$
各次矩阵幂均逐项非负，剩余迹按 $\|A\|$ 求和即可。另一方面，对每条 $a,d$ 间竖边用[单边反向比较 (1)](../winding/glue.md#单边导数)，其余边的导数非负。同层的 $C_x^{aa},C_x^{dd}$ 逐项不小于 $A$，各交叉块因层置换而对称，故
$$
      \partial_x C_x^{ad}\ge A^2-A C_x^{ad}-C_x^{ad} A
                            \quad\text{逐项}.
$$
如[交叉块的三次迹](../winding/second.md#三次迹的系数)，在平方根差中先把同层乘积换为 $A$ 两项之积并取差的正部，平方后用 $2\sqrt{abcd}\le ad+bc$ 即可。与 $B$ 配对并积分得
$\operatorname{Tr} B C_1^{ad}\ge\operatorname{Tr} A^3-C_{k,b}\operatorname{Tr} A^4$。于是
$$
 \begin{aligned}
        E_1 D
        &=(k-1)\sum_{a,d}\operatorname{Tr} B C_1^{ad}\\
        &\ge k(k-1)\operatorname{Tr} A^2+
           k(k-1)(b-1)\operatorname{Tr} A^3-C_{k,b}\operatorname{Tr} A^4 .
 \end{aligned}
$$
这里 $b-k$ 份三次迹来自 $\operatorname{Tr} BA$，其余 $k-1$ 份来自交叉块。

最后对 $D$ 用[中心化二次型 (1)](../winding/quadratic.md#同号标记给中心化二次型的双侧指数界)，取辅助场零。二次型矩阵为 $T=\frac{k-1}2\mathbf1\mathbf1^{\mathsf T}\otimes B$，因 $\|C_1\|\le 2\|A\|$，足够小的 $c_{k,b}$ 使所需范数条件成立。还有 $\operatorname{Tr}(T C_1 T C_1)\lesssim_{k,b}\operatorname{Tr} A^4$，可直接代入逐项上界并对矩阵幂求和。所以
$$
                  \log E_1 e^{-D}\le - E_1 D+C_{k,b}\operatorname{Tr} A^4 .
$$
这和 (2)、行列式相加后，二次与三次迹全部抵消，得到 (1)。
