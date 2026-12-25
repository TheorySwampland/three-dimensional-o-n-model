# 用物理场的同一批零点表示全部阶谐波

**研究推导，待复核。** 取[强平面实图](split-field.md)的有限图，$z_i=X_i+\mathrm i Y_i$。原来 $X,Y$ 均无场。固定非零非负表 $a,b$，记 $Z(h)=\langle e^{hX_a}\rangle_0$，$c_k(h)=\langle z_b^k\rangle_{h a}$，$z_b=\sum_i b_i z_i$。当 $b=e_i$ 时是单点谐波。只考虑某个正平面耦合连通分支上两份表都非零的情形，于是 $h>0$ 时全部 $c_k>0$，可给定平面以外的坐标后用圆周 Fourier 展开。取 $Z(h)$ 的纯虚零点为 $\pm\mathrm i\rho_l$，$0<\rho_1\le\rho_2\le\cdots$，计入重数。

## 删根与响应

存在同一个实 Hilbert 空间内的向量列 $v_l$，允许其中一些为零，满足
$$
       \sum_l\frac{\|v_l\|^2}{\rho_l^2}<\infty,\qquad
       B(h)=\sum_l\frac{2h}{\rho_l^2+h^2}v_l v_l^{\mathsf T}.
$$
对每个 $h>0$，
$$
 \boxed{\qquad
         \langle e^{s z_b}\rangle_{h a}=\det(I+s B(h)),
      \qquad c_k(h)=k!\,e_k(B(h)).
       \qquad}                                                      \tag{1}
$$
右边为通常迹类行列式及本征值的初等对称函数。因而有逐根的公式
$$
 \boxed{\quad
  \frac{Z(h)c_k(h)}{k!(2h)^k}
   =\sum_{|I|=k}\det\big[(v_l,v_j)\big]_{l,j\in I}
             \prod_{l\in I}\rho_l^{-2}
             \prod_{l\notin I}(1+h^2/\rho_l^2) .
       \quad}                                                       \tag{2}
$$
也就是说，为加上 $k$ 枚同号外腿，先以与场无关的权选出 $k$ 个原来的零点，保留其余零点的乘积。这里不要求这些零点简单。

置 $r_k=c_k/c_{k-1}$，$d_k=1-h\,\partial_h\log r_k$。取 (2) 每一项在当前 $h$ 下归一成 $k$ 元集 $I$ 的概率律，记位置 $l$ 被取到的概率为 $p_{k,l}$，$p_{0,l}=0$。则
$$
 \begin{aligned}
  \pi_{k,l}&:=p_{k,l}-p_{k-1,l}\ge0,\qquad
       \sum_l\pi_{k,l}=1,\qquad \sum_{k\ge1}\pi_{k,l}\le1,\\
   \boxed{\qquad
        d_k=2\sum_l\pi_{k,l}\frac{h^2}{\rho_l^2+h^2},
         \qquad\sum_{k\ge1}d_k\le h\langle X_a\rangle_{h a}.
     \qquad}                                                       \tag{3}
 \end{aligned}
