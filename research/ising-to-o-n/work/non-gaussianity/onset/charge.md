# 割面上的可见坐标和穿边荷数

**研究推导，待复核。** 固定有限 $N\ge3$。将[纵边计数空间](../../continuity/charge-cycle.md#一时间切面的计数空间)只用于一个平面，其余 $N-2$ 个分量仍读[割面高斯](seam.md#两处观测)。这是一种精确条件独立表示。固定每条割边的两个整数以后，半图上磁协方差的上界需要**正反两种方向**。在镜像图中，它的平方可以由原图同号四点控制，不含随机分母。

## 半图上的定向界

有限图，写 $s=(\operatorname{Re}z,\operatorname{Im}z,V)$，$V\in\mathbb R^{N-2}$。取[两荷源定理 (2)](../../continuity/cone-source.md#两个独立荷源及定向作用)的作用，允许在 $V$ 上有任意实场和非正二次势。不加额外平面磁场，先在各点乘
$$
                  \prod_i z_i^{p_i}\bar z_i^{q_i}
$$
再归一化，其中非负整数表满足 $\sum p_i=\sum q_i$，假定分母非零。记所得期望为 $\nu$。只取可见坐标时是概率，因为给定 $V$ 后对平面角作非负系数展开。对非负表 $f,g$ 写
$$
                 A(f,g)=\nu(z_f\bar z_g)\ge0 .
$$
一般不对称。若 $u_i,v_i$ 是实向量，$|u_i|\le f_i, |v_i|\le g_i$，则
$$
       \boxed{\quad
       2\left|\operatorname{Cov}_\nu
          \left(\sum_i u_i\cdot V_i,\sum_i v_i\cdot V_i\right)\right|
          \le \sqrt{A(f,g) A(g,f)} .
       \quad}                                                       \tag{1}
$$
还可以先对位置对使用，再按 $f_i g_j$ 求和。表可重叠。

确实用上引定理的实锥逼近。固定 $p,q$ 的微分分别沿闭锥的两条零方向，仍保留实锥稳定。对 $\lambda>0$，再用两个方向
$$
     L=-\tfrac{\mathrm i}2(\lambda z_f+\lambda^{-1}\bar z_f)
                                 +\sum_i u_i\cdot V_i,\qquad
     M_\pm=-\tfrac{\mathrm i}2(z_g+\bar z_g)
                                 \ \pm\sum_i v_i\cdot V_i .
$$
两者每点都在闭锥，因为两荷系数模之积的四倍分别为 $f_i^2,g_i^2$。在给定的实场处取混合对数导数，得到 $\operatorname{Cov}_\nu(L,M_\pm)\le0$。这里沿两方向得到实稳定多项式，实点非零时 Rayleigh 界可用，再在紧集上取极限。若初始微分带有 $(-\mathrm i)$ 的常数因子，归一化时约掉。由平衡，混合一荷项和同号二荷项全为零。故可见协方差的绝对值至多为 $(\lambda A(f,g)+\lambda^{-1}A(g,f))/4$。取下确界得 (1)，也包括一项为零的情形。

## 穿边表

回到普通各向同性零场图。两半 $D,\theta D$ 互为镜像，跨边 $e=(i,\theta i)$ 的强度为 $J_e>0$。逐边同时记录实向量和两个非负整数。取标准 $N-2$ 维正态参考 $dy_e$ 和两整数 $k_e,l_e$ 的计数测度。左侧的边因子为
$$
  W_e=
    \exp\big(\sqrt{J_e}y_e\cdot V_i-J_e |V_i|^2/2\big)
    \frac{(J_e/2)^{(k_e+l_e)/2}z_i^{k_e}\bar z_i^{l_e}}
         {\sqrt{k_e!\,l_e!}} .
$$
右侧取共轭镜像。相乘、求和和积分复原 $e^{J_e s_i\cdot s_{\theta i}}$。以 $\xi=(y,k,l)$ 表整份记录，$B_\xi(F)$ 为在左侧按原内部作用乘所有 $W_e$ 后插入 $F$ 的未归一积分，记 $B_\xi=B_\xi(1)$。则 $B_\xi\ge0$，以参考测度为底，记录密度为 $B_\xi^2/Z$，其中 $Z$ 为原图配分。给定这份记录，左右的可见坐标是条件独立、镜像同律的真实随机变量，单侧均值由 $\nu_\xi(F)=B_\xi(F)/B_\xi$ 给出。该陈述只涉及原图的可见坐标边缘，不对未积分的相位作概率解释。

取支在 $D$ 的非负表 $f,g$。将 (1) 右边平方的两因子分别放在左右两侧，得
$$
 \boxed{\quad
  4\mathbb E_\xi
      \|\operatorname{Cov}_{\nu_\xi}(V_f,V_g)\|_{\rm op}^2
      \ \le\ \mathbb E_\xi A_\xi(f,g) A_\xi(g,f)
      \ \le\ \langle z_f z_{\theta f}\bar z_g\bar z_{\theta g}\rangle .
       \quad}                                                       \tag{2}
$$
最后一步先乘 $B_\xi^2$，再把零分母记录补回去。补项非负，若 $D$ 连通则等号成立，因有限连通图内的任意平衡荷都能沿路径配平。方向相反正好在镜侧再给一份 $z_{\theta f}\bar z_{\theta g}$。若同向相乘则镜侧的两荷会交换。逐次在插入前求和即可，绝对收敛由有限图、有限次数以及边因子关于 $y$ 至多指数增长给出。

例如给定可见方向表如 (1) 且允许依赖整份 $\xi$，(2) 第一项可换成相应双线性型的平方。对固定单位可见方向 $X$，置 $C_\xi=2\operatorname{Cov}_{\nu_\xi}(X_f,X_g)$，$G(f,g)=\langle z_f\bar z_g\rangle$。以下令半图连通。由条件独立，
$$
 \begin{aligned}
       \mathbb E_\xi \nu_\xi(X_f)\nu_\xi(X_g)
            &=G(f,\theta g)/2,\qquad
       \mathbb E_\xi C_\xi=G(f,g)-G(f,\theta g),\\
       \mathbb E_\xi A_\xi(f,g)&=G(f,g).
 \end{aligned}
$$
因此有非负拆分
$$
  \boxed{\quad G(f,\theta g)
    =\tfrac12\mathbb E_\xi\big(\sqrt{A_\xi(f,g)}-\sqrt{A_\xi(g,f)}\big)^2
       +\mathbb E_\xi\left[\sqrt{A_\xi(f,g) A_\xi(g,f)}-C_\xi\right] .
  \quad}                                                            \tag{3}
$$
这里只对固定方向用左边第一条预测等式，不要求给出真面自旋后的预测和读到荷数后的预测相同。

## 两种方向都包含避开割的普通桥

在半图内，从 $z_f$ 到 $\bar z_g$ 抽一条[实际时间普通桥](../traceaxis/active.md)，不接 $\xi$ 的荷腿或外场，在余图保留实际半径，重新放入原来的 $\xi$。余图每个半径必须同时进入边、外场、二次势和穿边标号的单项式。记所得分子除以 $B_\xi$ 为 $L_\xi$，归一为平衡复二点的单位。则
$$
   0\le L_\xi\le\min(A_\xi(f,g),A_\xi(g,f)),\qquad
           \mathbb E_\xi L_\xi=G(f,g)-H(f,g),                        \tag{4}
$$
其中 $H(f,g)$ 是原图 $f\to g$ 普通桥经过至少一条割边的质量。

证明第一步时，先固定半图的 $V$，余下的平面角有零场圆周作用。将内部平面边展开，再在每点把入腿和出腿均匀配对。所有项非负。新添的两枚荷腿彼此相配成一路的部分，按时间分解恰好给 $L_\xi$。确实也可按实配对走普通路，指定平面颜色并保留两端的收缩因子二，余项再对 $V$ 求和，两种展开及实际时间的相容性见[分块染色](../traceaxis/color.md#一份公共的底层测度)。实场和二次势只在可见坐标上，因此均不触及所取的路。反读该路不改变余图和时间。最后把对侧半图接回，跨边的高斯和计数仍准确复原已削弱的边，从而得 (4) 第二式。

这还给出对穿边质量的逐记录读数
$$
                 R_\xi(f,g)=A_\xi(f,g)-L_\xi(f,g)\ge0 .
$$
写 $\mathcal P(a,b;c,d)$ 为原图 $z_a,\bar z_b,z_c,\bar z_d$ 的指定配对质量，两条路分别从 $a$ 到 $b$ 及从 $c$ 到 $d$。附下标 $*$ 表两条路都用过割边。则
$$
 \boxed{\begin{aligned}
  \mathbb E_\xi R_\xi(f,g)R_\xi(g,f)
    &=\mathcal P_*(f,g;\theta f,\theta g)
                             +\mathcal P(f,\theta g;\theta f,g),\\
  \mathbb E_\xi R_\xi(f,g)^2
    &=\mathcal P_*(f,g;\theta g,\theta f)
                             +\mathcal P(f,\theta f;\theta g,g).
 \end{aligned}}                                                     \tag{5}
$$
事实上左、右各去掉一条半图内直接接合的情形，正好是每枚外腿都先遇到一条割边，再由割边继续接合。两条指定路分别触割或交叉到对侧，后一种自动触割。可以先编号跨边副本，两边按相同编号续接，再消去标号。未指定的所有边与时间保留真空权。因此 (5) 也可逐项从 $A-L$ 展开，两次容斥证明。

两份含星号的质量相等，因反读第二条指定路不改变它的访问集合。故
$$
 \tfrac12\mathbb E_\xi(R_\xi(f,g)-R_\xi(g,f))^2
     =\mathcal P(f,\theta f;\theta g,g)
                         -\mathcal P(f,\theta g;\theta f,g).          \tag{6}
$$
这个差在 [W 的磁链极限](../tensor/apply.md)恰为镜像内积的二阶 Gram 行列式。比如在偶周期磁化率端点取 $3/2<\rho<2$ 的二荷纪录，按 $1/\sqrt{g_R}$ 定标的固定非负光滑体窗 $f,g$ 位于镜面同一开侧，令 $B(f,g)=G(f,\theta g)$ 为极限两点，则 (6) 的极限为
$B(f,f) B(g,g)-B(f,g)^2$。先在足够大的偶周期环面用一对相对的半整割面，先取周期热力学极限，再取格距极限。右侧两种指定配对分别用两根不同实轴抽取，因而本步只需方差定标的四点 Wick 公式。

由 (3) 和 (4)，$G(f,\theta g)-H(f,g)=\mathbb E_\xi(L_\xi-C_\xi)$。此处不可逐份记录套用无荷时的直接路比较，见[固定穿边荷的反例](../schur/diamond.md)。
