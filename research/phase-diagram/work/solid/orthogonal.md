# 单轴奇偶的双荷响应在给定无色总表后非负

研究推导，待复核。有限零场铁磁 XY。写 $X=\cos\theta,Y=\sin\theta$，取 $T=2XY=\sin(2\theta)$，在 $x,y$ 插入 $T_xT_y$。只反转 $X$ 轴或只反转 $Y$ 轴都能让该读数变号。下面证明，在两份物理流的合计无向次数给定后，第一份流在指定键上有奇数支 $X$ 色箭头的概率至少与第二份相等。证明要求把两轴颜色都先平均。

## 两份实色表

取无自环连通有限图，真键强度 $J_e>0$。取 $x\ne y$，写 $p=x-y$，点名表示单位荷，记
$$
    c(a)=\langle\exp(\mathrm i a\cdot\theta)\rangle,\qquad
           K(x,y)=c(2p)=2\langle T_x T_y\rangle .
$$
两份独立的物理展开，第一份 $U$ 在积分中插入 $T_x T_y$，第二份 $V$ 为真空。每份把 $J_e X_iX_j,J_e Y_iY_j$ 分别作指数展开。由于系数积分非负，按各自配分归一后是概率律。$n_e^X(U)$ 表第一份的 $X$ 色次数，另一色和另一份同理。给定各键两种颜色、两份表的**四项合计** $k_e$，记
$$
   \delta_e(k)=\mathbb E\left[
            (-1)^{n_e^X(V)}-(-1)^{n_e^X(U)}\mid k\right].
$$
换用 $Y$ 色取值相同。合计表本身的律与整数荷 $2p$ 的有向 Taylor 流加独立真空所得的合计无向表相同，因为未分色的每项积分中可先对第一份作整体转角平均，将 $T_x T_y$ 换成 $\cos(2p\cdot\theta)/2$。令 $Z$ 为真空配分，删键 $e=ij$ 后的量加上标 $-$。有
$$
 \boxed{\begin{aligned}
         &0\le\delta_e(k)\le2,\\
   \mathbb E\delta_e(k)
     &=\frac{Z^-}{Z}\left[
           I_0(J_e)\left(1-\frac{K^-(x,y)}{K(x,y)}\right)
               +I_2(J_e)\frac{c^-(2x+2y-2i-2j)}{K(x,y)}
                        \right].
 \end{aligned}}                                                       \tag{1}
$$
$I_j$ 是修正 Bessel 函数。第一项支付普通双荷热响应，第二项是四枚同号负腿的费用。

## 只在指定键平均整体角

