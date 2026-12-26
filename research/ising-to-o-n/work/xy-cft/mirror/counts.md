# 两份无向计数把二荷尺度的改键与复相位合并

**条件定理，研究推导待复核。** 取[真实外角](exterior.md)的三维临界自由 XY，仍只假设标准柱曲率一致有界。键表 $a,c$ 都可为复数，支在 $Q_R$，满足
$$
 \|a\|_\infty\le T/R,\qquad
 \|c\|_\infty\le T/b_R,\qquad
 b_R=(R^3 Y_R)^{1/2},\qquad
       Y_R=\sum_{x\in Q_R} E e^{2\mathrm i(\theta_x-\theta_0)} .
$$
记
$$
 \begin{aligned}
 W_c(a)&=\exp\sum_e J_e[e^{c_e}\cos(D_e\theta+a_e)-\cos D_e\theta],\\
 m_e&=J_e E\cos D_e\theta,\qquad
 D_{c,Y}(a)=e^{V(a)/2-c\cdot m} E[W_c(a)\mid Y].
 \end{aligned}
$$
$V$ 是**原图**净整数流协方差，双线性延拓。$Y$ 是距 $Q_R$ 至少 $\eta R$ 的真角表或其私有通道，$\eta>0$。对固定 $p\in[1,\infty)$ 有
$$
   \boxed{\qquad
       \|D_{c,Y}(a)\|_p\le C_{T,p,\eta},\qquad
       \|D_{c,Y}(a)-D_{0,Y}(a)\|_p
                       \le C_{T,p,\eta}\, b_R\|c\|_\infty .
       \qquad}                                                      \tag{1}
$$
在任意固定数目的参数上可取各阶导数。特别允许在真实铁磁改键 $J'_e=J_e e^{c_e}$，$c$ 实，保留任意复相位。下文先取 $Y$ 为一张较大盒的完整外壁及外部，再用条件 Jensen。

## 一份流的计数

令 $\pi$ 为原全格，$\pi^+$ 为上述外壁全钉零，$E_\nu$ 中 $\nu=\pi,\pi^+$。省略条件时，写
$$
        D^\nu_c(a)=e^{V(a)/2-c\cdot m} E_\nu W_c(a).
$$
对 $a=0$，
$$
          |D^\nu_c(0)|\le C_{T,\eta},\qquad
          \|e^{-c\cdot m}W_c(0)\|_{L^p(\nu)}\le C_{T,p,\eta}.        \tag{2}
$$
确实 $J_e(e^{c_e}-1-c_e)$ 的绝对和至多 $C_T R^3/b_R^2\le C_T$。其余是带 $O(1/b_R)$ 权的中心化余弦边和。对 $\pi$ 用[半周偶读数的二荷指数矩 (4)](../channel/nematic.md)及 $Y_{CR}\le C'Y_R$。对 $\pi^+$ 则其内区边缘直接由[全对齐比较 (2)](../channel/actual.md#先将真实外表换成一张对齐外表)上盖为全格内区边缘的常数倍。若 $c$ 实，$D^\nu_c(0)\ge c_{T,\eta}>0$，用 (2) 的同一计算控制倒数的一阶矩即可。

在原图的整数流展开中记 $N_e$ 为一条边**两个方向的计数之和**。有
$$
       D^\nu_c(a)=e^{V(a)/2} E_\nu
              \exp\{c\cdot(N-m)+\mathrm i a\cdot I\}.              \tag{3}
$$
这里右端的期望用相应净流和计数。全格可以始终先在有限自由图作恒等运算，再对每份固定支撑取自由极限。

## 双份的均方界

