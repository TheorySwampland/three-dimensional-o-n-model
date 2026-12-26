# 分层的副本变换不再损失端点幂

**研究推导，待复核。** 沿用[单位区间上的端点预算](hardy.md)。以下给出条件结论。二次最优计划的费用、微分和热流下降若同有幂 $\lambda$，则[角增压转移](../centerstep/transfer.md)可用任意略小于 $\lambda$ 的幂。这里不取截断代价。每个尺度只取在该尺度附近的速度，按实际位移与边界距离之比选坏集，在全部副本上共同读取这个坏集。各尺度的坐标轴只在其开支撑内变动，补集逐点固定。

## 输入和结论

以 $B_1,B_2$ 表示[端点预算](hardy.md#端点与内插)的两项。给定 $D$ 后，记 $C_D(r)$ 为给 $p,q$ 分别加协方差 $rI$ 的标准高斯噪声后，代价 $|x-y|^2/2$ 的最优值。以下假设 $0<\lambda<1$，且
$$
  B_1+B_2\le C t^\lambda,\qquad
     \mathbb E[C_D(0)-C_D(r)]/n\le C r t^\lambda\quad(0<r\le1).      \tag{1}
$$
固定 $t$ 后可只要求各周期充分大，右式只需下文所用的有限个噪声尺度。取任意 $0<\lambda'<\lambda$，固定 $p_*>1$，$0<u\le1/(2p_*)$。角增压 $a_u$ 以实际平方半径为变量，$d x$ 表示逐点乘积，$x^B$ 表示在集合 $B$ 内改为一。则存在同一份随机集合 $B$，对每个 $\epsilon>0$ 有
$$
 \boxed{\begin{aligned}
     &\mathbb E|B|+H(B)\le Cn t^{\lambda'},\\
     &\frac1n\mathbb E[a_u(d X)-a_u(d Y^B)]
              \le\epsilon\,g_n(2p_*u)+C_{\epsilon,p_*} t^{\lambda'} .
 \end{aligned}}                                                       \tag{2}
$$
由[单位区间费用](unit.md#费用)已有 $B_2=O(t^{0.50482})$。目前尚未把 $B_1$ 和 (1) 的热流项提高到大于 $1/2$ 的幂。若有这一提高，则[各平面比较及迭代](../centerstep/center.md#比较各平面)可取四张平面。

## 共同坏集和分层

选 $0<\kappa<\min(\lambda-\lambda',\lambda)/20$，取 $\tau=t^\kappa$，$R=\lceil t^{-\kappa}\rceil$。记
$$
       B=\{i:\delta_i>\tau\min(X_i,1-Y_i)\},\qquad r(w)=w(1-w).
$$
由[端点估计 (1)](hardy.md#端点与内插)取 $\eta=t^2$，有
$$
 \begin{aligned}
  &\mathbb E|B|+H(B)\le C n t^{\lambda-3\kappa},\\
  &\mathbb E_\circ\left[
           \mathbf1_{\{i\notin B\}}(\delta_i/r(W_{s,i}))^2\right]
                   \le C t^{\lambda-\kappa},\qquad
     \mathbf1_{\{i\notin B\}}\delta_i\le C\tau r(W_{s,i}).
 \end{aligned}                                                       \tag{3}
$$
坏集以外 $W_{s,i}\ge(1-\tau)X_i$ 和 $1-W_{s,i}\ge(1-\tau)(1-Y_i)$。用二值熵的凹性得到坏集熵界。

取光滑非负函数 $\psi$，支撑在 $[1/2,2]$，内部正，且
$\sum_{j\in\mathbb Z}\psi(2^j x)^2=1$ 于 $x>0$。例如用一张正光滑鼓包除以其各二进缩放的平方和开根。只取二进数 $b=2^{-j}\in[t^4,1]$。记
$$
         \varphi_b(w)=\psi(r(w)/b),\qquad
            v_i(W_s)=\mathbf1_{\{i\notin B\}}
                                  \varphi_b(W_{s,i})\,\delta_i .
$$
每一档各自使用一套 $v$。在 $\varphi_b>0$ 的每个开区间内，取坐标 $z$ 满足 $dw/dz=\varphi_b(w)$，令区间中点对应零。因为光滑函数在区间端点为零，这给到实轴的双射。若 $i\in B$ 或 $\varphi_b(W_{s,i})=0$，则该坐标不变动，称为固定坐标，余者称为活动坐标。

在给定 $D,B$ 和固定坐标后，只对活动坐标作微分。$v$ 在这些坐标上是 $f_s(w(z))$ 的梯度，$f_s$ 见[端点预算 (2)](hardy.md#端点与内插)。设 $J_s=D_z v$，$r_s=s(1-s)$。有
$$
 \begin{aligned}
  &|v_i|\le C\tau b,\qquad
       -C s^{-1}I\preceq J_s\preceq C(1-s)^{-1}I,\\
  &\frac1n\int_0^1\mathbb E
          [\|J_s\|_{\rm HS}^2+|v|^2/b^2]\,ds\le C t^{\lambda-\kappa},\\
  &\frac1n\int_0^1\mathbb E
       |v-\mathbb E(v\mid W_s+\sigma G,D,B)|^2\,ds
                          \le C \sigma^2 t^{\lambda-2\kappa}.
 \end{aligned}                                                       \tag{4}
$$
$G$ 是独立标准高斯。前两行用
$J_s=\varphi_b D^2 f_s\,\varphi_b+\operatorname{diag}(\varphi_b\varphi_b'\delta)$
在活动坐标的压缩，并用 $|\varphi_b'|\le C/b$、(3) 和[直段的 Hessian 预算](hardy.md#端点与内插)。

第三行先对 $\delta$ 用[热流后的速度 (1)](../centerstep/heat.md#观测后的速度)的证明。在二次代价时，Jensen 缺口恰为条件方差的一半，(1) 给出 $C\sigma^2 t^\lambda$。先不读 $B$，再读 $B$ 只使平均误差下降。对给定这些资料后的两份后验 $w,w'$，逐坐标有
$$
          |\varphi_b(w)-\varphi_b(w')|
                         \le C|w-w'|/r(w').
$$
$r(w')\le4b$ 时用普通导数界，$r(w')>4b$ 时两值不同就必须相距至少 $r(w')/2$。把两份差中该项乘以第二份的 $\delta_i'$ 并限制在 $B^c$。由 (3) 控制比值的二阶矩及一致上界，$w_i-w_i'$ 的每个固定阶范数至多 $C_l\sigma$，故 Hölder 取充分大阶即得第三行。

## 活动区间上的单射

用[副本混合的两个实验](../centerstep/skew.md#三组读数)，起始噪声一，末档首次满足 $\sigma_J\le t^8$。一处改动是各份后验所用资料都加上**同一个** $B$。实际联合律 $\Pi$ 从第零份 $W^0,D,B$ 出发，给定读数、$D,B$ 后独立抽取其它副本。参考律 $\Pi_0$ 先独立抽取实际 $B$ 的边缘，$W^0,D$ 用 $\mu$，所有新表只用 $D$ 及相应的噪声观测作普通后验。由链式熵，
$$
  D_{\rm KL}(\Pi\Vert\Pi_0)
   \le(2R+1)[D_{\rm KL}(\rho_s\Vert\mu)+H(B)]
                        \le C n t^{\lambda-4\kappa} .                \tag{5}
$$
确实每份新表所付平均后验熵不大于原来 $W^0,D,B$ 的联合相对熵。内插熵用[端点预算 (2)](hardy.md#端点与内插)。

按副本堆叠速度为 $\mathbf v$，以 $\epsilon_s=1$ 于 $s\le1/2$、其余取 $-1$，置 $\mathbf u=\epsilon_s\mathbf v$。取[副本矩阵 (2)](../centerstep/skew.md#矩阵)的 $L$，系数 $a>0$ 足够小。令 $P_A$ 为所有活动坐标的正交投影，使用
$$
     L_A=P_A L P_A,\qquad d'=L_A\mathbf u,\qquad
            \mathbf z\longmapsto \mathbf z+d' .                     \tag{6}
$$
所有固定坐标不动。活动坐标始终留在原来的开区间，因而各坐标是否活动、所在区间和全部固定值均能恢复。可以固定这些资料及 $D,B$、读数后在活动坐标中换元，参考密度的分部归一化因子不受影响。无需支付区间标号的熵。

这里需要单射只在实际支持的满测子集上成立。固定上述资料，取该子集任意两点，记差为 $\Delta$。则
$$
        \Delta \mathbf z\cdot\Delta\mathbf u\le C_0|\Delta\mathbf z|^2,
              \qquad
          |\Delta\mathbf u|\le (C_0/r_s)|\Delta\mathbf z|.
                                                                    \tag{7}
$$
这是因为在两端以 $dw/dz=\varphi_b$ 把第一式左边改成
$\epsilon_s\Delta\mathbf w\cdot\Delta\nabla f_s$ 的各份之和，误差至多
$C\tau|\Delta\mathbf z|^2$。逐坐标 Taylor 误差用 $|d^2w/dz^2|\le C/b$，两端的活动梯度都至多 $C\tau b$。再用 $f_s$ 的原始单边二阶界和 $|\Delta\mathbf w|\le|\Delta\mathbf z|$ 即得。第二式同理用原始双边界。因而不要求两个实际点之间的整条线段都满足好比例。

原矩阵满足 $-\operatorname{Sym}L\succeq L^{\mathsf T}L/(2a)$，压缩后同样有
$-\operatorname{Sym}L_A\succeq L_A^{\mathsf T} L_A/(2a)$。其核与转置的核相同，故在像上可逆且逆的对称部分至多 $-I/(2a)$。于是由 (7) 和[行列式论证](../centerstep/skew.md#单射及行列式)，(6) 及反向小步 $\mathbf z-\ell_s d'$ 都在所需集合上单射，$\ell_s=c_0r_s$，$c_0$ 充分小。以 $J_*=D_{\mathbf z}\mathbf u$ 表示活动微分，对 $\xi=1,-\ell_s$，
$$
  \left|\log\det(I+\xi L_A J_*)-\xi\operatorname{tr}(L_AJ_*)\right|
                             \le C\xi^2\|J_*\|_{\rm HS}^2 .
$$
固定坐标及活动分支后，在开区间的坐标中速度有局部 Lipschitz 延拓，故可在上述可测集合使用面积公式。

## 费用与放大

在每次实验令 $\sigma$ 是较粗噪声，起始实验取一。由 (4) 和 $\|P_A L\|\le C$，
$$
 \begin{aligned}
    &|d_i^{\prime\,a}|\le C\sqrt R\,\tau b,\\
    &\frac1n\int_0^1\mathbb E\left[
           \|J_*\|_{\rm HS}^2+(b^{-2}+\sigma^{-2})|d'|^2\right]ds
                           \le C R t^{\lambda-2\kappa}.
 \end{aligned}                                                       \tag{8}
$$
增量实验中的 $\sigma^{-2}$ 项先用 $P_A\mathbf u=\mathbf u$，再在 $L$ 之前减去所有副本共同的第零份速度向量，因为 $L$ 消灭这样的向量。这里用的是未压缩的 $L$。每个副本与第零份给定相应读数和 $D,B$ 后仍为同一后验的两次独立抽样。由 (4) 第三行得到该项。

在活动坐标上，$\log w,\log(1-w),\log\varphi_b(w)$ 作为 $z$ 的函数，一阶、二阶导数分别至多 $C/b,C/b^2$，因为 $\min(w,1-w)\ge c b$，且 $|\varphi_b''|\le C/b^2$。故[参考密度的余项](../centerstep/skew.md#熵的费用)完全适用。普通角配分的自然参数现在为 $\log(d_i w_i)$ 及 $\log(d_i(1-w_i))$，导数不变。按该文同时使用反向小步，设 $L_s$ 为密度及行列式的一阶总费用，$E_s$ 为二阶余项系数。用 (5)、(8)，将标准高斯截至 $t^{-\kappa/4}$，有
$$
      L_s\le D_{\rm KL}(\Pi\Vert\Pi_0)/\ell_s+\ell_s E_s,
       \qquad n^{-1}\int_{t^2}^{1-t^2} E_s\,ds\le C t^{\lambda-4\kappa}.
$$
故 $L_s$ 的同一区间积分除以 $n$ 至多 $C t^{\lambda-5\kappa}$。

设 $\mathcal A(w)=F_u(d w^B)-F(d w)$，$F_u,F$ 为相应偏移和普通角对数配分。仍有[固定坏集的增压 (2)](../centerstep/transfer.md#例外位置与费用)，因为零偏移下给定其它点后单位区间密度与常数一致可比。对 $w=W_s$，
$$
          n^{-1}\mathbb E a_{2u}(d w^B)
             \le C_{p_*}\,[g_n(2p_*u)+t^{\lambda-4\kappa}]
                           =:C_{p_*} Q_n .
$$
取 $G_i=\mathbf1_{\{i\notin B\}}\varphi_b(w_i)\partial_{w_i}\mathcal A(w)$。它非负且至多 $C N_i(d w^B,u)/b$。按[第零份切平面的消项](../centerstep/transfer.md#在副本上测试偏移的切平面)，先把参考密度里的 $F(d w)$ 与 $\mathcal A$ 中的负项消去。在偏移到访数小于 $K=t^{-\kappa/4}$ 的部分，二阶项按 (8) 每体积至多付 $C K R t^{\lambda-2\kappa}$。其余用
$|d_i^{\prime\,0}|^2/b^2\le C R\tau^2$ 及[到访尾 (4)](../centerstep/transfer.md#例外位置与费用)，每体积至多付 $C R\tau^2(Q_n+e^{-K})$。坏集内没有位移。因此
$$
 \frac1n\int_{t^2}^{1-t^2}\mathbb E
                   \sum_i G_i(W^0) d_i^{\prime\,0}\,ds
         \le C_{p_*}[g_n(2p_*u)+t^{\lambda-6\kappa}].                \tag{9}
$$
第零份固定坐标上的 $G_i$ 为零，故该内积可直接用 $L\mathbf u$ 代替 $d'$。于是[相邻尺度相减](../centerstep/transfer.md#相邻尺度相减)仍适用，只在各条件期望中多读 $B$。最后一个噪声尺度按 (4) 及 Cauchy 在到访截断内付 $C K\sigma_J/b$，截断外付 $C\tau(Q_n+e^{-K})$。由于 $\sigma_J\le t^8$ 且 $b\ge t^4$，每个二进档得到
$$
 \frac1n\int_{t^2}^{1-t^2}\mathbb E
      \sum_{i\notin B}\varphi_b(W_{s,i})^2\delta_i
                                    \partial_{w_i}\mathcal A(W_s)\,ds
 \le C_{p_*}\left[
       \left(\frac{\log(2/t)}{\sqrt R}+\tau\right)g_n(2p_*u)
                    +t^{\lambda-7\kappa}\right].
$$
所有这些系数对档一致。求和只多付一个对数。未补齐的平方权只在 $r(W_{s,i})\le 2t^4$，且在好点上 $\delta_i/W_{s,i}\le C\tau$。用[加权到访 (5)](../centerstep/transfer.md#例外位置与费用)，仅这部分每体积至多付 $C_{p_*}[\tau Q_n+\tau t^4]$，因为相应点 $\delta_i\le C\tau t^4$。坏点的偏导为非正，时间两端共 $2t^2$ 的区间用同一到访估计至多付 $O(t^2)$。沿 $W_s$ 积分，最后用
$a_u(d X)\le \mathcal A(X)$ 和 $\mathcal A(Y)\le a_u(d Y^B)+C|B|$ 即证 (2)。
