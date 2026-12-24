# 由实际磁化决定的单端响应比

研究推导，待复核。以下把[原单元的 XY 单端比较](../../../ising-to-o-n/work/non-gaussianity/extension/ratio.md#纵横响应比)推广到任意整数 $N\ge2$，并将直接场换成达到现有磁化所需的单球面场。即使 $h_i=0$，只要该点磁化非零就有严格比例损失；单球面情形取等。

## 有限图

任意有限球面铁磁图，边作用 $J_{ij}s_i\cdot s_j$，加非负纵场 $\sum h_i X_i$，其中 $X_i,Y_i$ 是沿两条正交单位轴的坐标。设
$$
 \begin{gathered}
 d=N-1,\qquad m_i=\langle X_i\rangle,\qquad
 C_{ij}=\operatorname{Cov}(X_i,X_j),\qquad K_{ij}=\langle Y_iY_j\rangle,\\
 u(t)=\frac{I_{N/2}(t)}{I_{N/2-1}(t)},\qquad
 Q(t)=\frac{t u'(t)}{u(t)},\qquad
 u(0)=0,\quad Q(0)=1,\quad t_i=u^{-1}(m_i).
 \end{gathered}
$$
则
$$
       \boxed{\quad |C_{ij}|\le \min(Q(t_i),Q(t_j)) K_{ij},
             \qquad t_i\ge h_i,\quad Q(t_i)\le1-m_i^2 .\quad}           \tag{1}
$$
$i,j$ 允许相同。非负场假设用于比较实际均值与单球面均值。这里仍未证明 $C_{ij}\ge0$。

### 单球面

记 $\omega_N$ 为单位球面上一个坐标 $x$ 的先验，$\rho_t$ 为乘 $e^{tx}$ 再归一的概率，$u(t)$ 为其均值。由方差严格正及大场集中，$u$ 从 $0$ 严格增加到 $1$。由[单边微分式及 (5)](bethe.md#单边比值的两个差分)，
$$
  u'=1-u^2-du/t,\qquad Q=t(1/u-u)-d\le1-u^2,\qquad
  Q'=1/u-u-Q(1/u+u).
$$
故
$$
                       -u\ \le\ (\log Q)'<0\qquad(t>0).               \tag{2}
$$
左式等价于 $Q\le1-u^2$。右式等价于 $Q>(1-u^2)/(1+u^2)$，在零点附近由 $Q=1-2t^2/[N(N+2)]+O(t^4)$ 成立，首次相等时 $Q'=0$ 而右侧严格下降。

对 $\nu\propto e^{h x}\prod_l (1+b_l^2+2b_l x)\,\omega_N$，$h\ge0,\ b_l>0$，设
$$
       c=\mathbb E_\nu x,\quad a=\operatorname{Var}_\nu x,\quad
                      t=u^{-1}(c).
$$
则 $t\ge h$，且
$$
       a\le u'(t),\qquad
             d a/(1-c^2-a)\le Q(t).                                \tag{3}
$$
第一条由乘积权递增。固定均值后，$\nu$ 对 $\rho_t$ 的密度对数凹，于是两律的差在某个中间区间 $[\alpha,\beta]$ 上非负，两端非正。用 $(x-\alpha)(x-\beta)$ 积分得方差界。方差比值随 $a$ 增加，故只须代入 $\rho_t$，再用 $1-\mathbb E_{\rho_t}x^2=du(t)/t$。

关键加强如下。若另乘 $1+b^2+2bx$ 并归一，新均值 $y$ 及旧均值 $c$ 满足
$$
 \boxed{\qquad
      \frac{|1-b^2|}{1+b^2+2bc} Q(t)\ \le\ Q(u^{-1}(y)) .\qquad}      \tag{4}
$$
$b=1$ 时显然。其余情形取 $\tanh s=2b/(1+b^2)$。记 $D(v)=\cosh v+c\sinh v$，$z(v)=D'(v)/D(v)$。那么
$$
  y=c+a\sinh s/D(s),\qquad
       z'=1-z^2,\qquad z(0)=c,\qquad z(v)\ge u(t+v)
                          \quad(v\ge0).
$$
最后一条用 $u'\le1-u^2$。又 $u''+2uu'=-d(u/t)'\ge0$，故
$$
      u'(t+v)\ge u'(t)\exp\left(-2\int_0^v u(t+w)\,dw\right)
                                \ge a/D(v)^2 .
$$
对 $v$ 积分得 $y\le u(t+s)$，因为 $(\sinh v/D(v))'=1/D(v)^2$。由 (2)，
$$
 Q(u^{-1}(y))\ge Q(t+s)\ge Q(t)\exp\left(-\int_0^s z(v)\,dv\right)
                 =Q(t)/D(s) ,
$$
这就是 (4)。

### 条件均值的正极点分解

固定 $s_i=x e_X+\sqrt{1-x^2}\,e_Y$，记 $z=x+\mathrm i\sqrt{1-x^2}$，$r=1/z$。暂去掉 $e^{h_i x}$。对内点 $a\ne i$ 写 $z_a=X_a+\mathrm iY_a$，对 $j\ne i$ 另插入 $e^{w z_j}$。其余场和连接到 $i$ 的作用成为
$$
 p_a z_a+q_a\bar z_a,\qquad
        p_a=\tfrac12(h_a+J_{ia}r)+w\mathbf1_{a=j},
      \qquad q_a=\tfrac12(h_a+J_{ia}/r).
$$
因此有 Laurent 多项式逼近 $F_n(r,w)$，清除负幂后是二元实稳定多项式，系数非负。这一步用[两荷源稳定逼近](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)。在 $r,w$ 同在上半平面时，$p_a$ 落在闭上半平面，$q_a$ 在闭下半平面。用两侧总次数平衡同时换为 $-\mathrm i p_a,\mathrm i q_a$，即可应用右半平面无零性。边界位置可先对 $p_a,q_a$ 各加 $\pm\mathrm i\varepsilon$ 后取极限，非零常数项排除恒零。零场反射使 $F_n(r,0)$ 关于 $r\leftrightarrow1/r$ 对称，具体地在所引球面近似中取两侧相同的无偏边算子，交换二源保持各步表达式。紧集一致收敛包括在单位圆上对 $w$ 的固定阶导数收敛。

略去充分小的下标后 $F_n(r,0)$ 在单位圆严格正。因此它是正常数乘若干 $1+b^2+2bx$ 的积，因为非零根为倒数配对的负实根。又
$$
              m_n(r)=\partial_w\log F_n(r,0)
$$
是 $1,z$ 和 $f_b(z)=1/(r+b)=(z+b)/(1+b^2+2b x)$ 的非负线性组合，各 $b>0$ 在边缘上有对应的因子。这也可直接由上半平面性质看到。固定上半平面的 $r$，$w$ 的根虚部非正，故 $m_n(r)$ 虚部非正。实有理函数的每个实极点均只能是简单极点且留数非负，非负实轴上 $m_n$ 非负，故多项式部分只能是非负常数。$r=0$ 的极点给 $z$。$j=i$ 时直接取 $m_n=z$。

在极限，$m_n$ 给定 $s_i$ 时的条件均值 $\langle z_j\mid s_i\rangle$。由绕 $X$ 轴的对称性，恢复 $e^{h_i x}$ 后，对纵向协方差和横向二点只须比较
$$
    \operatorname{Cov}(x,\Re m_n),\qquad
                  \frac1d\mathbb E[\sqrt{1-x^2}\,\Im m_n].
$$
这里 $x$ 的分布正比于 $e^{h_i x} F_n(r,0)\,\omega_N$。有限近似本身无须给出全部分量上的联合概率。

常数不给贡献，$z$ 项由 (3) 得到。对 $f_b$，去掉边缘上一枚对应的因子，归一后用 (3) 中的 $\nu,c,a$ 记号，记 $M=1+b^2+2bc$。则上述两个量分别为
$$
                  (1-b^2)a/M^2,\qquad (1-c^2-a)/(d M).
$$
所以由 (3)、(4)，前者绝对值不超过后者乘以 $Q(u^{-1}(y))$，其中 $y$ 恰是带全体因子的均值。求和并传入极限即得 (1)。

## 零场核的下界

回到任意零场图，沿用[全图 Bethe 符号](bethe.md#结论)。可在任一边独立选择
$$
        k_{xi}\le \widetilde k_{xi}
            \le \frac{J_{xi}}{d+Q(u^{-1}(G_{xi}))},
       \qquad k_{xi}=\frac{u(J_{xi})}{1-u(J_{xi})^2}
                         =\frac{J_{xi}}{d+Q(J_{xi})}.
$$
区间非空由 (1) 固定 $s_x$ 后得到。取对称选择，定义
$$
      L_{xx}=1+\sum_i\widetilde k_{xi}G_{xi},\qquad
      L_{xi}=-\widetilde k_{xi}\quad (x\ne i).
$$
任意边强下均有
$$
 \boxed{\quad LG\ge I,\quad L\succ0,\quad G\ge L^{-1}\ \text{逐项},
                           \qquad (G^{-1})_{xx}\ge L_{xx} .\quad}        \tag{5}
$$
尤其取 $\widetilde k=k$ 时，$M=I-PG$ 有 $0\le M\le\operatorname{diag}(M_{xx})G$ 逐项。

事实上，固定 $s_x=e_X$，剩余点有 $h_i=J_{xi}$。去掉 $x$ 的指标集记为 $I_x$，$m_i=G_{xi}$，则
$$
  R=G_{I_x I_x}-m m^{\mathsf T}=C+dK\ge0\ \text{逐项},
       \qquad R\widetilde k\le K h=m .
$$
最后等式用全体自旋在 $X,Y$ 平面同转的分部积分。代入即得 $LG\ge I$。$L$ 非对角非正，$L(G\mathbf 1)\ge\mathbf 1$，故用该正向量作对角合同变换即得严格对角占优，$L\succ0$ 且 $L^{-1}$ 逐项非负。左乘 $LG\ge I$ 得逐项下界。由 Schur 补，
$$
      (G^{-1})_{xx}=1+m^{\mathsf T}R^{-1}m
       \ge 1+2m^{\mathsf T}\widetilde k-\widetilde k^{\mathsf T}R\widetilde k
       \ge L_{xx}.
$$
这里没有断言 $G\succeq L^{-1}$。

例如三维环面令 $g$ 为最近邻点积均值，$\widetilde k=\beta/(d+Q(u^{-1}(g)))$。则
$$
             \chi_L\ge [1-6\widetilde k (1-g)]^{-1},
         \qquad 1-6\widetilde k(1-g)>0 .
$$
这个方向给出内部能量的限制，仍不能由此推出有序的温区是上区间。
