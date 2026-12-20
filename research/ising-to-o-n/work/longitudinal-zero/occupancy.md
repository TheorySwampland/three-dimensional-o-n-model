# 全纯速度在一组次数上的精确条件均值

沿用[全纯梯度](fock.md)的四分量二分图、源、归一化和算子。这里直接平均给出的显式速度。只保留无场平面的整份次数后，所得速度逐环境在零和一之间，因此只读该平面的全纯测试已有一阶磁化上界。以下还给出在另一平面的导数上补回什么量就能用于未压缩的全纯判据。

## 删去一组次数

记 $p_i=n_{i,x},\ q_i=n_{i,y}$，$\nu_i=p_i+q_i$，将 $E$ 写成
$$
      E_x(x) E_y(y),\qquad
      E_x=\sum_p a_p x^p,\qquad E_y=\sum_q c_q y^q .
$$
系数均非负。令
$$
  W(p,q)=\prod_i \frac{p_i! q_i!}{(p_i+q_i+1)!},\qquad
  B_p=\sum_q W(p,q)c_q^2 .
$$
则 $\mathbb P(p)=a_p^2 B_p/\mathcal Z$。对任意表 $p\ge0$，即使 $a_p=0$，也定义
$$
          \mathbb P_p(q)=\frac{W(p,q)c_q^2}{B_p}.
