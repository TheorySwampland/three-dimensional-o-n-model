# 分组同号荷的前列根和与带符号的线性项

**研究推导，待复核。** 采用[分组实根](group.md)的有限图和强平面 $z_i=X_i+\mathrm i W_i$。允许逐点非负纵场及与强平面正交的任意实场、负半定单点二次势。下式同样适用于给定平面外坐标的条件图。定义
$$
     m_i=\langle z_i\rangle,\quad M_{ij}=\langle z_i z_j\rangle,
       \quad A_i=M_{ii},\quad D=mm^{\mathsf T}-M .
$$
这就是[真实场的标签矩阵](../anisotropy/virtual.md#条件图和一对标签)。$I$ 为任意非空点集。则任意支于 $I$ 的实表 $v$ 有
$$
  \boxed{\quad
       |m\cdot v|\le
          \sqrt{|I|\,v^{\mathsf T} D v}
              +\sum_{i\in I}\sqrt{A_i}\,|v_i| .\quad}            \tag{1}
$$
特别
$$
     |m\cdot v|^2\le 2|I|
        \left(v^{\mathsf T} D v+\sum_i M_{ii}v_i^2\right).
$$
在小磁化处，直接对每点付 $m_i^2/M_{ii}$ 可能很大。保留 $D$ 的平方后，总和的系数只与项数有关。

## 二元表示

对 $b\ge0$，记 $Z_b=\sum b_i z_i$。用[平面荷的逼近](../../../ising-to-o-n/work/continuity/cone-source.md#平面荷的逼近系数)同时逼近全部变量的同号矩母函数，并在真实背景处归一。取任一充分后面的多项式 $P$；它有非负系数和常数项一。把全部源沿 $b$ 合并得到
$$
              P(tb)=\prod_j(1+t\lambda_j(b)),\qquad
                           \lambda_1(b)\ge\lambda_2(b)\ge\cdots\ge0 .
$$
这里缺项以零补齐。记 $S_k(b)=\sum_{j=1}^k\lambda_j(b)$，$S_0=0$。以 $m_i^P,M_{ij}^P,D^P$ 表示零点的一、二阶导数及负对数 Hessian。

给定任意两组非负表 $b,c$，按[同号源的二元行列式](../center/product.md#二元行列式)，可以写
$$
                   P(xb+yc)=\det(I+xR+yT),
$$
其中 $R,T$ 实对称半正定。确实从 $\det(C+xA+yB)/\det C$ 的表示出发，$A,B$ 半正定。可令 $L$ 为两块 $A^{1/2}, B^{1/2}$ 合成的横排矩阵，得
$$
  \det(I+\operatorname{diag}(xI,yI) L^{\mathsf T} C^{-1}L).
$$
压缩掉 $\ker(A+B)$ 上的常数块后，可直接使 $A+B$ 正定，参见[压缩步骤](group.md#两组并根)。此时 $x=y$ 处没有正根，故 $(A+B)^{1/2} C^{-1}(A+B)^{1/2}$ 正定，从而 $C$ 正定。取 $R=C^{-1/2} A C^{-1/2}$、$T=C^{-1/2} B C^{-1/2}$ 即得；常多项式用零矩阵。于是
$$
        \operatorname{tr}(R-T)^2=(b-c)^{\mathsf T} D^P (b-c).
$$
所需比较只涉及两组，无需所有点同时表示为同一阶的一组矩阵。

## 逐个合并

在上面的表示里，$S_k(b)$ 是 $R$ 的前 $k$ 个本征值和。对秩至多 $k$ 的正交投影 $Q$，$\operatorname{tr}(QR)$ 的最大值正是 $S_k(b)$。于是
$$
      S_{k+l}(b+c)\ge S_k(b)+S_l(c),\qquad
      S_k(b)-S_k(c)\le\sqrt{k(b-c)^{\mathsf T}D^P(b-c)}.
$$
第一式把两个最大化子空间的和作为试验，使用半正定性。第二式把 $R$ 的最大化投影用于差，再用 Hilbert–Schmidt 内积的 Cauchy 不等式。逐点用第一式可得
$$
           S_k(b)\ge\sum_{i:b_i>0} b_i \lambda_1(e_i)
                          \qquad(k\ge |\operatorname{supp} b|).
$$
又
$$
     M_{ii}^P=(m_i^P)^2-\sum_j\lambda_j(e_i)^2
                  \ge m_i^P(m_i^P-\lambda_1(e_i))
                  \ge (m_i^P-\lambda_1(e_i))^2 .
$$
因此令 $b=v_+,\ c=v_-$，取 $k=|\operatorname{supp} b|$，得到
$$
          m^P\cdot v\le\sqrt{k v^{\mathsf T}D^P v}
                   +\sum_{i:v_i>0}\sqrt{M_{ii}^P}\,v_i .
$$
对 $-v$ 再用一次并取多项式极限即可得到 (1)。

## 在整表分部中的限制

[顺序分部 (1)](../center/triangular.md#顺序分部)在取真实源时确有完整的 $g^{\mathsf T}Dg$ 和 $\sum_i M_{ii}|\partial_i w_i|^2$。但 $g_i$ 还含边项和单点势项，不能直接以 $\partial_i w_i$ 代替。若只读稀疏点，原来的[部分表比较 (7)](../anisotropy/virtual.md#从完整表到部分表)也未保留 $D$ 项。上式尚未在这两种情况下直接给出二次读数方差估计。