取两份独立原流，$M=N+N'$。由[共同无向图 (1)](../../continuity/cumulant.md#共同无向图)，令
$$
              U_a=E[e^{\mathrm i a\cdot(I+I')}\mid M].
$$
则
$$
    E |U_a|^2= Z_\nu(2\Re a)\,Z_\nu(2\mathrm i\Im a),
                    \qquad Z_\nu(d)=E_\nu W_0(d).
$$
因为给定 $M$ 后两流之和与之差独立同分布，取 $a$ 与 $-\bar a$ 即得。按[复相位的二次补偿](gaussian.md)及[钉扎的有界方差差 (3)](exterior.md#参数的三次增长)，
$$
                 E|e^{V(a)} U_a|^2\le C_{T,\eta}.
$$
这一步用的是 $V(2\Re a)+V(2\mathrm i\Im a)=4\Re V(a)$。由 (3)
$$
         D^\nu_c(a)^2= E[e^{c\cdot(M-2m)} e^{V(a)} U_a].
$$
另一因子的二阶矩由 (2) 在 $2\Re c$ 控制。因此
$$
                            |D^\nu_c(a)|\le C_{T,\eta}.             \tag{4}
$$
全格版本在有限图的等式中只须让上述配分比取极限。此处没有在含复相位的测度中估计 $N$。

## 真实改键下的整张壁

先令 $c$ 实。按 (2) 归一化后，(4) 给改键图及其全钉壁图的相位估计。仍用原图 $V$ 作补偿，在每个固定复盘内有界，且零点值一。在 $z=0$ 读 $za$ 的二阶系数，改键图及其全钉壁图的相位曲率与原图 $V(a)$ 之差均为 $O_{T,\eta}(1)$。

记全格改键后的律为 $\rho$。对实 $a$，先在 $\rho$ 下由[外角凸性](exterior.md#给定外角的两种符号)，有
$$
      \left\|e^{V(a)/2} E_\rho[W_c(a)/W_c(0)\mid Y]\right\|_{L^q(\rho)}
                         \le C_{q,T,\eta}\qquad(1\le q<\infty).
                                                                    \tag{5}
$$
这里用改键全钉壁的相位曲率作二阶下界，已知与 $V(a)$ 相差有界，给参数 $q a$ 的标量上界则是 (4)。记左侧范数内函数为 $G$，令
$$
             L(Y)=\frac{d\rho_Y}{d\pi_Y}
                      =D_{c,Y}(0)/D^\pi_c(0).
$$
于是 $D_{c,Y}(a)=D^\pi_c(0) L G$。而
$$
        E_\pi |L G|^p= E_\rho L^{p-1}|G|^p
             \le (E_\pi L^{2p-1})^{1/2}(E_\rho |G|^{2p})^{1/2}.
$$
第一项由 (2) 及条件 Jensen 控制，第二项由 (5) 控制。得实 $c,a$ 的 (1) 首式。

## 复改键与壁的共同向量

令 $c,a$ 均复，$r=\Re c$，$a=x+\mathrm i y$。给定外角后将它们写成实背景，按[共同向量展开](../channel/affinity.md#共同向量)，
$$
       |D_{c,Y}(a) D^{\pi^+}_c(0)|
                       \le D_{r,Y}(x)\, D^{\pi^+}_r(\mathrm i y).
                                                                    \tag{6}
$$
说明其中的分母。令 $q_c(B)$ 为盒内角配分，各边强度为 $J_e e^{c_e}$，实壁角全部编入相位 $\lambda$。双角展开将
$q_c(\lambda+a)q_c(0)$ 写成
$$
       \sum_n\left(\prod_e\frac{(2J_e)^{n_e}}{n_e!}\right)
          e^{c\cdot n}
          \left[\int \prod_e
             \cos(D_e\theta+(\lambda_e+a_e)/2)^{n_e}\,d\theta\right]^2 .
$$
取绝对值后把积分平方换成模平方，右边即 $q_r(\lambda+x)q_r(\mathrm i y)$。两侧均除以 $q_0(\lambda)q_0(0)$，并用 $\Re V(a)=V(x)+V(\mathrm i y)$，得到 (6)。

固定 $c$ 考察 $d(z)=D^{\pi^+}_{zc}(0)$。在 $|z|\le4$ 上由 (2) 一致有界，且 $d(0)=1$。所以存在 $2\le s\le3$，使 $|z|=s$ 上 $|d(z)|\ge c_{T,\eta}>0$，半径可逐图选择。否则取正规族子列，极限每个这类圆上都有零点，与原点值一矛盾。故在这个圆上，(6)、实改键结果及 (4) 给 $D_{zc,Y}(a)$ 的一致 $L^p(\pi)$ 上界。Cauchy 积分到 $z=1$，即得 (1) 首式。这一步允许原先 $d(1)=0$。

最后将非零扰动写成 $c=t c_0$，$t=b_R\|c\|_\infty$，$\|c_0\|_\infty=1/b_R$。在 $|t|\le T+1$ 用首式和 Cauchy 估计一阶导数，便得次式。多参数情形同理。
