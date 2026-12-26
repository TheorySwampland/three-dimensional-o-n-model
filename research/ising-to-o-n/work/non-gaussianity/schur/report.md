# 固定角表上的有向反平均值界

**研究推导，待复核。** [逐点停报](../onset/clock.md)可以用于平衡的正负角标签。取另一根平面轴作 Lee–Yang 锥的时间方向，所有角腿都是零方向导数。报告中的配分比可能变号，在它降至小正数时就停止。两种角通道的行和也要逐点停。最后调整局部正负腿的相对尺度，所得反平均值式只含一向的核。

## 结论

有限图，固定有限整数 $N\ge3$，$s_i=(X_i,Y_i,V_i)$ 为单位球面自旋，$z_i=X_i+\mathrm iY_i$。允许[定向作用 (2)](../../continuity/cone-source.md#两个独立荷源及定向作用)
$$
  \sum_{ij}\left(J^+_{ij}z_i\bar z_j+J^-_{ij}\bar z_i z_j
                          +V_i^{\mathsf T}L_{ij}V_j\right)
              +\sum_i \left(a_i\cdot V_i-V_i^{\mathsf T}P_iV_i\right)
$$
作为指数，$J^\pm_{ij}\ge0$，$\|L_{ij}\|_{\rm op}\le2\sqrt{J^+_{ij}J^-_{ij}}$，$a_i,L_{ij}$ 为实，$P_i\succeq0$。再乘任意固定的、正负枚数相等的非负窗角腿 $\prod_\alpha z_{f_\alpha}\bar z_{g_\alpha}$。假定配分非零，以 $\nu$ 表归一泛函。各点固定的有向副本计数可通过相应的角腿放入。只在配平后用非负性，无须把 $\nu$ 当作全自旋概率。

置 $A(x,y)=\nu(z_x\bar z_y)$，允许按非负窗作线性组合。给定两窗 $w,y$，顶点集 $E$ 和 $d_i\ge0$，写
$$
     r_i=A(w,i),\quad l_i=A(i,y),\quad
     D=\operatorname{diag}(d_i:i\in E),\quad A=(A(i,j))_{i,j\in E}.
$$
则有绝对常数 $c>0$ 使
$$
                \boxed{\qquad
            A(w,y)\ \ge\ c\,\frac{(r^{\mathsf T}D l)^2}
                                   {r^{\mathsf T}D A D l} .
                        \qquad}                                   \tag{1}
$$
若分子为零，右端取零。否则分母由 $A(i,i)>0$ 可知为正。对于 $N=2$ 且无可见块的角图，证明也适用。给定的正半径可吸收到作用与腿权中。

例如若 $l_i\ge b>0$ 且 $\sum_{j\in E} A(i,j)\le M|E|b$，取 $d_i=1/l_i$ 得
$$
               A(w,y)\ge\frac{c}{M|E|}\sum_{i\in E} A(w,i).
$$
这里不需要对 $r$ 作任何大小或均匀性假设，也不需要控制 $A(y,i)$。

## 在平面内换时间方向

暂时只在上述模型再加任意实场和非正平方
$$
             \sum_i h_i S_i-\tfrac12 b_i S_i^2,\qquad
                     S_i=2 X_i,\quad b_i\ge0.
$$
取 $-Y$ 为时间轴，$X,V$ 为空间轴。用实变量的锥多项式时，时间插入是 $\mathrm iY$，故
$$
                  U_i^+=z_i,\qquad U_i^-=-\bar z_i
$$
都是闭锥方向，$S_i=U_i^+-U_i^-$。有向边仍在[单边的实锥证明](../../continuity/cone-source.md#一条边)内，因新平面坐标 $-Y+\mathrm i X=\mathrm i z$，两端的相位消去。原证明的 Lorentz 变换允许两种有向强度不同，而负平方的波算子可以在任一空间轴上用。故即使 $X$ 轴也有实场和负平方，仍有同一实锥稳定逼近。这里只使用实锥性质，无需加场后两类角腿次数仍然相等。

把原有每条正腿和负腿分别用 $U^+$、$-U^-$ 的方向微分取出。忽略总的实符号，微分和实特化保留实稳定逼近，任意新增的 $U^\pm$ 窗腿可再作同样的处理。特别地在配分非零的任一实点，以下四个通道都是非负实数，
$$
          B^{\alpha\beta}_{ij}
                 =-\operatorname{Cov}(U_i^\alpha,U_j^\beta),
          \qquad B_{ij}=\sum_{\alpha,\beta\in\{+,-\}} B^{\alpha\beta}_{ij}.
$$
$B$ 对称。按[三阶判别式 (4)](../slow/array.md#实稳定多项式的一项微分界)有
$$
 |\kappa(U_i^\alpha,U_j^\beta,U_k^\gamma)|
        \le2\sqrt{B^{\alpha\beta}_{ij}
                          B^{\alpha\gamma}_{ik}B^{\beta\gamma}_{jk}} .
                                                                    \tag{2}
$$
一切协方差和累积量都按双线性及多线性延拓。初始 $h=b=0$ 时由总荷平衡，$B^{++}=B^{--}=0$，$B^{+-}=A,\ B^{-+}=A^{\mathsf T}$，故 $B_0=A+A^{\mathsf T}$。

## 有号配分上的报告

先取 $d_i>0,\ r_i l_i>0$，并假设
$$
                     B_0 D r\le r,\qquad B_0 D l\le l              \tag{3}
$$
逐点成立。给 $E$ 上每点独立标准布朗运动 $W_i^0$，在区间 $[0,T]$ 以速率 $q_i(t)=d_i$ 开始，逐点停报后永久置零。置
$$
 h_i(t)=\int_0^t\sqrt{q_i}\,dW_i^0,\qquad
 b_i(t)=\int_0^t q_i\,ds,\qquad
 F_t=\nu\left[\exp\left(\sum_i h_i(t)S_i-\tfrac12 b_i(t)S_i^2\right)\right].
$$
一旦 $F_t$ 降至 $\epsilon=1/16$，也停止一切报告。$F_0=1$，由上节或角展开 $F_t$ 为实。每个固定的自旋取值给出的指数是鞅，$S_i$ 有界，初始复权总变差有限，故 $F$ 也是鞅。逐次停报可在两次关闭之间按常速率构造。以 $F_T$ 作密度得到概率，在此概率下因 $F$ 触线而全部停止的事件概率至多 $\epsilon$。

以 $\nu_t$ 记当时归一泛函，$B_t$ 和各协方差均在 $\nu_t$ 计算。改权后
$$
              dW_i=dW_i^0-\sqrt{q_i}\,\nu_t(S_i)\,dt
$$
给标准布朗运动。由指数微分和商法则，
$$
 \begin{aligned}
  d\nu_t(U)&=\sum_j\sqrt{q_j}\operatorname{Cov}_t(U,S_j)dW_j,\\
  d\operatorname{Cov}_t(U,V)
      &=\sum_j\sqrt{q_j}\kappa_t(U,V,S_j)dW_j\\
      &\hspace{8mm}
            -\sum_j q_j\operatorname{Cov}_t(U,S_j)
                                  \operatorname{Cov}_t(V,S_j)\,dt .
 \end{aligned}                                                       \tag{4}
$$
这些公式只在 $F\ge\epsilon$ 内使用。固定有限图和参数，分子各阶量以上述实场绝对值之和的指数乘有限常数控制，各次矩有限，故以下可对停时直接取期望。

## 逐点停报

写
$$
 \begin{aligned}
   R_i&=B^{++}_{wi}+B^{+-}_{wi},&
   H_i&=\operatorname{Cov}_t(z_w,S_i)
                        = B^{+-}_{wi}-B^{++}_{wi},\\
   R'_i&=B^{-+}_{yi}+B^{--}_{yi},&
   H'_i&=\operatorname{Cov}_t(\bar z_y,S_i)
                        =B^{-+}_{yi}-B^{--}_{yi}.
 \end{aligned}
$$
初始 $R_i=H_i=r_i,\ R'_i=H'_i=l_i$。取 $M=32,\ T=10^{-10}$。除了全部停止的规则，在点 $i$ 的以下任一条件首次达到时停报，
$$
 \begin{array}{lll}
   (B_t D r)_i\ge M r_i,& R_i\ge M r_i,& H_i\le r_i/2,\\
   (B_t D l)_i\ge M l_i,& R'_i\ge M l_i,& H'_i\le l_i/2 .
 \end{array}                                                       \tag{5}
$$
记其实际报告时长为 $\tau_i\le T$。这里 $D$ 始终用原速率，包括已经关闭的点。

先看第一列。由 (4)，$B_{ik}$ 的漂移率绝对值至多为 $\sum_j q_j B_{ij}B_{jk}$，因为
$\sum_\alpha |\operatorname{Cov}_t(U_i^\alpha,S_j)|\le B_{ij}$。故在 $i$ 尚未停报时，$(B_t D r)_i$ 的漂移率绝对值至多
$$
    \sum_j q_j B_{ij}(B_t D r)_j
                    \le M\sum_j q_j B_{ij} r_j \le M^2 r_i .
$$
第一步中只需 $j$ 尚未停报。对 $R_i$ 和 $H_i$，同样的界来自
$\sum_j q_j R_j B_{ij}\le M^2 r_i$。由 (3)、非负性和停时期望，第一行前两个上穿条件各自发生的概率至多 $(1+M^2 T)/M$。

对第三项，由 (2)、$S_j=U_j^+-U_j^-$ 和 Cauchy，
$$
 \begin{aligned}
     |\kappa_t(z_w,U_i^\beta,S_j)|
              &\le 2\sqrt{B^{+\beta}_{wi}R_j B_{ij}},\\
     |\kappa_t(z_w,S_i,S_j)|^2
              &\le 8 R_i R_j B_{ij}.
 \end{aligned}
$$
故 $H_i$ 在 $[0,\tau_i]$ 上鞅部分的终值二阶矩至多
$$
      8\,\mathbb E\!\int_0^{\tau_i} R_i
                      \sum_j q_j R_j B_{ij}\,dt
                                  \le 8 M^3 r_i^2 T .
$$
漂移的总变差至多 $M^2r_iT<r_i/4$。因此 $H_i$ 下穿的概率至多 $128 M^3 T$。第二行同理。六个事件再加 $F$ 触线的概率之和小于 $1/2$，故每个 $i$ 都有 $\mathbb E\tau_i\ge T/2$。

由 $B^{+-}_{wy}(T)\ge0$ 和 (4)，
$$
       A(w,y)\ \ge\ \mathbb E\int_0^T\sum_i q_i H_i H'_i\,dt
                   \ \ge\ \frac T8 \sum_i d_i r_i l_i .           \tag{6}
$$
此处 $B^{+-}_{wy}=\operatorname{Cov}_t(z_w,\bar z_y)$，在初始表上两均值都是零。

## 任意速率与局部尺度

回到任意 $d_i\ge0$。先删去 $d_i r_i l_i=0$ 的项。若尚有余项，置
$$
             m=\frac{r^{\mathsf T}D B_0 D l}{r^{\mathsf T}D l}>0 .
$$
按 $d_i r_i l_i$ 加权，$(B_0 D r)_i/r_i$ 和 $(B_0 D l)_i/l_i$ 的平均都是 $m$。故两比都不超过 $4m$ 的点合计至少占一半。只在这些点上取 $d_i/(4m)$ 作新速率，即符合 (3)。由 (6) 得
$$
          A(w,y)\ge\frac{T}{64}
                 \frac{(r^{\mathsf T}D l)^2}{r^{\mathsf T}D B_0 D l}.
                                                                    \tag{7}
$$
删去的项即使补回也只会增大分母。

最后取任意正数 $h_i$，在同一配平展开中作替换 $z_i\mapsto h_i z_i,\ \bar z_i\mapsto h_i^{-1}\bar z_i$，包括边和原有的外腿。每个原来的配平项不变，新的两向边强乘积不变，仍满足定向作用的假设。端窗 $w,y$ 也分别按正、负腿缩放。中间点的单点读数保留新图上未缩放的坐标，于是
$$
         A'(w,y)=A(w,y),\qquad r'_i=h_i r_i,\quad l'_i=l_i/h_i,
                       \quad A'_{ij}=h_j A_{ij}/h_i .
$$
确实新图中未缩放的一枚额外正腿相当于原图的这枚腿除以 $h_i$，负腿则乘 $h_i$。在 (7) 中直接用新图时，分母里的 $A'$ 项恰为 $r^{\mathsf T}D A D l$，转置项化为
$$
                     \sum_{ij}d_i d_j r_i l_j A_{ji} h_i^2/h_j^2 .
$$
在保留的点取 $h_i^2=l_i/r_i$，其余取一。此时转置项交换指标后也是 $r^{\mathsf T}D A D l$。而 (7) 的分子不变，故得 (1)，可用 $c=T/128$。
