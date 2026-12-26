# 删一条根闭迹的二点增量和三半下指数

**条件定理，研究推导待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，$G(x)=\langle z_0\bar z_x\rangle$，$X_R=\sum_{Q_R}G$。以下把[正源删点](../../large-charge/positiveobstacle.md)的有号障碍化为单步估计，允许损失增长至 $o(R)$。每一步只使用当前图的同号四点 Gram 型，且只对一个特定实表提出要求。不设二点指数或高斯性。

## 单步条件

固定 $L\ge2$，$I=Q_{LR}$。先取包含 $I$ 的任意有限自由格盒，$J$ 为该盒的原临界耦合。给定当前半径 $0<p_j\le1$，置 $q_j=p_j^2$，
$$
      F_{xy}=p_x p_y\langle z_x\bar z_y\rangle_{pJp},\quad x,y\in I .
$$
$F$ **只取 $I$ 主块**，图内其余点照常参与。按[根闭迹删除](../../non-gaussianity/interior/damping.md)从 $i\in I$ 到自身抽一条普通闭迹 $\gamma$，含两端半径时未归一化测度 $\Pi^p_{ii}$ 总质量 $q_i$。将每点 $q_j$ 减去本次实际时间 $T_j(\gamma)$，记新的主块为 $F'$。对实表 $f$ 写
$$
  B_i(f,f)=(Ff)_i^2-\frac12 q_i
          \left\langle \bar z_i^2\left(\sum_{j\in I} p_j f_j z_j\right)^2
                                            \right\rangle_{pJp}.
