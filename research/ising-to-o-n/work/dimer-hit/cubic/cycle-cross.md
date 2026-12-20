# 四点交错的单环正关联

## 定理

取整数 $N\ge3$。在[单环的两端替代图](cycle.md#不交错的两个点对)上，选取沿环依次出现的四个互异标记顶点 $p,i,q,j$。则
$$
                  \boxed{\quad
                  \operatorname{Cov}(C_{pq},C_{ij})\ge0 .
                  \quad}                                             \tag{1}
$$
若四段均由正强度路径连通，不等式严格。这里每段可以是任意两端铁磁网络，相邻两段只共用标记端点，对边的两段没有公共内点。这与[不交错情形](cycle.md)合用，给出此图类中标记顶点之间任意两个点积的正关联。本文只证明符号，未证明整个[逆二点导数矩阵](../direct.md)半正定。

记 $z(e,f)=(1+e\cdot f)/2$。证明先把每段角权换成单幂 $z^{k}$，再允许每条边有任意非负系数的收敛幂展开。原模型的四段角权由[角核的非负展开](../../longitudinal-zero/terminal.md)属于后者。

## 两条单幂边的条件均值

令 $\gamma=(N-1)/2$，$a,b$ 为非负整数。对固定单位向量 $e,f$，用 $z=z(e,f)$，写
$$
         K(z)=\int z(e,s)^a z(s,f)^b\,d\sigma(s),
$$
其中 $\sigma$ 是单位球面均匀概率。直接计算得
$$
 K(z)=\frac{(\gamma)_a(\gamma)_b}{(2\gamma)_{a+b}}
       \sum_{k=0}^{\min(a,b)}
              \frac{a^{\underline k} b^{\underline k}}{(\gamma)_k k!}\,z^k .
                                                                     \tag{2}
$$
括号表示上升阶乘，带下划线的幂表示下降阶乘。

确实，对充分小的实参数 $l,r$，
$$
 \begin{aligned}
  \int(1-l z(e,s)-r z(s,f))^{-2\gamma}\,d\sigma(s)
                =[(1-l)(1-r)-lr z]^{-\gamma}.
 \end{aligned}
$$
左边为 $A=1-(l+r)/2,\ B=(l e+r f)/2$ 时的
$\int(A-B\cdot s)^{-2\gamma}\,d\sigma(s)=(A^2-|B|^2)^{-\gamma}$。后者把 $(1+B\cdot s/|B|)/2$ 的对称 Beta 密度代入，或直接按幂展开即可。右边先对 $lr z$ 展开，再取 $l^a r^b$ 系数，得到 (2)。

按被积权归一化，记中间自旋的均值为 $m_{ab}(e,f)$。设
$$
          A=a+b,\qquad u=(1-z)K'/K,\qquad
          H=A+2u,\qquad D=a-b .
$$
有
$$
 m_{ab}=\frac{(a+u)e+(b+u)f}{A+2\gamma}
       =\frac{H}{A+2\gamma}\frac{e+f}{2}
           +\frac{D}{A+2\gamma}\frac{e-f}{2}.                       \tag{3}
$$
证明时写 $W=z(e,s)^a z(s,f)^b$。球面分部积分给
$(N-1)\int s W\,d\sigma=\int\nabla_{\mathbb S,s} W\,d\sigma$。右侧第一因子的贡献是
$$
 a\int\frac{e-(e\cdot s)s}{1+e\cdot s}W\,d\sigma
          =a e K+\nabla_{\mathbb S,e}K-a K m_{ab},
$$
因为分式等于 $(e+s)/(1+e\cdot s)-s$。$a=0$ 时按零项解释。第二因子同理，两个角导数相加为 $(1-z)(e+f)K'$。代入即得 (3)。

## 条件均值的长度随端点靠近而增加

关键的一元不等式是
$$
                         H^2+2zHH'\ge D^2,\qquad 0\le z\le1 .        \tag{4}
$$
当 $ab>0$ 时，在 $0<z<1$ 严格。它等价于 $|m_{ab}|^2$ 对 $z$ 不减。

若 $ab=0$，(2) 给 $u=0$，结论成立。以下设 $ab>0$。记
$P=(a+u)(b+u)$、$Q=u(u+A+\gamma)$。由 (2) 的相邻系数比，
$$
       z(1-z)K''+[\gamma+(A-1)z]K'-ab K=0.
$$
所以 $z u'=P-Q/(1-z)$。又 $H^2-D^2=4P$，$P'=Hu'$，故只需证明
$$
                B=(zP)'=P+z H u'=(1+H)P-\frac{H Q}{1-z}\ge0 .
$$
$B(0)>0$。若在 $0<z<1$ 有零点，此处
$z u'=-P/H,\ Q/(1-z)=(1+H)P/H$。用 $dP/du=H$、$dQ/du=H+\gamma$，对 $B$ 的末式求导并代入，
$$
 \begin{aligned}
 z B'
  &=\left(2P+(1+H)H-\frac{2Q+H(H+\gamma)}{1-z}\right)
        \left(-\frac P H\right)
               -\frac{z H Q}{(1-z)^2}\\
  &=P\left(\frac{2P}{H^2}+\frac{\gamma-1}{1-z}\right)>0 .
 \end{aligned}
$$
这里用到 $N\ge3$。第一次从正值到零不可能有严格正导数，故 (4) 成立。

## 单幂模型中的交错比较

在四条边上固定幂次，给定 $s_p=e,\ s_q=f$，另两个自旋独立。对两份 (3) 分别添下标 $1,2$，则条件点积的均值乘 $(A_1+2\gamma)(A_2+2\gamma)$ 为
$$
                  zH_1 H_2+(1-z)D_1D_2.
$$
若某个 $A_i=0$，它恒为零。否则 $H_1,H_2>0$，而
$$
 \begin{aligned}
     (zH_1 H_2)'
       &=\frac{H_2}{2H_1}(H_1^2+2zH_1H_1')
           +\frac{H_1}{2H_2}(H_2^2+2zH_2H_2')\\
       &\ge\frac{H_2 D_1^2}{2H_1}+\frac{H_1D_2^2}{2H_2}
        \ge |D_1D_2|.
 \end{aligned}
$$
所以条件均值随 $z$ 不减。与 $C_{pq}=2z-1$ 取协方差得到 (1)。若四个幂次均严格正，则条件均值严格增加，且 $z$ 的律非退化，因而严格正关联。

## 两点读数对每个指数都不减

为把单幂推广到非负混合，还需要控制两点读数随各指数的变化。对非负整数 $k,\ell$，以 $L_\ell(k)$ 表示权 $z^k$ 的未归一球谐特征值。由[单幂次序](series.md#球谐商的另一侧比较)，$L_\ell(k)>0$ 当且仅当 $k\ge\ell$，且 $k\ge\ell$ 时
$$
              L_{\ell+1}(k)/L_\ell(k)=
                           (k-\ell)/(k+N-1+\ell).
$$
所以矩阵 $(L_\ell(k))_{\ell,k\ge0}$ 的按递增行列取出的二阶子式非负，包括端部零元。

固定两条对角线之一，例如 $pq$，改变第一个中间点一侧的指数 $a$。另一侧的两条边固定，由 (2) 得到角权 $K(z)=\sum_m c_m z^m$。$c_m$ 在其正支撑上对数凹，由相邻系数比立即得到。设
$$
           U_\ell=\sum_m L_\ell(m)c_m,\qquad
           V_\ell=\sum_m L_\ell(m)c_{m-1},\qquad c_{-1}=0.
$$
这两列分别是 $K,zK$ 的特征值。因为矩阵 $[c_m,c_{m-1}]$ 的二阶子式非负，按二阶 Cauchy–Binet 公式，$[U_\ell,V_\ell]$ 亦然。这里保留了 $U_\ell=0,\ V_\ell>0$ 的可能性。

记同侧另一条边的指数为 $b$。由两条路径的串接和相乘，
$$
       \langle z(s_p,s_q)\rangle
           =\frac{\sum_\ell d_\ell L_\ell(a)L_\ell(b)V_\ell}
                  {\sum_\ell d_\ell L_\ell(a)L_\ell(b)U_\ell}.
$$
分母严格正。再用一次二阶 Cauchy–Binet，得此比值随 $a$ 不减。其余三指数和另一条对角线完全相同。因此单幂模型中的 $g_{pq}$、$g_{ij}$ 都随四个指数逐坐标不减。


## 对四个指数混合

把四段角权分别写成 $\sum_k w_{E,k} z^k$，各 $w_{E,k}\ge0$，在 $z=1$ 收敛且各段不恒为零。以指数四元组 $\mathbf k$ 作混合，条件自旋律正是单幂模型。其混合概率额外乘单幂配分，故可在指数上再添加一个共同次数 $\ell$，使联合概率正比于
$$
              d_\ell\prod_{E=1}^4 w_{E,k_E} L_\ell(k_E).             \tag{5}
$$
事实上对 $\ell$ 求和正是整环的迹。只需给定指数后独立抽取此辅助次数，不改变原自旋律。

由 (5)，给定 $\ell$ 时，四个指数相互独立，且各指数的条件律随 $\ell$ 随机增加。后一条由 $L_\ell(k)$ 的二阶子式符号及一维求和立即得到。对指数的任意两个有界递增函数，固定 $\ell$ 后的协方差非负，可逐坐标用一维比较。两个条件平均又随 $\ell$ 不减，故指数的无条件协方差也非负。特别将此用于上节的两个单幂两点读数，得到
$$
 \operatorname{Cov}(C_{pq},C_{ij})
  =\mathbb E_{\mathbf k}\operatorname{Cov}_{\mathbf k}(C_{pq},C_{ij})
      +\operatorname{Cov}_{\mathbf k\text{ 的律}}
           \left(g_{pq}(\mathbf k),g_{ij}(\mathbf k)\right)\ge0 .
$$
对四段各连通的原图，每段都有正次幂带严格正权，四条边同时取正次幂的概率为正，第一项于是严格正。至此证毕。
