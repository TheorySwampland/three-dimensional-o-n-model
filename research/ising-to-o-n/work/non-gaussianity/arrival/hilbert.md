# 远处净一荷读数的 Hilbert–Schmidt 界

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定有限 $N\ge2$，取[偶周期磁化率端点](../../continuity/endpoint.md)的平移不变态，先送热力学极限。这里将[净一荷记录的有限图不等式](triple.md#净一荷记录的有限图不等式)同时用于一个实向量空间里的所有反端。关键是令其分母对应的两个导数都接近中性读数的无条件期望，第二次导数留下的主项恰为一份完整的 $S_p$。因此最后对方向求和时不花维数倍的主项。

## 结论

记 $z=s^1+\mathrm i s^2$，$V(p,d)=\langle z_p\bar z_d\rangle$。令 $p$ 是格点概率，$d_i$ 是任意 $n$ 个实格点窗，全部支在 $Q_b=[-b,b]^3$，$b\ge1$。要求
$$
              \|d_i\|_1\le C_0 b,\qquad V(p,|d_i|)\le C_0 .
$$
令
$$
 \begin{aligned}
   S_{ij}&= V(p,d_i)V(p,d_j)-\tfrac12
                        \langle z_p^2\bar z_{d_i}\bar z_{d_j}\rangle,\\
   Y_i&=\tfrac12 z_p^2\bar z_{d_i}-V(p,d_i)z_p,\\
   K_{ij}(D)&=D\langle Y_i\Theta_D Y_j\rangle .
 \end{aligned}
$$
$\Theta_D$ 是关于距原点 $D$ 的任一坐标整面反射加复共轭，$D$ 二进。$S$ 和 $K$ 都是实半正定矩阵，前者见[负荷端的半正定性](../summable/average.md#两对变量的正性)。存在固定 $C,\alpha>0$，对 $D\ge C b$ 及每个 $\epsilon>0$ 有
$$
 \boxed{\qquad
         \operatorname{tr}[(S+\epsilon I)^{-1}K(D)]
                 \le C\left[1+\frac{n^2}{\epsilon}(b/D)^\alpha\right].
       \qquad}                                                       \tag{1}
$$
常数可依赖 $C_0$。特别 $\epsilon=n^{-A}$ 时只需 $\log_2(D/b)\ge C_A\log(2+n)$，左边就有固定常数上界。这里不要求 $p$ 平滑，不需要二荷振幅下界。$S$ 上的正则项允许各个方向任意接近线性相关。

## 两种中性词和一枚普通窗

写 $v_i=V(p,d_i)$，令
$$
 \begin{aligned}
       H_i&=z_p\bar z_{d_i}-v_i,\\
       H_{ij}&=\tfrac12 z_p^2\bar z_{d_i}\bar z_{d_j}
                                   -(v_i v_j-S_{ij}).
 \end{aligned}
$$
两个词均有零均值。对任一这样的 $H$，任意高至多 $C D^{-5/2}$、支在 $Q_{cD}$ 的非负窗 $q$，$c$ 固定充分小，有
$$
                  \|H z_q\|_{\Theta_{D/2}}\lesssim (b/D)^\alpha .    \tag{2}
$$
这里及下文允许减小固定的 $\alpha>0$。

先在六个方向距原点 $4b$ 左右的整面估计 $H$ 的反射平方。每个词都可以把 $p$ 乘 $\sqrt b$，把每枚 $d_i$ 除以 $\sqrt b$。用[同号源逐行比较](../plateau/planar.md#每条腿的对数费用)，跨面二点由总质量和红外点值界上控，同侧允许的配对只需 $V(p,|d_i|)$，故各平方有常数界。由[远面传播](../../continuity/prediction.md#结论)，在六个方向距 $s\ge Cb$ 的整面上 $\|H\|_{\Theta_s}\lesssim\sqrt{b/s}$。

将 $q$ 分成距原点 $\le Cb$ 的部分及尺度 $s\ge Cb$ 的二进壳。一个壳按绝对值最大的坐标及其符号分成至多六份。把每一份取出 $(s/D)^{5/2}$，所余 $q'$ 高至多 $C s^{-5/2}$，在某一个方向上完全位于 $c_1 s$ 以外，支在 $Q_{2s}$。在这个方向的所有距原点 $\ge 8s$ 的整面上，
$$
                      \|H z_{q'}\|_\Theta\lesssim(b/s)^{1/4} .
$$
确实用[前侧一带](front.md#中间一带)的证明，只取其中 $n=2$。将 $H$ 投影至它与 $q'$ 间距原点 $c_1 s/3$ 左右的整面，所得向量 $u$ 的二阶范数至多 $C\sqrt{b/s}$。在两张整面间插入 $z_{q'}$ 的传递 $A$ 满足
$$
                \|Au\|\le\|u\|^{1/2}
                                      \langle u,(A^*A)^2u\rangle^{1/4} .
$$
第四次量两头是 $H$ 及其镜像，中间有四份普通窗。把每个端组的单位取为 $\sqrt s\,p,d_i/\sqrt s$。组间均有正比例 $s$ 间隙，组内仍只用 $V(p,|d_i|)$，所以第四次量有常数界。任一其它方向的整面用同样单位直接作反射平方，得常数界，因 $V(q',|d_i|/\sqrt s)\lesssim b/s$。于是用[两次旋转换面 (1)](../reconnect/turn.md#一个方向的估计传到六个方向)，取 $k=1$，只要 $c$ 足够小，全部方向在 $D/2$ 都得到 $C(b/s)^{1/32}$。距原点 $\le Cb$ 的部分用 $s=Cb$ 的单位和直接常数界。乘回各份 $(s/D)^{5/2}$ 后求和即得 (2)。

## 逐份记录上的方向不等式

换到距原点 $D-1/2$ 的半整镜面。取 $P=\sqrt D\,p,\ A_i=d_i/\sqrt D$。取固定小 $\rho>0$，令 $q$ 在 $Q_{4\rho D}$ 上等于 $D^{-5/2}$，其余处零，满足 (2)。对 $|x|_\infty\le\rho D$ 将全部窗一起平移 $x$，以下先略去平移下标。对有限偶周期图的[净一荷割缝](../plateau/seamfield.md#平面副本与实高斯变量)，记单侧积分为 $[\cdot]_\lambda$，置 $m=[z_P]_\lambda,\ l=[z_q]_\lambda$。在非零记录上 $m,l>0$，因为盒内正边连通。用同一有限图上的 $v_i,S_{ij}$。定义
$$
 \begin{aligned}
        B_i &= [\sqrt D\, Y_i]_\lambda ,\\
        T_i &= [H_i z_q]_\lambda ,\\
        E_{ij}&=[(H_{ij}-v_i H_j-v_j H_i)z_q]_\lambda .
 \end{aligned}
$$
对任意实列 $a$，置 $A=\sum_i a_i A_i$，$v=\sum_i a_i v_i$。对带正源 $P$、反源 $t A$ 的单侧积分及其沿正源 $q$ 的一次导数，同时乘 $e^{-vt}$，记为 $G(t),F(t)$。净一荷给
$$
 \begin{aligned}
          G(0)&=m,  &G'(0)&=a^{\mathsf T}B,\\
          F(0)&=l,  &F'(0)&=a^{\mathsf T}T,
              &F''(0)&=-l\,a^{\mathsf T}Sa+a^{\mathsf T}E a .
 \end{aligned}
$$
最后一式的未中心化项是 $[z_P^2\bar z_A^2 z_q]_\lambda/2$。按[净一荷不等式 (2)](triple.md#净一荷记录的有限图不等式)及其[共同扣掉一次项](triple.md#风险项中的普通二点可以先扣掉)的形式，
$$
 \left(\frac{a^{\mathsf T}B}{m}-\frac{a^{\mathsf T}T}{l}\right)^2
       \le \frac{(a^{\mathsf T}T)^2}{l^2}
                       +a^{\mathsf T}Sa-\frac{a^{\mathsf T}E a}{l} .
$$
因此在这份记录上对所有 $a^{\mathsf T}(S+\epsilon I)a\le1$，同时有
$$
      |a^{\mathsf T} B|
          \le m+\frac m l\left(2\epsilon^{-1/2}|T|_2
                         +\sqrt{l\,\epsilon^{-1}\|E\|_{\rm HS}}\right).
                                                                    \tag{3}
$$
这里 $|T|_2$ 是指标 $i$ 上的欧氏范数。用完整椭球取上确界是保住主项的步骤。

## 共同平移以后取迹

用[整词平移下界 (2)](../plateau/spread.md#整体平移)选同一份格点概率 $\mu$，支在 $Q_{\rho D}$，高度至多 $C_\rho D^{-3}$。构造只用镜距和所留的间隙，对全部线性组合适用。把上节的平移下标补回，取 $q_-,q_+$ 在 $Q_{2\rho D},Q_{6\rho D}$ 上分别等于 $D^{-5/2}$，其余处零，置 $l_\pm=[z_{q_\pm}]_\lambda$。放大 $D/b$ 的固定下界后，逐记录有
$$
        l_-\le l_x\le l_+,\qquad
              \sum_x\mu(x)m_x\le C l_-,\qquad
              \sum_x\mu(x)m_x/l_x\le C .
$$
第二项是因为 $\sum_x\mu(x)\tau_x P\le C q_-$。置 $\bar B=\sum_x\mu(x)B_x$，$T_*^2=\sum_i\max_x|T_{x,i}|^2$，$E_*^2=\sum_{ij}\max_x |E_{x,ij}|^2$。由 (3) 的上确界，
$$
        \bar B^{\mathsf T}(S+\epsilon I)^{-1}\bar B
             \lesssim l_+^2+\epsilon^{-1}T_*^2
                                  +\epsilon^{-1} l_+ E_* .          \tag{4}
$$
这一步不需对 $l_x$ 取逆矩。

对缝积分再取热力学上极限，$\|l_+\|_2\lesssim1$，由反射粘合及二点界。对 $T_*,E_*$ 中每一项用[整词最大值 (5)](../summable/collar.md#两个最大值的证明)的第二个估计。这里全部标签一起移动，平方积分仍是物理反射平方；三向差分和转移锥适用于每个带号局部词。取距原点 $D/2$ 的整面作较近面，由 (2) 得
$$
                \|T_*\|_2\lesssim\sqrt n\,(b/D)^\alpha,\qquad
                \|E_*\|_2\lesssim n\,(b/D)^\alpha .
$$
在 (4) 中用 Cauchy 即得到 (1) 右侧的上界。左侧粘回就是对平移后反射矩阵取迹。对 $(S+\epsilon I)^{-1/2}$ 的每一列用同一平移下界，原整面还可先向内移半格用转移压缩，故原矩阵的迹也有同一上界。固定 $D,n$ 时所涉物理读数只有有限多项，有限周期图上的 $S,v_i$ 与反射矩均逐项收敛，$\epsilon>0$ 使求逆无奇异性。此即 (1)。
