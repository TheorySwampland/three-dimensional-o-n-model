# 两个反射面的单侧预测与退序检验

研究推导，待复核。沿用[单键方向系数](transport.md)的严格零场、固定 $N\ge2$ 及有序紧区间。取沿 $T$ 选向的纯态 $\nu$，取第一格轴 $e=\mathbf e_1$，$x=-r e$，$r\ge1$ 是整数。记 $g(r)=\nu(s_0\cdot s_{r e})$。定义两份观测，各自都只需从一侧预测 $s_x$。

* 过点面保留整张 $s_{(0,w)}$，记为 $\mathcal S$，$a_r=\nu(s_x\mid\mathcal S)$。写 $H=\sum_{j=2,3}s_0\cdot s_{\mathbf e_j}$。
* 过键面在每条跨越 $0,1$ 两层的边上保留
  $$
             Z_w=\beta(s_{(0,w)}+s_{(1,w)})+\sqrt\beta\,\xi_w ,
  $$
  其中 $\xi_w$ 是独立标准 $N$ 维高斯，独立于自旋。记全部观测为 $\mathcal Z$，令
  $$
      b_r=\nu(s_x\mid\mathcal Z),\quad
      B=\nu(s_0\mid\mathcal Z),\quad
      Q_r=\operatorname{Cov}_\nu(s_x,s_0\mid\mathcal Z),\quad
      V=\frac{Z_0\cdot B}{\beta}.
  $$
  向量协方差取外积矩阵。记号 $\nu$ 同时包括观测噪声。

## 结论

令 $\mathcal C_r=\pi r^3/(g(r)-g(2r))$，这里 $\pi$ 为圆周率。分母在大 $r$ 为正。设
$$
          D_r=\operatorname{Cov}_\nu(H,1-|a_r|^2)
                          +\operatorname{Cov}_\nu(V,1-|b_r|^2).
$$
两份 $1-|\cdot|^2$ 是给定观测后单点自旋的条件方差迹。则对某个 $\sigma>0$，
$$
 \boxed{\begin{aligned}
     \partial_\beta\log\rho
         &=\mathcal C_r\big(\nu\|Q_r\|_{\rm HS}^2-D_r\big)
                                             +O(r^{-\sigma}),\\
      \mathcal C_r\nu\|Q_r\|_{\rm HS}^2
         &\ge \frac{m^2}{2\rho}-O(r^{-\sigma}).
       \end{aligned}}                                               \tag{1}
$$
可以仅用一个平方半径替换 $V$ 和显式正项，即
$$
 \boxed{\quad
      \partial_\beta\log\rho
        =\mathcal C_r\left[
          \operatorname{Cov}_\nu(H,|a_r|^2)
          +\operatorname{Cov}_\nu\left(\frac{|Z_0|^2}{2\beta^2},|b_r|^2\right)
                           \right]+O(r^{-\sigma}).
       \quad}                                                       \tag{2}
$$
此式的两项分别读出 $(d_{21}+d_{31})/\rho$ 和 $d_{11}/\rho$。不同于[固定周期的切面比较](../disorder/seam.md)，这里使用无限格、两个固定大小的局部测试和同一远点的预测；不需在有序周期上先恢复绕数或转移首态。

## 点面及键面的精确式