固定 $k$，记 $m=k_e$。两列物理角写 $\theta,\theta'$。置
$$
       C=\cos(\theta_i-\theta_j),\qquad
       D=\cos(\theta'_i-\theta'_j),\qquad
       W=\prod_{f\ne e}(\cos\nabla_f\theta+\cos\nabla_f\theta')^{k_f}.
$$
略去共同的 $\prod_f J_f^{k_f}/k_f!$，该表质量为 $\mathcal Z(k)=\int T_x T_y(C+D)^m W$。积分都按 Haar 概率。给一份表的 $X$ 色加负号，就将该份的指定键换成 $-\cos(\theta_i+\theta_j)$ 或带撇版本。令
$$
         S_m(t)=\int(t+\cos v)^m\,dv,\qquad
            B_m(t)=\int\cos(2v)(t+\cos v)^m\,dv .
$$
这里 $dv$ 也用圆周概率。两多项式系数都非负，这是余弦幂的 Fourier 系数非负。分别对两列整体转角取平均，用
$2T_xT_y=\cos(2p\cdot\theta)-\cos(2\theta_x+2\theta_y)$，得
$$
\begin{aligned}
 2\mathcal Z(k)\delta_e(k)
  &=\int \cos(2p\cdot\theta)\,[S_m(C)-S_m(D)]\,W \\
  &\quad+\int \cos(2\theta_x+2\theta_y-2\theta_i-2\theta_j)
                                                   B_m(D)\,W .
\end{aligned}                                                        \tag{2}
$$
确实翻 $V$ 时第一份的同号项消失。翻 $U$ 时该同号项恰从 $m$ 次幂中读出二次谐波，指定键的负号对这一谐波没有影响。

第二行非负，由普通余弦展开即可。第一行把首因子换成两份之差的一半。以 $\theta=\alpha+\gamma,\ \theta'=\alpha-\gamma$，两份 Haar 仍是积 Haar。首因子的差除二为 $-\sin(2p\cdot\alpha)\sin(2p\cdot\gamma)$。记 $u=\cos\nabla_e\alpha\cos\nabla_e\gamma$，$v=\sin\nabla_e\alpha\sin\nabla_e\gamma$，则 $C=u-v,D=u+v$。$S_m(u+v)-S_m(u-v)$ 有非负系数，且 $W$ 是两角中完全相同的余弦幂乘积乘正常数，故积分为一组非负的平方和。这给出逐表符号。

最后按 $\prod_f J_f^{k_f}/k_f!$ 求和，在指定键使用
$$
      \sum_m S_m(t)J^m/m!= I_0(J)e^{Jt},\qquad
      \sum_m B_m(t)J^m/m!= I_2(J)e^{Jt}.
$$
其余键回到普通指数。总分母为 $Z^2K(x,y)$，即得 (1)。

## 真键上的费用

当真键强度在固定正紧区间时，
$$
    \boxed{\qquad
       \mathbb E\delta_e(k)\le C\left(
            J_e\partial_{J_e}\log K(x,y)
                          +\frac{K(x,i)K(y,i)}{K(x,y)}\right).
           \qquad}                                                  \tag{3}
$$
第一项用[非负系数的单键积分](vacancy.md#单边的两个导数)，该证明对任意余弦荷成立。第二项先加回所删真键，再用[移动有限个单位荷](../../../ising-to-o-n/work/infrared/sharpness/charge.md#移动有限个单位荷)把 $j$ 处两枚负腿移至 $i$。随后用
$$
        c(2x+2y-4i)\le c(2x-2i)c(2y-2i).
$$
确实令 $u=x-i,v=y-i$。由[任意背景的到访界](../../../ising-to-o-n/work/infrared/charged.md#条件下界)在背景 $a+u$ 下使用 $-u,v$，有
$c(a+u+v)c(a)\le c(a+u)c(a+v)$。沿两个方向各用两次即得。

在三维最近邻、假设 $\beta_\chi<\beta_c$ 的开带内几乎每个 $\beta$，取 $R$ 二进，$x=0,\ y=4Re_1$，测量集 $D_R$ 在 $Q_{A R}$，与 $x,y$ 都相距至少 $R/2$，$A$ 固定。可在全格自由极限或每个 $R$ 的充分大有限自由盒上使用。对正下密度的尺度有
$$
        \sum_{e\in D_R}\mathbb E\delta_e(k)
                 \le C_{\beta,A}[\log^3(2R)+R^{3-2p}]=o(R),          \tag{4}
$$
其中 $1<p<3/2$ 取[严格幂](../xy/endpoint.md#结论)。

写全格轴值 $k(r)=K(0,re_1)$。由[双荷轴值下界](../../../ising-to-o-n/work/infrared/harmonic.md#结果)，有 $k(r)\gtrsim r^{-4}$，且沿轴不增。故二进次数中可取正下密度使 $k(\lfloor R/4\rfloor)\le C k(4R)$，用对数比望远镜即可。对两点间距至少 $R/4$ 的全格双荷点积，取最大坐标方向反射 Cauchy，得上界 $k(\lfloor R/4\rfloor)$。因此在充分大的有限盒内，(3) 第二项的比至多 $C k(4R)\le C'R^{-2p}$，末步用 $K\le G^2$。第一项对全盒求和的温度积分是 $\log K(x,y)$ 的增量，其在每个带内紧区间的绝对值至多 $C\log R$，因为有限盒的普通点积有[强段幂次下界](onset.md#每次把子层数加倍)，且 $K\ge G^4$。按非负性和 Fatou 先取全格的 $D_R$ 和，再除 $\log^3(2R)$ 沿二进求和即得。固定 $R$ 的有限和收敛允许再在充分大的有限盒中取同一上界。

## 颜色信息的限制

若另给两轴各自的合计次数，逐表符号可能相反。取两条内部不交的 $x,y$ 路，一条全为单支 $X$，另一条全为单支 $Y$。仅在第二条路内部一点 $z$ 再接一条单支 $X$ 圈，该圈与两路没有别的交点。其它合计次数全零。可用方格上的两条路和一个单位方圈。两条路都被迫归 $U$，该圈只能整圈归一份。在 $z$ 处归 $U$ 时的顶点因子是 $\int X^2Y^2=1/8$，归 $V$ 时是 $(\int X^2)(\int Y^2)=1/4$，其余各处都相同。因而在任意圈边上两轴分别计数时的 $X$ 色奇偶差为 $-2/3$。这里按式 (1) 的符号差计，若用两项奇数概率之差则为 $-1/3$。故取整张 $X$ 反号表时，还需处理不同边的色分配关系。
