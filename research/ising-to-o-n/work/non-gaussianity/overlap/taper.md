# 弱臂的终窗替换只需一次切口的一条尾界

**研究推导，待复核。** 沿用[同一终窗](weighted.md#两张角表)的三维零场球面、三四分量、偶周期磁化率端点原温度的周期热力学极限、W、宽二荷纪录和向外幂。取相同有效尺度极限。初图为合格的 $q$，$V_q(W,f)=1$，$W$ 是非负弱端。$D$ 是 $f$ 有正底的内盒。下列判据的前提尚未由 W 推出。

## 条件及结论

在实场 $\lambda Y(f)$ 下，保留条件角表和补块的 $H,K$，$v_i=H(i,f)$，$v_W=H(W,f)$，$m=s^3 b_s$。给定非负光滑钟 $\phi$ 紧支于 $D$，记
$$
 \begin{gathered}
       d\pi_\phi(i)=\frac{\phi(i/s)}m H(W,i)K(i,f)\,d\mathbb P_\lambda,
                  \qquad \xi_i=\frac{H(W,i)}{v_Wv_i}.
 \end{gathered}
$$
对格点同时求和，零分母有正分子时取无穷大，零分子处可取零。$\pi_\phi$ 的质量在固定 $\lambda$ 的格距极限为 $\alpha\int\phi h p_f$。确实两段分染 $Z,X$，正是一次真实时间切口，故可[撤场](../frame/fresh.md#两份带场测度)后读[一访](../frame/restart.md#结论)。这里 $h$ 是弱端响应的极限，$p_f=G*f$。

若对某个 $0<\eta<6/\rho-2$ 有
$$
      \limsup_{\lambda\to\infty}\limsup_s
                   \pi_\phi\{\xi_i>\lambda^\eta\}=0 ,                \tag{1}
$$
则对任意光滑钟 $\psi$ 紧支于 $D$，
$$
 \boxed{\quad
     \int d\mu^q_{W,f}\int_{t<l}\phi(I_t)J_t\psi(I_l)\,dt\,dl
        =\alpha\int d\mu^q_{W,\psi p_f}\int \phi(I_t)J_t\,dt+o(1).
       \quad}                                                       \tag{2}
$$
时间除以 $m$，位置除以 $s$，两边只积桥寿命内的时刻。误差对绝对值至多一、只用到 $t$ 的全部真实资料的 $J_t$ 一致，仍不许预读真实终点和剩余停留。(1) 只需在某列趋于无穷的场强上成立。若 (1) 对各非负光滑钟及终窗 $f$ 与 $f+a$ 均成立，$0\le a\le f$ 任取，便可作差，在 (2) 中取终窗 $a$。按[最后两枚的递推](../frame/fresh.md#可读出的任意阶时间)和[弱桥的高矩](../frame/restart.md#多添普通桥)即得[全部指定次序](../frame/column.md#尚未消去的量)的 (7)。用 $f+a$ 时把弱端除以 $V_q(W,f+a)\in[1,2]$ 再还原，钟限在 $D$ 内，$\xi$ 对弱端的倍数不变。

## 加权能量的幂

仍写 $r_i=\psi(i/s)v_i/m$，$b=\alpha\psi p_f$ 用磁窗权。对
$$
                     1<\gamma<6/\rho-2
$$
有
$$
       \limsup_s\mathbb E_\lambda v_W K(r-b,r-b)
                                     \lesssim_\gamma\lambda^{-\gamma}.
                                                                    \tag{3}
$$
这里 $3/2<\rho<2$，故 $\gamma<2$。可先证明 $\psi\ge0$。采用[两臂换成三臂](weighted.md#两臂换成三臂)的指定配对。在该页 (3) 第二行另用[反号比较 (3)](meeting.md#反号腿与有限图比较)的两臂情形，有
$$
   0\le v_i v_j-P_{ij}\le
        \min\big(2\lambda^{-2}H(i,j),\lambda^{-1}\sqrt{2P_{ij}H(i,j)}\big)
       \lesssim \lambda^{-\gamma} P_{ij}^{1-\gamma/2}H(i,j)^{\gamma/2}.
$$
乘 $v_W K(i,j)$ 后按该页 (4) 逐档 Hölder，距离比例 $d$ 的幂是 $3-\rho(1+\gamma/2)-\epsilon>0$。固定场先去尾档，再逐档取上极限。三臂额外项仍为 $O(\lambda^{-2})$。在扣过弱桥的角表上同一插值也适用，[末图两档 (4)](../frame/fresh.md#重合位置的费用)控制相同的幂。该页换终窗的平方误差因而也有 $O(\lambda^{-\gamma})$ 的上极限，因为平方展开的另外两项与真二刀项在格距极限恰好相消。按[扣量前后](weighted.md#正差与历史选集)的三角不等式即得 (3)。

## 只在第一刀作取舍

先取 $\phi,\psi$ 非负且支撑互离。固定场强，取 $L=\lambda^\eta$，在角表和 $i$ 上令 $E_i=\{\xi_i\le L\}$，不要求该事件对真实桥可见。用[角图切口 (5)](../duplicate/angle.md#逐路差和双角上界)写两边的带场量，在第一刀均插 $\mathbf1_{E_i}$。设 $\tau$ 为角图 $W\to i$ 前段，物理已读时长除以 $m$ 得 $t$，记
$$
     u_i=\frac{\phi(i/s)}m\mathbf1_{E_i}
                     \int J_t\,d\mu^{a,\lambda}_{W,i}(\tau).
$$
右边为 $\mathbb E_\lambda K(u,b)$。把左边第二刀的 $v_j(a-T^\tau)$ 换成 $v_j(a)$ 即为 $\mathbb E_\lambda K(u,r)$。逐项有 $|u_i|\le L v_W r^\phi_i$，$r^\phi$ 指把 $\psi$ 换成 $\phi$。取 $\psi$ 与 $\phi$ 的一个公共非负光滑上界 $w$，令
$$
   [U]_{E,d}=m^{-2}\mathbb E_\lambda
     \sum_{\substack{i,j\\1\vee|i-j|_\infty\asymp ds}}
       w(i/s)w(j/s)\,\mathbf1_{E_i}\mathbf1_{E_j}K(i,j) U_{ij},
$$
二进档不重不漏，去 $E$ 下标表示两处都不筛选。取
$$
  A_d=[H(W,i)v_j]_{E,d},\qquad
  B_d=[v_W H(i,j)]_d,\qquad T_d=[P(Wi;jf)]_d .
$$
断言
$$
    \limsup_s\sum_d A_d\lesssim 1,\qquad
    \limsup_s\mathbb E_\lambda\!\left[\frac{K(u,u)}{v_W}\right]
                                                \lesssim L.         \tag{4}
$$
第二项的零分母取零。它由第一项直接推出，因为两枚 $u$ 都带筛选，一枚只取绝对值放开 $J$，另一枚用 $L v_W r_i^\phi$。

说明第一项。对一份角表，设
$$
      \Delta_{ij}=H(W,i)v_j-P(Wi;jf).
$$
扣量使 $v_j$ 不增，故 $\Delta_{ij}\ge0$。按[场导数 (3)](../schur/gram.md#场张满后的检验)，$-\lambda\Delta_{ij}$ 是 $H(W,i)$ 对 $Y_j$ 场的一阶导数。由[空轴三角界 (1)](../schur/triangle.md#梯度与缺额)，在 $E_i$ 上
$$
    \Delta_{ij}
       \le \frac{\sqrt{2 H(W,i) H(W,j) H(i,j)}}{\lambda}
       \le\frac{\sqrt{2L}}{\lambda}
                 \sqrt{v_W H(i,j) H(W,j)v_i}.
$$
两处同时筛选，由 $i,j$ 互换和 Cauchy 得到
$$
       A_d\le T_d+\frac{\sqrt{2L}}{\lambda}\sqrt{B_d A_d}
                    \le T_d+\frac12 A_d+\frac{L}{\lambda^2}B_d .
$$
在 $d\ge d_*=\lambda^{-2/\rho}$ 求和，$T_d$ 的总和是原弱桥的两次时间。另一份按[两档 (4)](weighted.md#两臂换成三臂)至多付
$$
           C_\epsilon L \lambda^{-2} d_*^{3-2\rho-\epsilon}
                 =C_\epsilon L \lambda^{2-6/\rho+2\epsilon/\rho}
$$
的上极限。对 $d<d_*$ 直接用
$$
                    A_d\le L[v_W v_i v_j]_d .
$$
右边把 $v_i v_j$ 换为 $P_{ij}$ 的总误差由 (3) 的证明至多 $C L\lambda^{-\gamma}$，所剩各档之和至多 $C L d_*^{3-\rho-\epsilon}$。先取 $\gamma>\max(1,\eta)$，再取 $\epsilon$ 足够小，两笔都趋零。这证明 (4)。

由 (3)、(4)，$\mathbb E_\lambda K(u,r-b)$ 的绝对值上极限至多 $C\sqrt{L\lambda^{-\gamma}}$。尚需付出把 $v_j$ 换回扣后值的费用。因为差逐路非负，放开 $J$ 后只需付 $\Delta_{ij}$，此处仅 $i$ 有筛选。由两个支撑互离，只有有限档，逐档有
$$
 \begin{aligned}
 & m^{-2}\mathbb E_\lambda
       \sum_{i,j\text{ 在本档}} w(i/s)w(j/s)\mathbf1_{E_i}
                                       K(i,j)\Delta_{ij}\\
 &\qquad\le\frac{\sqrt{2L}}{\lambda}\sqrt{ B_d[H(W,j)v_i]_d}
                            \lesssim_d\frac{\sqrt L}{\lambda}
 \end{aligned}
$$
的上极限。最后的不带筛选项与 $B_d$ 同样由 $\widehat E[Z(W)Z(f)Z_iZ_j]$ 上控，见[同一横色的两对](weighted.md#两臂换成三臂)。两项在 $\lambda\to\infty$ 都趋零。

## 用总质量补回另一侧

到此只在 $E_i$ 上比较了两边。右侧去掉的带场质量至多 $C\pi_\phi(E_i^c)$，因为磁窗 $b\le C f$，所以由 (1) 可忽略。左侧去掉的质量也趋零。确实取 $J=1$，两侧不筛选的总和在每个固定场强的格距极限都等于
$$
          \alpha^2\int h(x)\phi(x)G(x-y)\psi(y)p_f(y)\,dx\,dy ,
$$
由[撤场](../frame/fresh.md#两份带场测度)和[弱桥两刀](../frame/restart.md#结论)即可。故可用总量减去刚才比较过的两份筛选量。去掉部分皆为正测度，对有号 $J$ 也足够。固定场的撤场在没有筛选的两边均允许保留 $J$，由此取得 (2)。

对钟支撑重叠时，取直径至多 $\delta$ 的光滑非负单位分解，$\phi$ 的各片不超过 $\phi$，故仍满足 (1)。略去两片距离不足 $\delta$ 的项，对其余逐对使用已证结果。所略项在左边由真二刀的对角邻域控制，在右边用分片的 $b$ 及一刀的真实终点，同样由上式在 $|x-y|\lesssim\delta$ 的积分支付。格距极限后令 $\delta\downarrow0$ 即得所需。对 $\psi$ 取两个非负钟的差即可处理有号情形。
