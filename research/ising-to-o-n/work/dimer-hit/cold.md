# 低温逆二点函数的首个修正与电流支撑

固定有限连通图、正边权 $J$，指数为 $\beta\sum_{ij}J_{ij}s_i\cdot s_j$，每条无向边计一次。取 $N=d+1\ge2$，单位球面先验，零场。记 $t=1/\beta$，$K_{ij}=g_{ij}/N$，其中 $g_{ij}=\langle s_i\cdot s_j\rangle$。取不同点 $p,q$，原来可以没有该边。用 $E=(e_p,e_q)$，$g=g_{pq}$，定义
$$
 \begin{aligned}
    Y^{pq}
       &= t\,\partial_{J_{pq}}K^{-1}+e_p e_q^{\mathsf T}
                                           +e_q e_p^{\mathsf T},\\
    B^{pq}
       &=Y^{pq}-\frac{g(N+1)}{N^2-g^2}\,
              E\begin{pmatrix}N&-g\\-g&N\end{pmatrix}E^{\mathsf T}.
 \end{aligned}                                                       \tag{1}
$$
这里 $Y^{pq}$ 对实际强度 $\beta J_{pq}$ 求导，$B^{pq}\succeq0$ 是[增广混合比较 (7)](glue.md#等价的二点端部修正)。

## 结果

给 $J$ 作电导，从 $q$ 向 $p$ 通单位电流，记电势为 $h$，取 $h_p=0$。则
$$
  w_{ij}=J_{ij}(h_i-h_j)^2,\quad b_i=\sum_j w_{ij},\quad
                 R=h_q=\sum_{i<j} w_{ij}>0,\qquad \sum_i b_i=2R.
$$
这里 $b_i$ 是各点相邻边的总耗散。记 $I=\{i:b_i>0\}$。低温时有展开
$$
                  B^{pq}= \frac{Nt}{d}\,\mathcal B+O(t^2) .           \tag{2}
$$
当 $N\ge3$ 时，$\mathcal B\succeq0$，且其核恰由支撑在 $I$ 外的列组成。下面给出 $\mathcal B$ 的精确平方和，其中一个加权方差的系数是 $(N-3)/2$。这个分量数门槛与[热核环的端部差分](cycle-limit.md)相同。

因此，对每个固定图和固定电导，当 $N\ge3$ 且每一点都位于一条电势差非零的边上时，充分低温下 $B^{pq}\succ0$。更一般地，只需所有能被某条简单 $p$ 到 $q$ 路径访问的顶点都属于 $I$。此时 $B^{pq}$ 在这些点上严格正定，其余行列恒零。的确，接在割点外的图不影响任何本侧读数，由[割点可加式 (5)](direct.md#割点的精确消去)可将它们逐一去掉。若原来没有 $pq$ 边，可先为求导额外加入该边，将相关块取为包含额外边的无割点块。

最后这个条件对固定图的泛型正电导同时在所有 $p,q$ 上成立。对每条能被一条简单 $p$ 到 $q$ 路径使用的边，都可把路径电导取一，路径外电导取为共同小数，使该边电流非零。这可由最大值原理看出，电势在零与有效电阻之间，有效电阻至多为路径长度，故路径外电流趋零，而路径上各电流趋于一。各条电流是电导的有理函数。因此只须排除有限个非零多项式的零集。由[两键夹逼](direct.md#结论)，这给出泛型固定图充分低温下的两键正关联及上下界。温度阈值可依赖整个有限图和所取电导。

## 一阶高斯展开

以下令 $L$ 为去掉 $p$ 行列的接地图 Laplace 矩阵，$G=L^{-1}$，故 $h=G e_q$，在 $p$ 处按零延拓。记 $\rho_i=G_{ii}$。用旋转不变性把 $s_p$ 固定为北极，其余点在北极附近写作
$$
                s_i=(\sqrt t\,x_i,\sqrt{1-t|x_i|^2}),
                   \qquad x_i\in\mathbb R^d,\quad x_p=0.
$$
零阶律为 $d$ 列独立、单列协方差 $G$ 的中心高斯。除去归一化，第一阶重权为 $1+t V$，其中
$$
          V=\tfrac12\sum_{i\ne p}|x_i|^2
                 -\tfrac18\sum_{i<j}J_{ij}(|x_i|^2-|x_j|^2)^2 .      \tag{3}
$$
第一项来自球面积元，第二项来自最后一根坐标的平方差。

这里及下文取固定图，渐近展开可在任意固定阶多项式矩下计算，并可对 $J_{pq}$ 求一次导数，余项阶数不变。具体地，先扣去全对齐作用的常数，连通性保证北极邻域外有固定的正能量差。即使 $J_{pq}$ 在零附近略取负，路径上的平方差仍可由原有连通边控制，所以局部一致能隙保留。对邻域内的 $x$ 可再切到 $|x|\le t^{-1/12}$，其余部分用统一高斯尾界，包括微分产生的多项式因子。切下部分对平方根、面积元及指数作带余项展开，误差由高斯乘固定次多项式控制。由此得到上述逐阶求积与微分。

以 $A=(g_{ij})$ 表示点积矩阵，记 $m=A_{-p,p}$。令 $\circ$ 表示逐项乘法。由 (3)，有
$$
 \begin{aligned}
      m&=\mathbf1-\tfrac{dt}{2}\rho+O(t^2),\\
      A_{-p,-p}-mm^{\mathsf T}
          &=d t G+d t^2\left(G H G+\tfrac12 G\circ G\right)+O(t^3),\\
      H&=I_{\rm mat}-L\circ G-\tfrac d2\operatorname{diag}(L\rho).
 \end{aligned}                                                       \tag{4}
$$
事实上前 $d$ 个坐标给 $t\langle x_i\cdot x_j\rangle$。其一阶修正用两次高斯分部给 $d G H G$，其中 $H_{ij}$ 是 $\mathbb E_0[\nabla_{x_i}\cdot\nabla_{x_j}V]/d$。逐边对 (3) 微分，异点项为 $J_{ij}G_{ij}$，对角元为 $1-L_{ii}G_{ii}-(d/2)(L\rho)_i$，正是上式。最后一坐标在减去均值后给
$t^2\operatorname{Cov}_0(|x_i|^2,|x_j|^2)/4=d t^2 G_{ij}^2/2$。

取任意实列 $v$，记 $\xi_i=v_i-v_p$，矩阵运算中略去 $p$ 坐标。对 (4) 作分块求逆，得到
$$
   \frac1N v^{\mathsf T}K^{-1}v
      =v_p^2+\frac1{dt}\xi^{\mathsf T}L\xi
       +\frac1d\left[
           d v_p \xi^{\mathsf T}L\rho
           -\xi^{\mathsf T}\left(H+\tfrac12 L(G\circ G)L\right)\xi
                          \right]+O(t)|v|^2 .                          \tag{5}
$$

## 电势的交换子

下文点表示 $\partial_{J_{pq}}$，先不乘 $t$。写 $D_h=\operatorname{diag}(h)$，
$$
      W=D_h L-L D_h,\qquad
      u=(v_p+v_q)/2,\quad l_i=v_i-u,\quad
                           m_b=\sum_i b_i l_i .
$$
$u,l_i,m_b$ 中包括原来的 $p$ 点。记
$$
       s=L(h\circ h),\qquad w=R e_q-s.
$$
则
$$
 \begin{gathered}
   \dot L=e_q e_q^{\mathsf T},\qquad
   \dot G=-hh^{\mathsf T},\qquad
   (L\rho)^{\displaystyle\cdot}=w,\qquad
   w_i=b_i-R\mathbf1_{i=q}\quad (i\ne p),\\
              w^{\mathsf T}\xi=m_b,\qquad
              h^{\mathsf T} W\xi=-m_b .                              \tag{6}
 \end{gathered}
$$
第一行用到 $L(h\circ h)=2R e_q-b$，即平方的离散乘法公式。第二行用 $\sum b_i=2R$ 和 $L h=e_q$。

对 (5) 方括号中的矩阵求导，
$$
 \begin{aligned}
    \dot H&=-R e_q e_q^{\mathsf T}+D_h L D_h
                                  -\tfrac d2\operatorname{diag}(w),\\
  \tfrac12 \partial_{J_{pq}}\big(L(G\circ G)L\big)
            &=\tfrac12(e_q s^{\mathsf T}+s e_q^{\mathsf T})
                                  -L D_h G D_h L .
 \end{aligned}
$$
还可直接展开 $D_h L\xi=L D_h\xi+W\xi$ 得到
$$
 \begin{aligned}
    \xi^{\mathsf T}(L D_h G D_h L-D_h L D_h)\xi
       &=(W\xi)^{\mathsf T}G(W\xi)
                  -2\sum_{i<j}w_{ij}\xi_i\xi_j\\
       &=(W\xi)^{\mathsf T}G(W\xi)
                 +\sum_{i<j} w_{ij}(v_i-v_j)^2-\sum_i b_i\xi_i^2 .
 \end{aligned}                                                       \tag{7}
$$
确实交叉项 $2(D_h\xi)^{\mathsf T}W\xi$ 的对称矩阵元是
$(h_i-h_j)^2 L_{ij}$。将各式代入，(5) 方括号的导数为
$$
       (W\xi)^{\mathsf T}G(W\xi)+\sum_{i<j} w_{ij}(v_i-v_j)^2
       +\left(\tfrac d2-1\right)\sum_i b_i\xi_i^2
         +(d v_p+\xi_q)m_b-\tfrac d2 R\,\xi_q^2 .                     \tag{8}
$$

## 平方和

(5) 给出 $Y^{pq}$ 的零阶项，它仅在 $p,q$ 行列非零，子矩阵为
$$
                   \frac1d\begin{pmatrix}N&-1\\-1&N\end{pmatrix}.
$$
这正是 (1) 中局部修正在 $g=1$ 时的值。因 $g=1-d t R/2+O(t^2)$，按正负对称方向对角化该修正可见，(2) 中的二次型等于 (8) 再加
$$
                  \frac{d^2 R}{d+2}u^2+\frac{d+2}{4}R\,\xi_q^2 .
$$
代入 $\xi_i=l_i+\xi_q/2$，$v_p=u-\xi_q/2$，整理为
$$
 \boxed{\begin{aligned}
 v^{\mathsf T}\mathcal B v
   ={}&\sum_{i<j} w_{ij}(v_i-v_j)^2
            +\left[(W\xi)^{\mathsf T}G(W\xi)-m_b^2/R\right]\\
     &+\frac{d-2}{2}\left[\sum_i b_i l_i^2-\frac{m_b^2}{2R}\right]
              +\frac{d^2 R}{d+2}
                      \left(u+\frac{d+2}{2d R}m_b\right)^2 .
 \end{aligned}}                                                      \tag{9}
$$
第一行方括号非负，由 (6) 及 $h^{\mathsf T}Lh=R$ 用 Cauchy 不等式。第二行方括号是未归一的加权方差。因此 $d\ge2$ 时各项非负。

若二次型消失，则 $v$ 在所有非零电流边上取相同值。事实上把这些边沿电势严格下降方向定向，除 $q,p$ 外各点电流守恒，每条非零边都包含在一条这样的 $q$ 到 $p$ 路径中。因此 $v$ 在 $I$ 上为同一常数 $u$，此时 $m_b=0$，最后的平方迫使 $u=0$。反过来，当 $v$ 在 $I$ 上全零时，$W\xi=0$，因为交换子也只在非零压降边上有非零元。由此得到核的精确描述，并证得先前的低温结论。

若对称性等原因造成某个顶点在一条简单 $p$ 到 $q$ 路径上，但相邻电势差全部为零，(9) 在该点方向没有严格余量。不能仅据这个一阶式排除高阶变号。
