# 用一次横向旋转消去半径端点损失

**研究推导，待复核。** 沿用 [四分量的纵横响应](response.md) 的有限图假设与符号。本页补齐横向响应的上界，
$$
          \boxed{\qquad
          0\le B_i\asymp T_{ij}\asymp B_j,\qquad A_{ij}\ge T_{ij}/3 .
          \qquad}                                                     \tag{1}
$$
常数仍只依赖 $l,L,D$，不限制纵向单项式 $F$ 的次数。证明先取一块二维横向投影，以其补半径的平方为权读边能量，随后在三维横向空间转动。

## 带权边能量

写 $V_i=(Y_i,Z_i,W_i)$，$a_i=Z_i^2+W_i^2$，$P_e=Z_i Z_j+W_i W_j$，$H_e=\langle P_e\mid a\rangle$，$g=\langle F\mid a\rangle$。仍用半径平方表的 FKG 律 $\lambda$。取 $z=a_i$，给定这一坐标后记余表律为 $\lambda_z$，$G(z)=\lambda_z g(z,\cdot)$。则
$$
      \boxed{\qquad
          |\operatorname{Cov}(F,(1-a_i)P_e)|\le C B_i .
           \qquad}                                                    \tag{2}
$$
事实上，$G$ 递减。设两块条件配分的乘积为 $Z(a)$。对 $0<z<1$，
$$
 \begin{aligned}
       -G'(z)
         &= -\lambda_z\partial_z g+
                     \operatorname{Cov}_{\lambda_z}(-g,\partial_z\log Z)\\
         &\ge \frac{K_e}{2z}\operatorname{Cov}_{\lambda_z}(-g,H_e).
 \end{aligned}                                                        \tag{3}
$$
第一项非负。$ZW$ 块的对数导数为 $\sum_{f\ni i} K_f H_f/(2z)$，每项对余表递增。$XY$ 块的对数导数也递增，这是两块的混合对数偏导符号。因而可按条件 FKG 只留右侧一项。以上只在开区间求导，余表积分换序可先限 $z$ 于紧子区间，导数只涉及触及 $i$ 的有限项。

$z$ 的密度在固定的 $[c,C]$ 内。由 (3) 得
$$
 \mathbb E_\lambda\big[(1-z)\operatorname{Cov}_{\lambda_z}(-g,H_e)\big]
       \le C \int_0^1 z(1-z)(-G'(z))\,dz
       \le C'\operatorname{Cov}_{\lambda}(-g,a_i)
       =\tfrac23 C' B_i .
$$
最后比较只须对递增读数 $\mathbf1_{z>s}$ 核对，因为两侧均可对 $-G$ 的增量积分。阈值读数的左边积分为 $s(1-s)$，右侧的协方差为上下段概率的积乘两段条件均值差，后者以固定正数为下界。同理，$G(z)$ 与任意绝对值至多一的单变量测试的协方差绝对值也至多为 $C B_i$。取测试为 $(1-z)\lambda_z H_e$，再用给定 $a$ 后两块独立，就得到 (2)。

## 转回三维横向点积

记 $T=V_i\cdot V_j$，$x=X_i^2$。用一个均匀方向 $n\in S^2$ 作 $Y$ 轴，$a_i=|V_i|^2-(n\cdot V_i)^2$，$P_e=T-(n\cdot V_i)(n\cdot V_j)$。由球面二阶与四阶矩，
$$
 \begin{aligned}
    \mathbb E_n[(1-a_i)P_e]
       &= \tfrac23 x T +(\tfrac13-\tfrac15)|V_i|^2 T
         =\tfrac{2}{15}(1+4x)T .
 \end{aligned}                                                        \tag{4}
$$
原作用与 $F$ 在横向共同转动下不变，故 (2) 控制
$|\operatorname{Cov}(F,T)+4\operatorname{Cov}(F,xT)|$。

还须单侧控制第二项。记 $Q_i=\langle x\mid a\rangle$，则
$$
 \operatorname{Cov}(F,xT)
  =\tfrac32\left[
       \mathbb E_\lambda H_e\,\operatorname{Cov}(F,x\mid a)
                      +\operatorname{Cov}_\lambda(g,Q_i H_e)\right]
  \le\tfrac32 B_i .                                                   \tag{5}
$$
等式用转动后 $P_e$ 平均为 $2T/3$，以及条件独立。条件协方差非负，$0\le H_e\le1$。又 $g,Q_i,1-H_e$ 均递减，后两项非负，所以
$\operatorname{Cov}_\lambda(g,Q_i(1-H_e))\ge0$。这就证明了 (5)。因 $T_e=-\operatorname{Cov}(F,T)$，将 (4)、(5) 合用即得 $T_e\le C B_i$。交换两端，再引 [下界 (1)](response.md) 即得 (1)。

## 两个扰动的等价

在三维齐次参数上，对 $\beta$ 的任意正紧区间存在 $c,C>0$ 及 $t_0>0$，使 $0\le t\le t_0$ 时
$$
       m_X(\beta,\beta,c t)
          \le m_X(\beta,\beta-t,0)
          \le m_X(\beta,\beta,C t).                                  \tag{6}
$$
下界见 [单点易轴的传递](response.md#传递单点易轴)。上界在有限偶环面以 $F=X_0$ 将 (1) 求和，把 $K$ 由 $\beta-t$ 升至 $\beta$，同时以足够快的固定速度将 $u$ 从零升至 $Ct$。先固定参数上界，如 $u\le1$，取到比较常数后再缩小 $t_0$ 即可。沿途磁化不减，对场积分后取体极限及压强右导数即得 (6)。

特别地，若能由 $\beta\in\mathcal D_4$ 推出任意弱横向减键引起有序，即可同时得到任意弱的单点易轴与单轴增键有序。这里尚未给出这个起始蕴含。
