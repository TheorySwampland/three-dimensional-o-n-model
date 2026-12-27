# 用一对反号辅助腿同时分摊全部二荷位置

**研究推导，待复核。** 本页先在有限零场铁磁球面图上证明。任意整数 $N\ge2$，实际半径可变。所有磁腿只用同一对实轴，$z=s^1+\mathrm i s^2$，$\bar z$ 为其共轭。标号用非负窗，允许重合，归一化含在各窗中。以下把 $z_w,\bar z_w$ 简写成 $w^+,w^-$。给非负窗 $F,Y,W$，假设 $V(Y,F)=\langle z_Y\bar z_F\rangle\ge1$。$Y$ 是辅助腿，$W$ 可任意弱，不用 $V(W,W)$。

## 奇偶交替的交换

取 $k$ 枚标签 $D_i$，各为真正 $z_{x_i}^2$ 或 $\bar z_{x_i}^2$ 乘任意正数。对 $t_i\ge0$ 置
$$
 C_t(P)=\left\langle P\prod_{i=1}^k(1+t_i D_i)\right\rangle,\qquad
 C_I(P)=\left\langle P\prod_{i\in I}D_i\right\rangle .
$$
$P$ 是若干磁腿的积。所有系数均非负，零场总荷不平衡时相应系数为零。置 $\epsilon=(-1)^k$，取
$$
                  U=W^-,\qquad v=F^\epsilon,\qquad
                  y=Y^\epsilon,\qquad h=F^{-\epsilon}.
$$
则
$$
 \boxed{\qquad
      C_t(Uv)\le 3\big[
            C_t(1) C_t(Uvyh)
             + C_t(vh) C_t(Uy)
             + C_t(vy) C_t(Uh)\big].
      \qquad}                                                       \tag{1}
$$
末项 $C_t(Uh)$ 的次数至多 $k-1$。因为 $Uh$ 的 $F$ 符号相反，可非零的系数只能用与 $k$ 奇偶相反的标签数。

为证，每份 $1+t_iD_i$ 在 $-\mathrm i z,-\mathrm i\bar z$ 的实稳定变量上分解成两个实一次因子。因此插入这些背景以后，其余线性标签的多仿式仍在右半平面稳定，见[实锥的一次因子](../blocktilt/boost.md#实锥)。只含偶数标号的项，系数非负。用[偶表交换 (3)](../radiallaw/charge.md#任意标号同时换表)于 $Uv,yh$，把 $U$ 和其余任一枚标签同时换表。该证明只用多仿式的上述三个性质，故允许每处二荷独立选正负号及强度。平方后用 $C_t(yh)\ge V(Y,F)\ge1$ 即得 (1)。这里没有对保留二荷背景的两份非齐次式直接作反号对数导数。

## 每个位置总指数恰为一

将 (1) 方括号内三项依次写作 $\sum_\lambda \mathcal M_\lambda(t)\mathcal S_\lambda(t)$，每份 $\mathcal M$ 不带 $W$，每份 $\mathcal S$ 恰有一枚 $W$。下标 $I,J$ 表取相应系数。对指标 $\gamma=(\lambda,I,J)$ 取非负权 $p_\gamma$，满足
$$
       \sum_\gamma p_\gamma=1,\qquad
       \sum_\gamma p_\gamma
                (\mathbf1_{\{i\in I\}}+\mathbf1_{\{i\in J\}})=1
                     \quad(1\le i\le k).
$$
记这个固定多面体的顶点集为 $\mathcal P$。则
$$
      C_{[k]}(Uv)\le C_k
         \sum_{p\in\mathcal P}
                 \prod_\gamma
             (\mathcal M_{\lambda,I}\mathcal S_{\lambda,J})^{p_\gamma}.
                                                                      \tag{2}
$$
零次幂取一。确实用 $C_t(Uv)\ge(\prod t_i)C_{[k]}(Uv)$，令 $t_i=e^{s_i}$，把右边各项之和用项数乘最大项上控。取对数后关于 $s$ 求下确界，即为仿射函数最大值的线性规划。常数为 $\log(\mathcal M_{\lambda,I}\mathcal S_{\lambda,J})$，斜率为 $\mathbf1_I+\mathbf1_J-\mathbf1$。对偶问题要求斜率加权平均为零，故恰为上述多面体。可先给每项常数取对数以前加 $\eta>0$，最后令 $\eta\downarrow0$。此处用**每个** $t_i$ 单独优化。

给各 $x_i$ 独立的概率测度。可只在一份位置限制 $E_{[k]}$ 内积分，假设各子表限制 $E_I$ 都被它蕴含，比如要求每对位置分离至少给定距离。给系数乘本身位置限制后再积分，记作上横线。则
$$
        \boxed{\qquad
           \overline{C_{[k]}(Uv)}
               \le C_k\sum_{p\in\mathcal P}\prod_\gamma
                   (\overline{\mathcal M_{\lambda,I}}\,
                    \overline{\mathcal S_{\lambda,J}})^{p_\gamma}.
               \qquad}                                               \tag{3}
$$
在 (2) 右边先给两个系数分别乘自己的子表限制。将乘积拆成单份 $\mathcal M,\mathcal S$ 因子，**即使 $I,J$ 相交也分别算指数**。对每个变量依次用 Hölder，涉及该变量的全部指数和为一，便得到 (3)。不需要任一系数对位置的二阶矩。

## 只有一份弱端预算

允许另有参数 $\omega$，各位置测度和图由它确定。取 $\omega$ 的概率或次概率积分 $\mathbb E$。设 $B>0$，在全部所用位置表及其子表上有
$$
 \begin{aligned}
     \overline{\mathcal M_{\lambda,I}}&\le C B^{|I|}
                                  &&(\lambda=1,2,3),\\
     \mathbb E\,\overline{\mathcal S_{\lambda,J}}&\le C D B^{|J|}
                                  &&(\lambda=1,2).
 \end{aligned}                                                       \tag{4}
$$
则
$$
      \boxed{\qquad
          \mathbb E\,\overline{C_{[k]}(W^- F^{(-1)^k})}
                                   \le C'_{k,C} D B^k.
             \qquad}                                                 \tag{5}
$$
包括 $k=0$，此时 $C_t(vy)=0$。分母 $V(Y,F)$ 不做平均，要求已在各图上有正底。若只要求逐图的结论，$\omega$ 取单点即可。

确实按 $k$ 归纳。末项的 $\mathcal S_{3,J}$ 要么为零，要么为同一命题在 $|J|<k$ 时的左边系数，故也有 (4) 的第二行。将 $\mathcal M$ 的上界代入 (3)，再对 $\omega$ 作一次 Hölder，各 $\mathcal S$ 的总指数只有一，$B$ 的总指数正是 $k$。这使弱端预算 $D$ 在全部阶只出现一次。若只对一组先选的参数使用 (4)，可在同一个好事件上乘指示取积分。这里只允许先把不带远端的各项作共同的上界，第二行中的远端量无需逐图估计。