$$
这是在正概率的 $p$ 上的条件律。取 $0\le l\le h$。对[递推 (4)](fock.md#只读总次数的速度)中的 $\phi_i^l$ 置
$$
         u_i(p)=\tfrac12\mathbb E_p\phi_i^l(p+q),\qquad
         \beta_i(p)=\mathbb E_p\frac1{p_i+q_i+2}
                    =\frac{B_{p+e_i}}{(p_i+1)B_p}.
$$
由 $W(p,q)/(p_i+q_i+2)=W(p+e_i,q)/(p_i+1)$，
$$
             u_i(p)=\beta_i(p)\left(\tfrac12 l_i
                               +\sum_j b_{ij}u_j(p+e_i)\right).
                                                                    \tag{1}
$$

构造真实图 $\mu_p$，第 $i$ 个点取 $4+2p_i$ 分量单位球面。仍用 $(T,Y)$ 两轴作 $y$，只保留这两轴的铁磁相互作用和原 $h T$，其余坐标不作用。记
$$
               K^p_{ij}=\langle Y_i Y_j\rangle_p .
$$
则有
$$
       \boxed{\qquad
        u_i(p)=(K^p l)_i,\qquad
             0\le u_i(p)\le (K^p h)_i
                       =\langle T_i\rangle_p\le1 .
             \qquad}                                                 \tag{2}
$$

为证 (2)，将 $y_i$ 投影到单位圆盘。先验对面积概率的密度为 $(p_i+1)(1-|y_i|^2)^{p_i}$。设归一前配分为 $Z_p$，则
$B_p=Z_p/\prod_i(p_i+1)$。对 $Y_i$ 而非共轭后的第二坐标作分部，使用
$$
       Y_i(1-|y_i|^2)^{p_i}
          =-\frac1{2(p_i+1)}
                     \partial_{Y_i}(1-|y_i|^2)^{p_i+1}.
$$
乘以场读数 $l\cdot Y$ 后，边缘无贡献。对测试的导数为 $l_i$，对作用的导数为 $\sum_j J_{ij}Y_j$，故
$$
       (K^p l)_i=\frac{Z_{p+e_i}}{2(p_i+2)Z_p}
                               \left(l_i+\sum_j J_{ij}(K^{p+e_i}l)_j\right).
$$
这正是 (1)。有界解唯一，因为 $\beta_i(p)\le(p_i+2)^{-1}$，按同一点的重复访问付阶乘即可消去余项。$u$ 在固定图上有界由原递推得到，$K^p l$ 也有界。条件于振幅后的 $Y$ 符号正关联给 $K^p\ge0$ 逐项成立，整体旋转给 $K^p h=\langle T\rangle_p$，证毕。

特别地，
$$
      \mathbb E_{\mathbb P(p)} u_i(p)=(K l)_i,\qquad
      \mathbb E_{\mathbb P(p)} u_i(p)^2\le(K l)_i .                   \tag{3}
$$
而未平均的 $\phi_i^l/2$ 是否有第二式的固定倍数上界仍未知。

## 只用无场平面的全纯测试

以 $\Pi_y^0$ 表示在 $\mathscr H$ 内向子空间
$$
     \mathscr K=\left\{\sum_p x^p E_y(y) v(p):
                                      \sum_p B_p |v(p)|^2<\infty\right\}
$$
的正交投影。它等价于取每个 $p$ 内向 $E_y$ 的一维投影。$D_{i,x}$ 保持这个子空间。对显式速度 $\xi_i^l$ 投影得到
$$
       V_i=\Pi_y^0 \xi_i^l,\qquad
       V_i(p,q)=a_p u_i(p)c_q .
$$
因而对任意只读 $x$ 的全纯多项式 $F$，由[全纯散度 (5)](fock.md#只读总次数的速度)及 (3)，
$$
 \boxed{\qquad
   |\mathbb E_\mu[(l\cdot U)F]|^2
      \le\left(\sum_i\lambda_i^{-1}(K l)_i\right)
                          \sum_i\lambda_i\mathbb E_\mu|\partial_{i,x}F|^2 .
       \qquad}                                                      \tag{4}
$$
直接在实自旋律对不读场平面坐标的测试作整体旋转，也能给这条估计。这里的条件均值说明全纯次数空间中的最初速度恰好投到一个逐环境有界的速度。要保留两步传播的交换子，还须把 $F$ 恢复为同时读 $x,y$ 的测试。

## 每个次数表上的余项

置
$$
     W_i(p)=\tfrac12 l_i+\sum_k b_{ik}u_k(p+e_i),\qquad
     \kappa_i(p)=\mathbb E_p(p_i+q_i+1).
$$
当 $p_i>0$ 时 $\kappa_i(p)=p_i B_{p-e_i}/B_p=1/\beta_i(p-e_i)$。
凡含 $a_{p-e_j}$ 的项在 $p_j=0$ 时取零。定义
$$
 \begin{aligned}
   L_p(q)={}&\sum_i a_{p-e_i}\,u_i(p-e_i)
                            (p_i+q_i+1-\kappa_i(p))\\
          &-\sum_j\bigg(\sum_i b_{ij} a_{p-e_i}\bigg)W_j(p)
                       \left(\frac1{p_j+q_j+2}-\beta_j(p)\right).
 \end{aligned}
$$
则 $\mathbb E_p L_p=0$，并且
$$
      \boxed{\qquad
        \left(\sum_i D_{i,x}^*V_i-P\right)(p,q)=c_q L_p(q) .
                    \qquad}                                         \tag{5}
$$
这里等号比较全纯幂级数的系数。事实上，
$$
 \left(\sum_i D_{i,x}^* V_i-P\right)(p,q)
  =c_q\sum_i a_{p-e_i}
        \left[(p_i+q_i+1)u_i(p-e_i)-\tfrac12 l_i
                   -\sum_j b_{ij}\frac{W_j(p)}{p_j+q_j+2}\right] .
$$
第一项来自本点次数上升，末项用
$(p_j+1)a_{p+e_j}=\sum_i b_{ij}a_{p-e_i}$。对方括号取 $\mathbb P_p$ 平均，第一项的均值是 $W_i(p-e_i)$，末项均值是 $-\sum_j b_{ij}u_j(p)$。故所列均值为零，得到 (5)。$D_{i,x}^*V_i$ 的定义域无问题，由 $u_i\le1$ 及 $E$ 系数的指数级数尾即可。

## 一个只含场平面的充分条件

对固定 $p$ 用 $y$ 单项式模方 $W(p,q)$ 的全纯空间 $\mathscr H_p$。令 $\partial_{i,y}$ 的平移为
$$
        \mathcal D_i=\partial_{i,y}-\tfrac12 h_i-\sum_j b_{ij}y_j ,
           \qquad R_p(y)=\sum_q c_q L_p(q)y^q .
$$
记
$$
        B(l;p)=\sup_F
             \frac{|\langle R_p,F\rangle_{\mathscr H_p}|^2}
                  {\sum_i\lambda_i\|\mathcal D_i F\|_{\mathscr H_p}^2} ,
$$
上确界取全纯多项式，零分母略去。因 $\mathbb E_p L_p=0$，$R_p\perp E_y$。则原图的全纯测试有
$$
 \boxed{\qquad
        \mathcal V_l\le
          \sum_i\lambda_i^{-1}(K l)_i+\frac1{\mathcal Z}\sum_p B(l;p) .
       \qquad}                                                      \tag{6}
$$
确实，任取全纯多项式 $G(x,y)=\sum_p x^p F_p(y)$，用 (5) 对 $\langle P,G\rangle$ 及 Cauchy，得到
$$
 \begin{aligned}
  |\langle P,G\rangle|
   &\le\left(\sum_i\lambda_i^{-1}\|V_i\|^2\right)^{1/2}
                 \left(\sum_i\lambda_i\|D_{i,x}G\|^2\right)^{1/2}\\
   &\quad+\left(\sum_p B(l;p)\right)^{1/2}
                 \left(\sum_i\lambda_i\|D_{i,y}G\|^2\right)^{1/2}.
 \end{aligned}
$$
最后对两项再用一次 Cauchy 并代入 (3)，由全纯多项式在梯度定义域稠密即得 (6)。各 $p$ 的上确界只需一张圆盘图，$\sum_p B(l;p)$ 的上界即使是无穷也可先用有限项理解。对固定图它实际有限，因为全空间的 $D_y$ 经 $E_y$ 的有界可逆乘法变为偏导。对各 $p$ 的零次以外全纯单项式，$\sum_i\|\partial_{i,y} F\|^2\ge\|F\|^2$，由单项式范数逐一计算可见。乘回 $E_y$ 后在 $E_y$ 的正交补上有一致于 $p$ 的固定图常数。再由 (5)，$\sum_p\|R_p\|_{\mathscr H_p}^2<\infty$。

在[柱上取的速率](fock.md#原柱上的判据)下，(6) 第一项在对原模型的半径平均后至多为 $C n^2\gamma/b_n$，带外速率只需取到足够大。若对左右两端都能把第二项的半径平均估到 $o(n^2\gamma)$，则[全纯距离比较](fock.md#两个全纯测试的必要代价)排除固定中心异常。此处尚无这一估计。特别是 $L_p$ 中两个中心化读数虽然一个使用次数、另一个使用倒数，前面的符号也相反，不能据此把它们当成相消项。