$$
特别在 $h<\rho_1$ 时，所有比值随 $h$ 严格增加，且
$$
           \frac{h\,r_k'}{r_k}\ge\frac{\rho_1^2-h^2}{\rho_1^2+h^2}.
$$
在任意固定正场处，$h\,r_k'/r_k\to1$ 随 $k\to\infty$ 成立。给定这个场，可能有 $r_k'\le0$ 的阶数至多有 $\lfloor h\langle X_a\rangle_{h a}\rfloor$ 个。末个结论是计数上界，未指明哪些阶数。

## 同一个行列式

先取 $b\le C a$ 逐点成立。用两荷平衡，令 $t=h^2/4$，
$$
            P(t,w)=\left\langle
                \exp\big((t a+w b)\cdot z + a\cdot\bar z\big)
                              \right\rangle_0 .
$$
则 $P(t,0)=Z(h)$，$P(t,h s/2)/P(t,0)=\langle e^{s z_b}\rangle_{h a}$。这里同时对两类源乘互逆的正数，不改变配分。由[非负系数的二元行列式](../center/product.md#二元行列式)，$P$ 有非负系数实稳定多项式逼近，归一常数项为一。每个逼近可写为
$$
                       P_n(t,w)=\det(I+t A+w D),
                         \qquad A,D\succeq0.
$$
确实在所引表示 $\det(C+t A'+w D')/\det C$ 中，先同时取 $t=w>0$。因无正根，$(A'+D')^{1/2} C^{-1}(A'+D')^{1/2}$ 半正定，故可将 $C^{-1}$ 在公共像空间的压缩开方，得到所写表示。还可同一方式先在两个非负方向 $a-b/C$ 和 $b/C$ 上取行列式，再回到 $t,w$，保证 $D\preceq C A$。

对 $A$ 的任意正本征值 $\lambda_l$ 和相应单位本征向量 $u_l$，令
$$
                   \rho_{l,n}=2/\sqrt{\lambda_l},\qquad
                   v_{l,n}=D^{1/2}u_l/\sqrt{\lambda_l}.
$$
因 $D$ 在 $A$ 的核上为零，故
$$
  \frac{P_n(t,h s/2)}{P_n(t,0)}
       =\det\left(I+s\,\frac h2 D^{1/2}(I+t A)^{-1}D^{1/2}\right),
    \qquad
   \frac h2 D^{1/2}(I+t A)^{-1}D^{1/2}
       =\sum_l\frac{2h}{\rho_{l,n}^2+h^2}v_{l,n}v_{l,n}^{\mathsf T}.
                                                                    \tag{4}
$$
右端所有向量与 $h$ 无关。

## 极限与尾部

一般非负 $a,b$ 时，可先按 $a+\epsilon b$ 替换 $a$，选对角逼近列使原来的 $P(t,w)$ 仍是紧集一致极限。上述 $C$ 可以随逼近而变。$Z$ 是指数型整函数，偶性给出 $Z(h)=\prod_l(1+h^2/\rho_l^2)$。正方差和实轴上至多指数增长、至少按某个正指数增长，排除只有有限个零点。在 (4) 中按 $\rho_{l,n}$ 从小到大排列，每个固定序号的极限是 $\rho_l$。另有
$$
       \sum_l 2\|v_{l,n}\|^2/\rho_{l,n}^2
                          =\tfrac12\partial_w P_n(0,0)
$$
一致有界。于是取子列使每个固定有限段的 Gram 阵收敛，由极限正半定阵构造同时的 $v_l$。以 $\eta$ 记上式总和的极限减去 $\sum_l 2\|v_l\|^2/\rho_l^2$，有 $\eta\ge0$。取 (4) 在 $s=0$ 的导数，得到
$$
          c_1(h)=\eta h+\sum_l\frac{2h}{\rho_l^2+h^2}\|v_l\|^2 .
$$
事实上在 $\rho_{l,n}\ge R$ 的尾部，把分母里的 $h^2$ 去掉只损失 $O(h^3/R^2)$。$c_1(h)\le\sum b_i$ 对所有 $h>0$ 成立，故 $\eta=0$。因此 (4) 正半定阵的迹的尾部可一致略去，在每个有限段用 Gram 阵收敛。由行列式的主子式和或迹范数连续性，得到 (1)。展开这些秩一项的 Gram 子式，并乘回 $Z(h)$ 即得 (2)。

## 加权位置的单调性

给每个位置暂置独立正变量 $w_l$，令 $B=\sum_l w_l v_l v_l^{\mathsf T}$。则
$$
     p_{k,l}=\partial_{\log w_l}\log e_k(B)
$$
在 $w_l=2h/(\rho_l^2+h^2)$ 时恰为上述概率。$e_k(B)/e_{k-1}(B)$ 按正半定序不减。确实只须看本征值的逐项增加，任一坐标外的初等对称式记为 $e_j^*$，对这一坐标求导的分子就是 $(e_{k-1}^*)^2-e_k^* e_{k-2}^*\ge0$。采用 Newton 不等式，并令 $e_{-1}^*=0$。无限维可用主子式有限段极限。故 $p_{k,l}\ge p_{k-1,l}$。两条和式直接用 $|I|=k$ 和 $p_{k,l}\le1$。各项对 $\log h$ 的导数可逐项求，因为每个因子的对数导数至多为一。于是得到 (3)，最后用 $Z$ 的零点乘积。

## 二次比的精确判据

令 $M=c_1(h)$，$H=B(h)/M$。略去 $v_l=0$，写 $P_l=v_l v_l^{\mathsf T}/\|v_l\|^2$。则 $H=\sum_l p_{1,l}P_l$，$c_2=M^2-\operatorname{tr}B(h)^2$。有
$$
  \boxed{\quad
       \frac{h}{M}\,\partial_h\!\left(\frac{c_2}M\right)
         =\sum_l p_{1,l}
           \frac{\rho_l^2-h^2}{\rho_l^2+h^2}
                                 \|P_l-H\|_{\rm HS}^2 .
         \quad}                                                     \tag{5}
$$
确实 $c_2/M=\operatorname{tr}B-\operatorname{tr}(B^2)/\operatorname{tr}B$，各秩一项取导后相应系数是 $1-2\operatorname{tr}(P_l H)+\operatorname{tr}(H^2)$。$a$ 为常量一、图传递且 $b=e_i$ 时，$p_{1,l}$ 在同一 $\rho$ 的组内求和恰为该组 $2h/(\rho^2+h^2)$ 乘重数再除以 $V M$，由 $V M=Z'/Z$ 及部分分式得到。故在传递图上不带平方距离权的 (5) 右端非负，这只是总磁化的场单调性。在 $h>\rho_1$ 时，有平方距离权后的符号仍未证明。圆周单点的任意场部分见[共端定向](../thermal/terminal.md)，直接改变被测点场的全分量版本见[一个端点](direct.md)。