点面上两向条件独立，且给定观测后的两半互为镜像，由[整层拼接](../../../ising-to-o-n/work/continuity/glue.md)。过键观测也有同一性质。说明无限面的取法。把额外的 $Z$ 当作位于每条跨面边中点的自旋。其联合局部权中，对每条这样的边有
$$
   e^{\beta s\cdot s'}\,d\gamma_\beta(Z-\beta(s+s'))
                = e^{-\beta} e^{Z\cdot(s+s')}\,d\gamma_\beta(Z),
$$
$\gamma_\beta$ 为中心高斯、协方差 $\beta I$。
先在**每层**之间独立添加同样的过键观测，记 $S_j$ 为第 $j$ 层原自旋，$Z_j$ 为 $j,j+1$ 间的全部高斯观测（下标在此段改表层号）。取 $(Z_{j-1},S_j,Z_j)$ 三层联合律，在公共 $Z$ 层上逐段条件独立拼接，所得全格律 $\widetilde\nu$ 对原格平移不变，保留各个三层块边缘。这是[沿整层接合](../../../ising-to-o-n/work/continuity/glue.md#沿整层接合)的交替层版本。为处理高斯的非紧性，给出熵论证。

在原联合律与拼接律上，熵相对于球面先验及 $\gamma_\beta$ 的乘积。按 $\cdots,Z_{j-1},S_j,Z_j,\cdots$ 的次序及层内字典序算负相对熵。原联合律中，给定所有其它变量后的单处高斯观测只作有界平移，单处自旋密度的对数绝对值至多 $C(1+|Z_{j-1,w}|+|Z_{j,w}|)$。故单处条件熵均值从下有一致有限界，条件减少仍然如此。原联合律有限立方体的每格胞熵趋于两种单处的全过去条件熵之和，按有限过去夹逼及相对熵对增长信息的收敛即得。对拼接律，每一步把已知记录扩至该块整张起始 $Z$ 层、块内过去及此前各块。由条件独立，其条件律只用本块，条件集包含于原联合律的全过去，故有限立方体的每格胞熵至少为上述和。

取同一立方体内的自由自旋并在所有内部竖边加观测，作为有限参考律。最末层的向外观测可保留并取独立 $\gamma_\beta$。原联合律与参考律的相对熵至多面积阶，由自由自旋比较、内部条件高斯一致及最末层的有界平移得到。参考律对乘积先验的对数密度只是常数、水平键作用和 $Z$ 与两侧自旋的线性配对，由上面的恒等式。故两种全格律给它同一均值。拼接律对参考律的相对熵也就只有 $o(\text{体积})$。先取自旋边缘，由[固定小块的相对熵比较](../../../ising-to-o-n/work/continuity/glue.md#比熵比较)，它是平移不变 Gibbs 态。又它保留单点均值 $m e_T$，按[平移不变态分类](../../input/README.md)即原选向纯态。再由条件相对熵项，给定自旋后所有 $Z$ 仍为题设的条件独立平移高斯。确实在盒内平铺相隔的有限测试组，给定全盒自旋后，参考核关于各组为乘积，故条件相对熵可下估为各组之和。将每组所给自旋减少到包含该组边端的任一固定邻域，只会降低此下界，由平移不变性每组的条件相对熵必为零。穷竭邻域即得断言。因此拼接律就是原联合律，给定一道 $Z$ 面的两半部条件独立且镜像同律。

现在写
$$
    A_r=\operatorname{Cov}_\nu(E_1,s_x\cdot s_{(r+1)e}),\qquad
    T_r=\operatorname{Cov}_\nu(H,s_x\cdot s_{r e}).
$$
点面直接给 $T_r=\operatorname{Cov}_\nu(H,|a_r|^2)$。键面给
$$
 \begin{aligned}
    A_r &=\nu\|Q_r\|_{\rm HS}^2
          +2\nu(b_r\cdot Q_r B)+\operatorname{Cov}_\nu(|b_r|^2,|B|^2)\\
        &=\nu\|Q_r\|_{\rm HS}^2+\operatorname{Cov}_\nu(V,|b_r|^2)\\
        &=\operatorname{Cov}_\nu\left(\frac{|Z_0|^2}{2\beta^2},|b_r|^2\right).
 \end{aligned}                                                       \tag{3}
$$
第一行来自给定 $\mathcal Z$ 后的两侧乘积。第二行只需在 $Z_0$ 这一枚观测上分部。其它观测保持不变时，条件自旋律以 $Z_0\cdot(s_0+s_e)$ 作指数倾斜，故 $\nabla b_r=Q_r$，$\operatorname{div}B=1-|B|^2$，观测的对数密度导数为 $2B-Z_0/\beta$。这些式子可按给定其余观测后在有限维取条件期望，原自旋有界。因而
$$
     2\nu(b_r\cdot Q_r B)
       =\nu(B\cdot\nabla |b_r|^2)
       =\nu\big[|b_r|^2(V-1-|B|^2)\big] ,
           \qquad \nu(V-1-|B|^2)=0.
$$
最后一行更直接。给定原自旋，$|Z_0|^2/(2\beta^2)$ 的均值为 $1+N/(2\beta)+E_1$。给定观测，长键的均值为 $|b_r|^2$。

## 梯度下界及归一化

由[单键式 (2)](transport.md#结论)，
$$
   (A_r,T_r)=\frac{(N-1)m^2}{8\pi^2\rho^2 r^4}
                     (d_{11},d_{21}+d_{31})+O(r^{-4-\sigma}).
$$
其中过键长边的一端多出的一步吸收在误差内。由[普通二点差](../thresholdshell/collinear.md#直线上先走一段空层)，
$$
            g(r)-g(2r)=\frac{(N-1)m^2}{8\pi\rho r}+O(r^{-1-\sigma}).
$$
于是 (2) 与 (1) 第一式成立。

最后，任一单位横轴 $Y$ 都有
$$
     \nu Q_r^{YY}=\nu(Y_x Y_0)-\nu(Y_x Y_e)
                 =\frac{m^2}{4\pi\rho r^2}+O(r^{-2-\sigma}).
$$
第一步再次用过键条件独立。第二步取[横向核的主项](harmonic.md#零场四阶的幂余量)，不能将其 $O(r^{-4/3})$ 误差直接相减。用格轴正转移可知轴向二点的相邻下降量不增。以 $k=\lfloor r^{5/6}\rfloor$ 的前后两段平均夹住该下降量，余项至多 $C r^{-4/3}/k$，主项差商误差 $O(k/r^3)$。逐横轴对平方用 Jensen 即得 (1) 第二式。

## 所需单侧界

若一个有序分支有有限右端 $b$，取分支内 $u$，则
$$
       \lim_{v\uparrow b}\liminf_{r\to\infty}
             \int_u^v \mathcal C_r D_r\,d\beta=+\infty .
$$
这由 (1) 与[退序时刚度消失](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/stiffness.md)给出。各条件期望可用有限窗逼近，随温度可测。若用 (2) 并利用第二、三轴对称性，将 $H$ 换为 $2s_0\cdot s_{\mathbf e_2}$，则局部量只读一个普通键和一个高斯长度平方。尚未证明这两份局部量与相应预测误差间的相关有可积的单侧上界。
