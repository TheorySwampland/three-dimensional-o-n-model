# 平衡纵场在任意小正剂量下留下信息

**研究推导，待复核。** 沿用[大纵场涨落](../longitudinal/variance.md)的 W、$\alpha,G,K$ 和同一格点极限，$N=3,4$，允许任一[$1<\rho<3/2$ 的纪录](../longitudinal/variance.md#大纵场下两个横轴平方的共同涨落)。取非零非负光滑磁窗 $f$，按 $(f,f)_G=1$ 归一。两块维数 $d,e\in\{1,2\}$，第一块投影 $P$，$p=d/N$，$p'=1-p$，$S=P-pI_N$。取第一块的单位色 $u$ 与第二块的单位色 $v$，令
$$
          n=\sqrt p\,u+\sqrt{p'}\,v ,\qquad
          A=X_u(f),\quad B=X_v(f),\quad M=\sqrt p\,A+\sqrt{p'}\,B .
$$
磁窗已用该文格点因子，$A,B$ 的零场方差趋一。有限格点也可先除以真实标准差。取外场 $tM$，$t>0$ 固定，记期望 $\mathbb E_t$。在有界宏观盒 $I$ 的全体格点读
$$
       q_i=s_i^{\mathsf T}S s_i,\qquad
       O_i=\sqrt{\tau/Y_R}\,q_i+Z_i,\qquad
          Y_R=R^3 b_R^2 .
$$
$Z_i$ 为独立于原图的独立标准正态，$\tau>0$。令 $\mathcal I_R(t,\tau)$ 为该报告律对 $t$ 的 Fisher 信息。

## 结论

取非零非负光滑测试 $h$ 支在 $I$ 内。记 $k=(G*f)h$，
$$
           L=(f,k)_G>0,\qquad
           V_t=(k,k)_G+\frac{N(h,h)_K}{4\alpha^2 t^2}.
$$
则每个固定 $t,\tau>0$，
$$
 \boxed{\quad
     \mathcal I_R(t,\tau)=
          \operatorname{Var}_t(\mathbb E_t[M\mid O]),\qquad
     \liminf_R \mathcal I_R(t,\tau)\ \ge\
             p p'\,L^2/V_t .
       \quad}                                                       \tag{1}
$$
特别若取 $1<\rho<7/6$ 和与磁窗有坐标空带的 $I$，由[二次上界 (1)](quadratic.md#二阶上界)，报告中次数至多二的多项式能检测的信息仅为 $O_{t_0}(t^2\tau^2)$，次数一时恒为零。$N=4$ 时次数三也服从该上界。联合起来，W 要求 $\tau$ 充分小时有固定正比例的 Fisher 信息留在更高次数。量词是先取尺度极限。沿子列可选 $\tau\downarrow0$ 充分慢，保留同一结论。

若 $I$ 的内部含 $f$ 的支撑，不要求空带，则
$$
    \boxed{\qquad
     \liminf_{t\to\infty}\liminf_R\mathcal I_R(t,\tau)
                 \ \ge\ \min(p,p'),\qquad
        N=4\text{ 时该二重下极限等于一}.
         \qquad}                                                    \tag{2}
$$
强度也可取为 $t$ 的任意严格正函数。这里包括 $\tau(t)=t^{-4}$ 等使任一固定平滑线性报告的信号方差随 $t\to\infty$ 趋零的选择。

## 两个同向的纵向磁化

报告的得分是 $\mathbb E_t[M\mid O]-\mathbb E_t M$，由有限图指数倾斜微分立得。写 $a_i=q_i+p$，用 $^\circ$ 表示减去场下均值。引入
$$
       F=\mathbb E_t[A^\circ\mid a]/\sqrt{p'},\qquad
       G_1=-\mathbb E_t[B^\circ\mid a]/\sqrt p .
$$
给定振幅两块独立，各块沿自身有非负场。两条件磁化的单调性和振幅的格条件见[带场比较](../spur/lock.md)，故 $F,G_1$ 递增。由 W 和[磁指数下的极限](../longitudinal/variance.md#只需单个颜色平面上的连通式)，
$$
    0\le \operatorname{Cov}_t(F,G_1)=
                    -\operatorname{Cov}_t(A,B)/\sqrt{pp'}\to0 .
$$
两者的方差在固定 $t$ 时一致有界。对每个格点 $i$，绕 $n$ 旋转给 $\mathbb E_t q_i=0$，因为 $n^{\mathsf T} S n=0$。对 $t$ 微分，得
$$
            \operatorname{Cov}_t(F,q_i)
                              =\operatorname{Cov}_t(G_1,q_i).       \tag{3}
$$
这在原格点就是等式。

取只依赖振幅的
$$
     H=\frac{D_S(h)}{\alpha t\sqrt{pp'}},\qquad
     J=\sqrt{p'}\,A^\circ-\sqrt p\,B^\circ .
$$
由[场下协方差 (3)](../longitudinal/variance.md#只需单个颜色平面上的连通式)及 $S n=\sqrt{pp'}(\sqrt{p'}\,u-\sqrt p\,v)$，
$$
 \begin{aligned}
       \operatorname{Var}_t H&\longrightarrow V_t,\qquad
       \operatorname{Cov}_t(J,H)\longrightarrow L,\\
       \operatorname{Cov}_t(F,H)
               &=\operatorname{Cov}_t(G_1,H)\longrightarrow L.
 \end{aligned}                                                       \tag{4}
$$

写 $H=\sum_i w_i q_i$。用[两块投影](projection.md#两个递增函数的一次投影)的证明，输入 $F,G_1$，各点确定总剂量 $\tau/Y_R$。该证明只需后验 FKG、这两个函数递增且方差有界。令 $c_i^U=\mathbb E_t\operatorname{Cov}_t(U,q_i\mid O)$，则
$$
        \sum_i w_i \min(c_i^F,c_i^{G_1})
            \le \left(\sum_i w_i^2 Y_R/\tau\right)^{1/2}
                   \left(\sum_i (\tau/Y_R)c_i^F c_i^{G_1}\right)^{1/2}
            \longrightarrow0 .
$$
首因子对固定 $t,\tau$ 有界，因为 $w_i=O_t((R^3 b_R)^{-1})$。结合 (3)、(4)，
$$
        \mathbb E_t\operatorname{Cov}_t(F+G_1,H\mid O)\le L+o(1).
                                                                    \tag{5}
$$
并且 $\operatorname{Cov}_t(\widehat F,\widehat G_1)$ 在零和 $\operatorname{Cov}_t(F,G_1)$ 之间，帽表示给定报告后的期望。等维时交换两块使 $q$ 反号且 $F,G_1$ 对调后反号，故 (5) 的右边可降为 $o(1)$。

由 (4)、(5) 和 Cauchy，
$$
 \begin{aligned}
    \liminf_R\left(
      \operatorname{Var}_t\widehat A/p'+
      \operatorname{Var}_t\widehat B/p\right)
       &=\liminf_R\operatorname{Var}_t(\widehat F+\widehat G_1)
                                                     \ge L^2/V_t,\\
    \operatorname{Var}_t\widehat M
       &=p\operatorname{Var}_t\widehat A
                   +p'\operatorname{Var}_t\widehat B+o(1).
 \end{aligned}
$$
最后一行主项就是首行括号乘 $pp'$，得到 (1)。

## 磁窗本身在报告盒内

取 $h=f/(G*f)$，分母在这块紧集上光滑且严格正，见[线性预测](../longitudinal/learn.md#线性预测只读一项)。此时 $L=1$，且由 (4) 有
$\lim_R\|H-J\|_{L^2(\mathbb P_t)}=O(1/t)$。记 $W_0=A^\circ/\sqrt{p'}-B^\circ/\sqrt p$。在 (5) 左侧可把 $F+G_1$ 原样换成 $W_0$，因为 $H$ 只读振幅，报告也只由振幅产生。给定报告时 $A,B$ 的协方差非正，故
$
 \mathbb E_t[\operatorname{Var}_t(A\mid O)+\operatorname{Var}_t(B\mid O)]
 \le\mathbb E_t\operatorname{Cov}_t(W_0,J\mid O)
 \le 1+o_R(1)+O(1/t).
$
最后一步先将 $J$ 换成 $H$，用条件 Cauchy 及 $W_0$ 方差的极限上界。两报告均值的方差和至少为 $1-O(1/t)$，得 (2) 的第一式。

## 四分量时同时恢复多种磁窗

等维时 $W_0=2J$，(5) 的右端趋零。写 $b=\limsup_R\mathbb E_t\operatorname{Var}_t(J\mid O)$。把 $J$ 的一份换成 $H$ 并保留另一份的剩余方差，用条件 Cauchy 得 $b\le C\sqrt b/t$。故 $b\le C^2/t^2$。由两块的条件协方差非正，
$
     \limsup_R\mathbb E_t[
          \operatorname{Var}_t(A\mid O)+\operatorname{Var}_t(B\mid O)]
                  \lesssim_f 1/t^2 .                                \tag{6}
$
因 $\operatorname{Var}_t M\to1$，这就得到 (2) 的等维式。

更一般地，仍只沿 $f$ 加场，在 (6) 的 $A,B$ 中同时把 $f$ 换成任一支于 $I$ 内的固定光滑磁窗 $g$。若 $g\ge0$，条件磁化的单调性保持，(3) 通过把平衡源改成 $t f+\epsilon g$ 后在零点对 $\epsilon$ 微分得到。此处平衡关系也可直接用两块互换。用 $h=g/(G*f)$，则 $L$ 的位置换成 $(g,g)_G$，$H-J$ 的二范数上极限仍为 $O_{f,g}(1/t)$。同样得到 (6)，右侧常数可依赖 $f,g$。一般 $g$ 拆成两个非负光滑窗之差即可。整个推导的报告仍是同一幅，两块各自的场方向保持不变。

因此在先取格距、再送外场趋于无穷时，任意有限组这样的中心磁窗的后验均值联合趋于其高斯律。特别是每个沿 $n$ 的同向场参数，在 $tf$ 处的报告得分为
$\mathbb E_t[X_n(g)^\circ\mid O]$，其在全部线性报告上的投影恒为零，但任意固定组这些得分的协方差矩阵趋于 $(g_i,g_j)_G$。该结论仅对给定 $g_i$ 使用，未给随尺度增加的维数一致误差。
