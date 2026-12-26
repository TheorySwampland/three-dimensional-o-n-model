# 原格的接线谐波与真盒条件密度

**原格推导，待复核。** 三维最近邻铁磁 XY，$\beta_\chi$，全格零场取自由穷竭。记
$$
 g_s=a_s^2=G_\infty(0,se_1),\qquad b_s^2=C_\infty(2\cdot0-2se_1),
 \qquad d_s=b_s/g_s,\qquad X_s=\sum_{x\in Q_s}G_\infty(0,x).
$$
由[全尺度增长](drift.md)、[真二荷增长](interval.md)、[普通历史](../pole/history.md)及[普通严格幂](../operator/drop.md)有固定 $\alpha>0$ 使
$$
 X_s\asymp s^3g_s,\quad
 (R/s)^{1+\alpha}\lesssim g_s/g_R,\qquad
 (R/s)^\alpha g_s/g_R\lesssim b_s/b_R\lesssim(R/s)^{3/2-\alpha}
              \qquad(1\le s\le R).                               \tag{1}
$$
在普通严格幂中，令真二荷纪录指数小于盒和统一增长指数的一半。每个二进半径与之前最近一次纪录只隔有界档，因在相隔 $k$ 档时两端的二荷盒和比既至少为 $c2^{2\sigma k}$ 又至多为 $2^{\sigma k}$，其中 $\sigma$ 是纪录指数。故可从该纪录应用普通严格幂。另用[标准柱曲率 H](../column/history.md#只检验真二荷磁化率)和[固定剂量正场检验 U](../twoleg/annulus.md)。以下不要求 W。

## 两阶接线

令 $\tau_j(s,R)$ 为 $Q_s,\partial Q_R$ 各锁成一个自由角后的第 $j$ 阶相对角谐波。对 $1\le s<R$，
$$
 \boxed{\qquad
     \tau_1(s,R)\asymp a_R/a_s,\qquad \tau_2(s,R)\asymp b_R/b_s .
       \qquad}                                                     \tag{2}
$$
先把 $\partial Q_R$ 锁好，内核不再用外图。若在任意删弱图上接线，则仍有两项上界。

记 $m_j(R)$ 为全正外壁时中心的第 $j$ 荷。由[全正比较 (1)](../crown.md)，有 $m_1(R)\asymp a_R,\ m_2(R)\asymp b_R$。具体地，其 (3) 只用 H 和普通固定倍率比较。对 $j=2$，在该文 (4) 取 $r=\lfloor\epsilon R\rfloor$ 后用 $a_R/a_r\le C\sqrt\epsilon$ 吸收，(5) 的辅助点下界只用普通二点，余下比较均为 (1) 的固定倍率情形。两项下界仍由中垂面反射得到。全正外壁下，距中心不超过 $R/2$ 的点可用两座同心比较盒，亦有同样结论。

先在 $\partial Q_s$ 预测中心荷，再对预测用[共同转角 (2)](../wire.md#两张角表的共同转角)，给 $m_j(R)\le \tau_j(s,R)m_j(s)$，即所需下界。上界只须处理 $R\ge 10^4s$。用 U 给的[任意同号腿替换 (2)](../winding/replace.md#结论)处理外壁接线点的一枚或两枚同号腿。对于一荷直接得 $Ca_R/a_s$。对于二荷，令 $x,y\in Q_{16s}$，$l=1\vee|x-y|_\infty$。由[局部比较 (4)](../amplitude/split.md#一个局部比较)，
$$
 E_{\partial Q_R=0} z_xz_y
       \lesssim (E_{\partial Q_R=0} z_x^2+E_{\partial Q_R=0} z_y^2)/d_l
       \lesssim b_R/d_s .
$$
这里角度零表示全正。该局部比较需要 $x+Q_{8l}$ 的磁化可比且至多 $Ca_l$，已由全正比较得到。全格可在 $\partial Q_R$ 加趋于无穷的场，先在固定 $R$ 上逼近硬条件。辅助三点下界只需[二荷近纪录](../../embedding/association/harmonic-bridge.md)，普通行和用 $X_l\lesssim l^3g_l$。最后一步用 $d_s\lesssim d_l$。对 $x,y$ 求和除以 $(s^3a_s)^2$ 即得 $Cb_R/b_s$。

## 完整外部预测

取 $u_1(s)=a_s,\ u_2(s)=b_s$。在[两种谐波的真盒预测 (2)–(4)](../channel/mesoscopic.md)可同时令 $L(s)$ 为固定常数。例如 $Y$ 是 $Q_R$ 外的全部真角，可包括边界，$X_x$ 是 $x+Q_s$ 的真角按盒坐标读取。$\mathcal P_1$ 是以全格边缘中心化，$\mathcal P_2$ 再平均同时反号。对每个固定 $1\le p<\infty$、多指标 $\nu$，$R\ge C_0s$，
$$
 \left\|\sup_{x\in Q_{R/32},\,|f|\le1}
         |E[\nabla^\nu(\mathcal P_j f)(X_x)\mid Y]|\right\|_p
        \lesssim_{\nu,p} R^{-|\nu|}\frac{u_j(R)}{u_j(s)} .          \tag{3}
$$
可取全格或 $Q_{4R}$ 自由参考。

确实，用 (2) 在各端锁角，原证明中删弱图的上界也足够。固定倍率分片及两端 Walsh 系数比较只用 H，因而[单镜分箱和](../channel/spacing.md#有限分箱作为一张表)在镜距 $h\ge C_0s$ 至多 $C u_j(h)/u_j(s)$。取 $\rho=3/2$，有 $u_j(t)/u_j(R)\le C(R/t)^\rho$ 于 $t\le R$，故[按二幂求和 (6)](../channel/spacing.md#只按二幂求和一次)取次数大于 $|\nu|+\rho$ 即给 (3) 的单点一阶界。再在[位置平均 (3)](../channel/power.md#先控制给定同一张壁后整组位置的和)取归一 $u_j(s)/u_j(n)$，递推系数至多 $CK^{\rho-3}$。由该文的分色和卷积插值，任取固定阶即可。这里卷积尺度 $t$ 上相对于目标只需支付 $(R/t)^{|\nu|+\rho}$，一阶误差可多取任意固定阶差分以求和。

## 内表的一项主积

取全格或 $Q_{128R}$ 的零场自由参考 $\mu$。写 $C=s_{Q_l}$、$B=s_{\partial Q_R}$，$R/l$ 充分大。将 $B$ 锁成一个自由角 $\theta_*$ 后的律为 $\mu_*$。按[逐外表首荷](../replica/block.md#逐外表控制首荷主积)写
$$
       h_l\,d\mu_C=E_{\mu_*}[e^{-\mathrm i\theta_*}; C].
$$
复数与二维向量按实、虚两坐标识别，可在对面向量上作共轭。存在只读 $B$、模至多一的 $v$，对任意固定 $1\le p<\infty$，
$$
 \boxed{\begin{aligned}
 \left\|\mathsf H^2\left(\mathcal L_\mu(C\mid B),
        (1+2h_l^{\mathsf T}v(B))\mu_C\right)\right\|_p
      &\le C_p (b_R/b_l)^2 g_l/g_R,\\
 \|h_l\|_\infty &\lesssim a_R/a_l,\qquad
 \|E_\mu[h_l\mid s_{Q_s}]\|_\infty\lesssim a_R/a_s
                                  \qquad(1\le s\le l).
 \end{aligned}}                                                     \tag{4}
$$
$\mathsf H^2$ 是两平方根密度差的二次积分。这里[整壁核 (5)](../fractal/block.md#检查长度比的限制)的任小幂损失也可去掉。

用[双频模板 (2)、(4)、(5)](../report/wire.md)的 $K,\rho,u_j,v_j,k_j$，本节的 $u_j$ 表模板密度。取 $v$ 为 $e^{\mathrm i\theta_B}v_1/(K\tau_1)$ 的相应两坐标，$\theta_B$ 为外端根角。$h_l$ 的模至多 $K\tau_1$，向内投影得到 $h_s$。两项上界由 (2) 及 $1\le K\le1+C\tau_2$ 给出。取充分大固定 $A$，$l'=\lceil A l\rceil$，则 $\tau_1(l,l')\le1/4$。将内表接成一个自由角后，$\partial Q_{l'}$ 上相对原边缘的密度 $V$ 为反号偶函数，$0\le V\le2$，$E_\mu V=1$，且 $v_0=E_\mu[V\mid B]$。由 (3) 及固定倍率比较，
$$
       \|1-v_0/K\|_p\lesssim_p b_R/b_{l'}+\tau_2(l,R)
                                  \lesssim_p b_R/b_l .             \tag{5}
$$
在 $Q_{128R}$ 自由参考先用 $Q_{4R}$ 的 (3)。两图给定 $B$ 后 $V$ 的积分是同一个函数。按[单向删边](../../ising-ii/annulus/twist.md#任意记录与删边集合)及 H，前者的 $B$ 边缘由后者的固定常数倍上盖。因此先用全格中心化，再减去本图均值，只多付同一范数的常数倍。

真密度 $q$ 的共同转角零频为 $\rho$，$q\ge \rho/2$，因 $|k_j|\le\rho\tau_j$、$\tau_{j+1}\le\tau_1\tau_j$。近似密度 $q'$ 在 $[1/2,3/2]$ 内。按[平方根比较 (4)](../replica/entropy.md#先保留完整首荷再对字母取条件)，对 $|q-q'|^2/(1+\rho)$ 先在根角上用 Parseval。

* 零频至多付 $C_p(l/R)^2$，由[反号偶表的平方根损失 (3)](../replica/entropy.md)再忘掉共同转角。自由参考的相同结论见[局部自由参考](../fractal/local.md#只在辅助壁用一次自由参考)，这里只用 H。由 (1)，$(l/R)^2\lesssim (b_R/b_l)^2g_l/g_R$。
* 首荷在内模板积分后至多付 $C\tau_2(1-v_0/K)/\tau_1^2$，由[逐外表的行列式 (4)](../replica/block.md#逐外表控制首荷主积)。用 (2)、(5) 即得所需 $p$ 阶上界。
* 高次之和逐外表至多 $C\tau_2^2$，用 $\int\rho\,d\mu_C=1$。

这就证明 (4)。若实际删弱图在 $Q_{128R}$ 内完整，给定 $B$ 后内部核相同，实际 $B$ 边缘仍由该自由参考固定倍数支配。故第一行也可按实际 $B$ 的律取矩，保留原来参考 $\mu_C,h_l$。再给外壁时用平方 Hellinger 联合凸性和实际条件平均 $E[v(B)\mid\text{外壁}]$，同一结论仍成立。

## 一枚试读窗

在 $Q_l$ 内取边长 $\asymp l$ 的均匀概率窗 $f$，写 $U_*=(\omega_*/a_l)\sum f_i s_i$，取[截断双位](../fractal/buffer.md#条件与结论)中的 $[U_*]$。对于两种参考和充分小的 $\omega_*>0$，
$$
       \sigma_{\min}\big(E_\mu[h_l [U_*]^{\mathsf T}]\big)
                             \gtrsim \omega_* a_R/a_l .             \tag{6}
$$
确实未截断时共同转角平均给出两个相等的奇异值，为窗上全正磁化平均乘 $\omega_* /(2a_l)$。由全正比较是所需量级。由零场 Wick 及 (1)，$E_\mu|U_*|^2\lesssim\omega_*^2$，故截断误差乘 $\|h_l\|_\infty$ 后至多 $C\omega_*^2 a_R/a_l$。这就够用于[一阶系数](../fractal/relay.md#一阶的共同系数)。若还要截断事件本身小于 $\omega_*$ 的任意固定幂，用同样的固定高阶矩即可。
