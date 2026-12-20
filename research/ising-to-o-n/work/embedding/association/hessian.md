# 混号场的协方差序与单位球表示

在有限铁磁 Ising 图上用 $Z(a)$ 记实外场 $a$ 的配分，用 $m(a),G(a),C(a)$ 分别记符号均值、未截断二点和协方差矩阵。沿用[两侧比较](sandwich.md)的约定，$H_i\ge |h_i|$。则
$$
   \boxed{\quad
     \frac{Z(h+b)Z(h-b)}{Z(h)^2}
      \ \ge\ \frac{Z(H+b)Z(H-b)}{Z(H)^2}
           \quad\text{对任意实向量 }b,\qquad
                       C(h)\succeq C(H).
          \quad}                                                      \tag{1}
$$
$\succeq$ 指半正定序，允许在所有格点上同时用带符号的线性组合检验。这里没有要求 $h$ 与 $H$ 具有相同支撑。

## 两个鬼点间的作用

取 $u=(H+h)/2,v=(H-h)/2$，二者均逐项非负。定义
$$
 T(b)=\log\frac{Z(b+u+v)Z(b-u-v)}
                      {Z(b+u-v)Z(b-u+v)} .
$$
添一个鬼点 $g$，以耦合 $u_i$ 连接 $g$ 和各旧点。旧点上取两组场 $b\pm v$，鬼点上取同一个实场 $t$。此时鬼点均值分别是
$$
  \tanh(t+a_\pm),\qquad
     a_\pm=\tfrac12\log\frac{Z(b+u\pm v)}{Z(b-u\pm v)} .