$$
这是[一条跨色开迹的 Gram 型](../../embedding/gram.md#一条跨色开迹给出的-gram-表示)，非负。

若每个固定 $L$ 均有 $b_R=b_R(L)=o(R)$，使上述图及半径上对 $i\in I$、实表 $f$ 一致成立
$$
 \boxed{\qquad
    \int \|(F'-F)f\|_{\ell^2(I)}^2\,d\Pi^p_{ii}
                           \le b_R B_i(f,f),
 \qquad}                                                            \tag{1}
$$
则存在 $\kappa>0$ 使
$$
                   \boxed{\quad X_R\gtrsim R^{3/2+\kappa}.\quad}    \tag{2}
$$
(1) 尚未证得。在[严格普通幂 (1)](../../large-charge/magneticpower.md)下，$C_L\sum_{Q_{2LR}}G^2$ 已是合格的 $b_R$。以下会明确可以怎样削弱 (1)，特别是无需任意小的 $B_i(f,f)$ 都能控制二点变化。

## 让噪声随删圈时间增长

取[低谷逆势](score.md#低谷位置的选择)的一枚试探势 $v$，写 $v_R=v(\cdot/R)$，支撑紧含于 $H=\{x_1>0\}$。$L$ 足够大，令 $S=I\setminus H$。在 $S$ 各点以当前速率 $q_i$ 激活上述根闭迹。写 $\mathcal G$ 为生成元。按[时间衰减 (3)](../../non-gaussianity/interior/damping.md#二点和一访)，有
$$
      f^{\mathsf T}(\mathcal G F) f
          =\sum_{i\in S}\big(B_i(f,f)-(Ff)_i^2\big).               \tag{3}
$$
取 $a_R=\max(1,b_R)$，$0\le t\le t_*=1/(2a_R)$，令
$$
        \lambda(t)=\frac{a_R}{1-t a_R},\qquad
        P=(F+\lambda \operatorname{Id})^{-1},\qquad
        f=P v_R,\quad E=v_R^{\mathsf T}P v_R .
$$
单步后取同一 $\lambda$ 的 $P'$。由配方或两次逆矩阵恒等式，
$$
     E'-E=-f^{\mathsf T}(F'-F) f+
                  [(F'-F)f]^{\mathsf T}P'[(F'-F)f] .
$$
$\|P'\|\le1/\lambda$。另一方面 $\partial_t E=-\lambda^2\|f\|_2^2$，且在 $i\in S$ 由于 $v_R(i)=0$ 有 $(Ff)_i=-\lambda f_i$。因此
$$
 \begin{aligned}
  (\partial_t+\mathcal G)E
  &\le -\lambda^2\sum_{i\in I\setminus S} f_i^2
       -\sum_{i\in S} B_i(f,f)
       +\lambda^{-1}\sum_{i\in S}
                        \int\|(F'-F)f\|_2^2\,d\Pi^p_{ii}\le0 .
 \end{aligned}                                                      \tag{4}
$$
这一步只需要最后的总和形式。还可将 $a_R$ 改为任意 $1\le a_R=o(R)$，仅在上述 $f=(F+\lambda\operatorname{Id})^{-1}v_R$ 及轨道上估计，甚至只要求
$$
 \int_0^{t_*}\mathbb E\left[
      \sum_{i\in S}\int[(F'-F)f]^{\mathsf T}P'[(F'-F)f]\,d\Pi^p_{ii}
           -\sum_{i\in S}B_i(f,f)\right]dt
                        \le o(R^3/X_R).                             \tag{5}
$$
(5) 允许先固定 $R$ 取热力学上极限，只需在下节所选列上成立。$P'$ 一项正是每次重新选择最优源所多付的费用。

## 测试的半空间代价

从全一半径出发，外部 $S$ 激活到 $t_*$。由 (4) 或 (5) 积分，终态 $\mathbb E E\le E_{\rm in}+o(R^3/X_R)$，有限盒生成元有界且 $\lambda$ 一直为正。记 $w$ 为[固定正源](../../large-charge/positiveobstacle.md)，$w_R=w(\cdot/R)$，支撑在 $I\cap H$。用 $X_R^{-1}w_R$ 试探终态逆能量，得
$$
 \begin{aligned}
 \frac{2}{R^3}\langle w_R,v_R\rangle-\frac{X_R}{R^3}E_{\rm in}
        \le\frac{\mathbb E\langle w_R,F(t_*)w_R\rangle}{R^3 X_R}
                                +O_w(a_R/X_R)+o(1).
 \end{aligned}                                                      \tag{6}
$$
初始 $E_{\rm in}$ 在热力学极限下至多为全格逆能量 $E_G(v_R)=\int |\widehat v_R|^2/\widehat G$，取归一 Haar 积分。确实前者的变分只允许 $I$ 中的源，且另加非负噪声。初始主块在自由穷竭下逐项收敛，故不需有限盒二点逼近速度。又 $X_R\gtrsim R$，故 $a_R/X_R\to0$。

现在写 $D_R=X_R^2/R^3$。若 (2) 对所有 $\kappa>0$ 均不成立，由[低谷选择](score.md#低谷位置的选择)取一列二进 $R$ 和固定 $w,v,\epsilon>0$，有 $D_R\le R^{\sigma/2}$，而
$$
     \frac2{R^3}\langle w_R,v_R\rangle-
       \frac{X_R}{R^3} E_G(v_R)
        \ge \frac{\langle w_R,G^- w_R\rangle}{R^3 X_R}+\epsilon ,
               \qquad G^-(x,y)=G(x-y)-G(x-\theta y)                \tag{7}
$$
其中 $\theta$ 反射第一坐标，$\sigma$ 取[镜像公式](../drift/image.md)的充分小指数。

## 只运行反距离量级以上的时间

按[时间衰减 (1)](../../non-gaussianity/interior/damping.md)，(6) 右侧的期望二点正是普通桥加权 $e^{-t_* T_S}$，$T_S=\sum_{i\in S}T_i$。对给定步列，若在 $S$ 中访问 $n$ 个不同点，则
$$
               \mathbb E[e^{-t_*T_S}\mid\text{步列}]
                              \le e^{-c t_* n}.                      \tag{8}
$$
由[真实时间密度](../../os/vector/suffix.md#时间密度)，给定其他点的总停留后，在点 $j$ 的停留次数为 $m\ge1$ 时，该点总时间 $u$ 在 $[0,1]$ 上的密度正比于 $u^{m-1}$ 乘余图配分。改变一个半径时配分比由六条边的总强度一致控制，故 $u\ge1/2$ 有固定正条件概率。用 $t_*\le1$ 逐点积分即证 (8)。

给定小常数 $\delta>0$。走出 $I$ 的普通桥，在热力学极限下按[镜面命中上界 (2)](../drift/image.md#不损失的方向)及滑动红外至多付 $C_w X_R/(L R^3)$。其余若曾到达 $\{x_1\le-\lceil\delta R\rceil\}$，必在 $S$ 至少访问 $\delta R$ 个不同点，故按 (8) 只留至多 $e^{-c\delta R t_*}$ 倍的全格二点。余下的路径用平移至 $-\lceil\delta R\rceil$ 的半空间镜像公式控制。移动镜像造成的窗积分误差至多 $O_w(\delta)$，用分离差分即可。合得
$$
 \limsup_R\limsup_{\rm vol}
   \frac{\mathbb E\langle w_R,F(t_*)w_R\rangle-
                              \langle w_R,G^- w_R\rangle}{R^3 X_R}
       \le C_w (1/L+\delta).
$$
这里 $Rt_*\to\infty$，无需在自然时间单位上证明穿越具有正时长。先取 $L$ 大，再取 $\delta$ 小，便与 (6)–(7) 矛盾。