$$
取 $t=-(a_++a_-)/2$。两个均值之差就是 $2\tanh(T(b)/4)$。由 [Ding、Song、Sun 定理 1.1](https://arxiv.org/pdf/2107.09243#page=2)，此差至多为共同背景 $(b,t)$ 完全去掉时的差。无背景时由反号对称 $a_+=-a_-$，故
$$
                           T(b)\le T(0).
$$
改写这一步即得 (1) 的第一式。对 $b=sf$ 取对数并在 $s=0$ 处求二阶导，得第二式。此证明与[分离集逐点估计](gate.md)使用同一条 Ising 外场定理。这里调节鬼点共同场是为了保留精确的交比。

设现在是任意局部有限图上的零场 Ising 规格，$P$ 为正边界极限，$K$ 为任一 Gibbs 态。则对有限支撑实 $b$，
$$
      K(e^{b\cdot\sigma})K(e^{-b\cdot\sigma})
         \ge P(e^{b\cdot\sigma})P(e^{-b\cdot\sigma}),
         \qquad C_K\succeq C_P .                                    \tag{2}
$$
事实上，在任何包含所读点的盒中，任意固定外符号给出的场都被全正外符号的场按绝对值逐点支配。先用 (1)，在 $K$ 下对外符号积分。左侧两个条件期望之积开根号后再平均，由 Cauchy–Schwarz 至多为两个平均之积的平方根。右侧确定。送盒到无穷，再对 $b$ 求二阶导即得 (2)。无需假设 $K$ 极端。

## 单位球与两点差

记 $M_i=P\sigma_i,m_i=K\sigma_i$，只读 $M_i>0$ 的点。置
$$
 z_i=m_i/M_i,\qquad
 E_{ij}=\frac{C_K(i,j)-C_P(i,j)}{M_iM_j},\qquad
 \Delta_{ij}=G_P(i,j)-G_K(i,j).
$$
由 (2)，$E$ 是某个实 Hilbert 空间中一族向量 $e_i$ 的 Gram 矩阵。取 $p_i=(z_i,e_i)$，则
$$
 \boxed{\quad
  \|p_i\|=1,\qquad U_{ij}=p_i\cdot p_j=1-\frac{\Delta_{ij}}{M_iM_j},
  \qquad |z_i-z_j|\le\frac12\|p_i-p_j\|^2 .
       \quad}                                                       \tag{3}
$$
前两式直接展开，末式是[双副本的下界](sandwich.md#两份不同场)，该下界对混合态亦成立。对固定外符号可逼近的 $K$ 另有 $E_{ij}\ge0$，因为有同一出处的逐项上界。此时 $z_i z_j\ge0$ 蕴含 $U_{ij}\ge0$。一般的 $U_{ij}$ 可以为负。

因而 $\Delta_{ij}/(M_iM_j)$ 是条件负定核。具体地，对有限支撑 $f$ 且 $\sum_i f_i=0$，
$$
     -\sum_{ij} f_i f_j\frac{\Delta_{ij}}{M_iM_j}
        =\Big\|\sum_i f_i p_i\Big\|^2\ge\Big|\sum_i f_i z_i\Big|^2 .
$$
沿任意有限链 $i_0,\dots,i_l$ 还可将 (3) 直接相加，
$$
   |z_{i_l}-z_{i_0}|
      \le\tfrac12\sum_{k<l}\|p_{i_k}-p_{i_{k+1}}\|^2 .
$$

## 两色力矩的向量读数

在[两色条件符号](split.md)中，给定振幅和符号尾后，第一色用 $p_i,M_i$，第二色同样定义 $q_i,N_i$。仍用 $X_i=r_i\sigma_i,Y_i=u_i\tau_i$。任取有限支撑实矩阵 $B=(B_{ij})$，令 $D_{ij}=r_i B_{ij}u_j$。定义两矩阵 $A_{ij}=M_iM_j(p_i\cdot p_j), F_{ij}=N_iN_j(q_i\cdot q_j)$，记两个正边界核的协方差为 $C_X,C_Y$。则
$$
 \begin{aligned}
 \eta\!\left[\left(\sum B_{ij}X_iY_j\right)^2\mid\mathcal H\right]
   &=\Big\|\sum D_{ij} M_i N_j p_i\otimes q_j\Big\|^2\\
   &\quad+\operatorname{tr}(D^{\mathsf T}C_X D F)
           +\operatorname{tr}(D^{\mathsf T}A D C_Y)
           +\operatorname{tr}(D^{\mathsf T}C_X D C_Y).
 \end{aligned}                                                       \tag{4}
$$
确实两份完整二点矩阵分别等于 $A+C_X,F+C_Y$。条件独立给出 (4)。右侧四项均非负。首项向量在两个标量坐标上的分量恰是该读数的条件均值。所有范数均可由有限矩阵的条目读出，无须选择关于环境可测的向量代表。

特别取 $B_{ij}=\beta(f_j-f_i)\mathbf1_{i\sim j}$，$f$ 为有限支撑实函数。将 (4) 对 $\eta$ 积分，左端由原 XY 模型的二阶角分部积分等于
$$
              \beta\sum_{\{i,j\}}\mathbf1_{i\sim j}(f_j-f_i)^2\eta(s_i\cdot s_j).
$$
因此若想将首项改用[共同网络](logarithm.md)的能量控制，可以利用后面三个精确减项。其中只含正边界协方差的最后一项不读实际条件核。

## 随振幅转动的两点方程

以下用[角导数和互伴随算子](adjoint.md)的记号，假设两色正边界均值处处正。固定 $j$，让 $A_X$ 作用在第一下标 $i$ 上。对 $i=j$ 也有
$$
 \boxed{\begin{aligned}
    \big[A_X(\Delta_{\cdot j}/M_\cdot)\big]_i
        &= v_i D_i^X G_P(i,j)/M_i,\\
    (A_X U_{\cdot j})_i
        &=v_i\left[(1-U_{ij})\partial_i\log M_j
              - D_i^X\frac{C_P(i,j)}{M_iM_j}\right]\le0 .
 \end{aligned}}                                                       \tag{5}
$$
$P,K$ 在这里专指第一色，$D_i^X=V_i^{X,0}-V_i^{X,+}$。第二色交换两根轴并将 $\partial_i$ 换成 $-\partial_i$。

事实上用任意一份核 $s\in\{0,+\}$ 对分子中的 $\sigma_i\sigma_j$ 微分，得到
$$
         (\partial_i+V_i^{X,s})G_s(i,j)
                =-\beta u_i\sum_{l\sim i}r_l G_s(l,j).
$$
这是因为微分所添的 $\sigma_i$ 正好与已有的一枚消去，即使 $j=i$ 也如此。相减再除以 $M_i$，利用相同的单点导数公式即得第一式。用 $U_{ij}=1-\Delta_{ij}/(M_iM_j)$ 和乘积法则得第二式。正边界磁化随第一色各边强度不减，故 $\partial_i M_j\le0$。其余符号由正关联、两点差非负给出。

这里的势本身也有球距离表达，
$$
                v_i D_i^X
      =\frac{M_i^2}2\sum_{l\sim i}a_{il}\|p_i-p_l\|^2 ,
      \qquad a_{il}=\beta u_i N_i r_l M_l .
$$
(5) 是带非负势的单侧不等式。没有由此推出对原振幅律无势的正超调和函数，(4) 也还没有给出两色共同电导上的旋转能量界。
