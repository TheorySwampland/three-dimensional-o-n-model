# 近线性荷谱下的一荷谱权压低

取三维最近邻零场 XY 的 $\beta_\chi$ 和题设自由截面 $B_R$。令 $P=K/\lambda_0$，$K$ 是每个端层内边各计半权的原传递核。荷 $j$ 的单位首向量取 Fourier 系数正的 $\psi_j$，相对能量为 $E_j$，记
$$
 m=E_1,\quad \gamma_j=E_{j+1}+E_{j-1}-2E_j,\quad
 \delta=\min(1,\Delta_{0,+}),\qquad D=\delta/m .
$$
$\Delta_{0,+}$ 为中性角反射偶空间内与真空正交的最低能量，空集取无穷。写 $z_x=e^{\mathrm i\omega_x}$，
$$
 a_*=\max_x\langle\psi_1,z_x\psi_0\rangle,\qquad
 G_B(t;x,y)=\langle z_y\psi_0,P^t z_x\psi_0\rangle .
$$
$G_B$ 是固定自由截面上先令时间轴趋于无穷的零场点积。全部时间仍为格点整数步。

## 结论

有与 $R,q$ 一致的模型常数使
$$
 \boxed{\begin{aligned}
 0\le2m-\gamma_q&\le C m q^2 D^{-1}\log(e+\delta/a_*^2),\\
 0\le m q^2-E_q&\le C m q^2(q^2-1)D^{-1}\log(e+\delta/a_*^2).
 \end{aligned}}                                                        \tag{1}
$$
因而只要 $D\to\infty$ 且 $\log_+(m/a_*^2)=o(D)$，便对每个固定荷有 $E_q/m\to q^2$。与[分散端面的二次窗](quadratic.md)相比，对数中的截面积改成了实际一荷投影决定的比值，也可直接用下文 (4) 的带时间真空读数。若原二次窗更强可两者取优。

对每个 $A\ge1$，存在一个固定整数 $Q=Q(A)$ 和仅依赖 $A$ 及模型的正常数 $c_A,C_A$，使
$$
 \boxed{\quad E_Q\le A m Q\quad\Longrightarrow\quad
  a_*^2\le C_A m e^{-c_A D},\qquad
  \sum_x|\langle\psi_1,z_x\psi_0\rangle|^2
       \le C_A |B_R|m e^{-c_A D}.\quad}                                \tag{2}
$$
还可在 (2) 右端把 $m$ 换成 $G_\infty(\lfloor c'_A/m\rfloor e_1)$，其中 $G_\infty$ 是全格自由点积，$c'_A>0$ 充分小。对任何 $h>0$，在 (2) 前提下还成立
$$
 \boxed{\quad
 \sup_{x,y\in B_R,\,t\ge h/m}G_B(t;x,y)
 \le C_{A,h}m e^{-c_{A,h}D}.\quad}                                    \tag{3}
$$
此外，若 $\Pi_s$ 是所有荷中相对能量不超过 $s$ 的谱投影，则有固定 $\eta_A>0$ 使
$$
 \boxed{\quad E_Q\le A m Q\quad\Longrightarrow\quad
 \max_x\|\Pi_{\eta_A\delta} z_x\Pi_{\eta_A\delta}\|^2
   \le C_A m e^{-c_A D}.\quad}                                         \tag{3a}
$$
这同时控制了整个低能带。若 $E_j\le A m j$ 实际延伸到 $J\ge Q$，则对 $1\le j\le\min(J,\eta_A D/A)$ 的全部相邻荷首态都给出相同的压低。对比[一般的带内界 (3)](band.md)，这里随中性隙与一荷之比有指数增益。证明的关键是用两个插入序列的 Ginibre 比较，把**同一个**一荷矩阵元向上递推。没有对每次新插入重新支付截面点数。

## 一个带真空读数的窗口

本节到 (7) 只取任意有限连通铁磁自由截面，时间边有相同正强度。取任意非零 $f_x\ge0$，记
$$
 A_f=\sum_x f_x z_x,\qquad
 a_j=\langle\psi_j,A_f\psi_{j-1}\rangle,\quad a=a_1,\qquad
 g(t)=\langle A_f\psi_0,P^t A_f\psi_0\rangle .
$$
$a_j>0$，$a_{1-j}=a_j$。存在绝对常数 $C_0,k_0$。取任意偶数 $k\ge k_0$，满足 $k^2m\le 1/2$，置
$$
 l=2\lceil 1/(2k^2m)\rceil,\qquad L=2l .
$$
将证明
$$
 \boxed{\quad
 l\delta\ge C_0\log(2k\sqrt{g(l)}/a)
 \quad\Longrightarrow\quad
 0\le 2m-\gamma_q\le C m q^2/k^2\quad(q\in\mathbb Z).
 \quad}                                                               \tag{4}
$$
这里 $1/k^2\le lm\le 2/k^2$，且 $g(l)\ge e^{-lm}a^2$，对数有统一正下界。

用[中性偶隙的扇区比较](distinct.md)及[荷曲率界](quadratic.md)，每个荷的非首态相对真空能量至少为 $\delta/2$，且 $0\le\gamma_j\le 2m$，从而 $m|j|\le E_j\le m j^2$。令 $\Pi$ 投影到所有首向量的闭线性包，置
$$
 B=P^l A_f P^l,\qquad B_0=\Pi B\Pi .
$$
由[交替插入的范数估计 (1)](band.md)，
$$
 \|P^{l/2} A_f P^{l/2}\|^2\le
 2\sum_{b\ge0}g((2b+1)l)\le 2g(l)/(1-e^{-2lm})\le C k^2g(l).
$$
两侧再各加 $l/2$ 步，其中任一侧的非首投影给出因子 $e^{-l\delta/4}$。所以在 (4) 前提下选 $C_0$ 充分大，即有
$$
 \|B-B_0\|\le C k\sqrt{g(l)}\,e^{-l\delta/4}\le k^{-10} a .            \tag{5}
$$
同一估计适用于伴随。$B_0$ 在 $\psi_{j-1}$ 到 $\psi_j$ 上恰是权 $e^{-l(E_{j-1}+E_j)}a_j$ 的移位。对 $|j-1|,|j|\le k$，指数因子在 $[e^{-4},1]$ 内。

## 两次穿过零荷

以下证明存在绝对 $\eta>0$，使 (4) 的前提推出
$$
                 a_j\ge\eta a\qquad(1\le j\le k).                     \tag{6}
$$
对每个 $1\le p<k$，在第 $L,2L,\ldots,4pL$ 层依次按下列符号插入 $A_f$ 或 $\bar A_f$，
$$
     W=(+^p,-^{2p},+^p).
$$
正号表示 $A_f$，负号表示 $\bar A_f$。另取 $V$ 在第零层插正号、第 $(4p+1)L$ 层插负号。写 $F(W)$ 为真空期望，$W+V$ 表示合并，$W-V$ 表示把 $V$ 的两个符号同时反号再合并。有限柱对每组插入先固定各自空间位置，对两组荷的余弦用 Ginibre，再以非负权求和并送两端至无穷，有
$$
                 F(W)F(V)\le\frac{F(W+V)+F(W-V)}2 .
$$
各项实且非负。$W$ 的累积荷先从 $0$ 到 $p$，再到 $-p$，再回到零。合并后的两个序列中，一条到达 $p+1$，另一条到达 $-p-1$。

令 $h_i$ 为 $W$ 前 $i$ 步的累积荷，$0\le i\le4p$。设
$$
 T_W=L\sum_{i=0}^{4p}E_{h_i},\qquad
 T_V=L(4p+1)m,\qquad T_\pm=L\sum_{i=0}^{4p} E_{h_i\pm1}.
$$
因 $h_i$ 的重数关于零对称，$T_+=T_-=:T'$，并且
$$
 0\le T_W+T_V-T'=L\sum_{i=0}^{4p}(m-\gamma_{h_i}/2)
 \le C p/k^2 .
$$
记 $D_j=\prod_{b=1}^j a_b$，$D_0=1$。若每段只取首投影，三个读数分别为
$$
 e^{-T_W}D_p^4,\qquad e^{-T_V}a^2,\qquad
 e^{-T'} a^2 D_{p+1}^2D_{p-1}^2
$$
（最后一个对两种合并相同）。这由逐条数经过相邻荷之间的次数得到。

为处理误差，每个相邻插入之间的 $L$ 步分给两边各 $l$ 步，最外侧乘真空不变。每个插入正好成为 $B$ 或 $B^*$。在指定的相邻荷块上，(5) 说明全范数至多为首项的指数因子乘 $a_j+\tau a$，其中 $\tau=e^4 k^{-10}$。假定 $j\le p$ 时已有 $a_j\ge\eta a$。在 $W$ 的期望中展开首项和余项，各个含余项的乘积取范数，故
$$
 F(W)\ge e^{-T_W} D_p^4[2-(1+\tau/\eta)^{4p}].
$$
$F(V)\ge e^{-T_V}a^2$ 直接取正谱首项。两种合并各有两次经过未知的边，其余至多 $4p$ 次经过已控制的边，所以
$$
 F(W\pm V)\le e^{-T'} a^2 D_p^2D_{p-1}^2
               (a_{p+1}+\tau a)^2(1+\tau/\eta)^{4p}.
$$
代入 Ginibre 比较，得到
$$
 a_{p+1}+\tau a\ge a_p
      \exp[-C p/k^2-C p\tau/\eta] .
$$
这里对先固定的 $\eta$ 取 $k_0$ 足够大。由于 $a_p\ge\eta a$，左侧的加项移走至多再损失指数 $C\tau/\eta$。从 $a_1=a$ 递推，全部指数损失之和至多 $C_1+C_2 k^2\tau/\eta$，前一常数与 $\eta$ 无关。先取 $\eta=\exp(-C_1-2)$，再取 $k_0$ 使第二项不超过一，归纳即得 (6)。

## 两种长度消去振幅

沿用[分散单荷端面及负实根系数的局部平坦性 (3)–(6)](quadratic.md)。为明确如何应用，把该页的 $k=2p$、端面插入间隔、插入和读数长度分别取为
$$
 k=2p,\qquad L=2l,\qquad A_f,\qquad
 N=n,2n,\quad n=\lceil1/(km)\rceil .
$$
注意 $N\ge L$。从首态 $\psi_{-p}$ 出发，在相隔 $L$ 的 $k$ 层插入 $1+y u_i A_f$，右侧镜像插入 $1+u_i\bar A_f$，两组最近两层相隔 $N$，最后以 $\psi_{-p}$ 收束。所引研究稿的实稳定证明适用于任意 $f\ge0$，故 $y^{p+j}$ 系数 $b_j(N)$ 是负实根多项式的系数。取所引证明的倾斜权重，即令 $\mathcal E$ 为 $E_j$ 的线性插值，$v_r$ 为它在 $-p+r/2$ 的任一次梯度，
$$
 u_i=\exp\left(L\sum_{i\le r<k}v_r\right).
$$

这里替换所引研究稿中的首投影误差估计。每项选定实际发生的插入，每个插入两侧各拨出 $l$ 步，空余的 $s$ 步留作 $P^s$。最外侧若不足 $l$ 步，可先在两端各添 $l$ 步，所有系数只多同一因子 $e^{-2lE_p}$。在固定的荷 $b$ 上 $P^s$ 的范数恰等于首值 $e^{-sE_b}$。因此展开所有 $B,B^*$ 时，全首项之外的总误差相对全首项至多
$$
                (1+\tau/\eta)^{2k}-1=O(k^{-9})
$$
（无实际插入时误差为零）。这里用了 (6) 及 $a_{1-j}=a_j$。各全首项均为正，故求和后相对误差不增。

具体地，若
$$
 H_j=\sum_{|S|=p+j}
 \left(\prod_{i\in S}u_i\right)
 \exp\left(-L\sum_{r=1}^{k-1} E_{-p+|S\cap[1,r]|}\right),
$$
则原始未添步的系数满足
$$
 b_j(N)=(1+O(k^{-9}))e^{-NE_j}
        H_j^2\left(\prod_{b=-p+1}^j a_b\right)^2 .
$$
所引 (6) 的中心比值证明只用 $Lm k^2\le C$、$a_0=a_1$ 和 $0\le\gamma_j\le2m$。这里 $Lm k^2\le4$，因此
$d_0(N)\le C/k$，其中 $d_j(N)=2\log b_j(N)-\log b_{j-1}(N)-\log b_{j+1}(N)$。按所引 (3) 对两种长度分别有
$|d_j(N)+d_{-j}(N)-2d_0(N)|\le C j^2/k^3$，$|j|\le c k$。再相减，所有不含 $N$ 的因子消去，得到
$$
             |\gamma_j-2m|\le C m j^2/k^2 .                            \tag{7}
$$
此处用 $d_j(2n)-d_j(n)=n\gamma_j+O(k^{-9})$ 及 $\gamma_{-j}=\gamma_j$。$|j|>ck$ 的部分用曲率界，证得 (4)。

## 临界自由柱

现在取 $x$ 达到 $a_*$，$f=\mathbf1_x$。由增边及[临界全格红外界](../infrared/scale.md)，$g(l)\le G_\infty(l e_1)\le C/l$。设
$$
 H=\log(e+\delta/a_*^2).
$$
若 $D/H$ 充分大，取 $k$ 为不超过 $c_0\sqrt{D/H}$ 的最大偶数。选 $c_0$ 小有 $k^2 m\le 1/2$ 且 $l\delta\ge H/c_0^2$。另有
$$
 2k\sqrt{g(l)}/a_*\le C k^2\sqrt m/a_*
      \le C k \sqrt\delta/a_* .
$$
当 $D/H$ 很大时 $m$ 小，在 $\lfloor1/m\rfloor$ 处取首项可知 $a_*^2\le C m$，故 $k\le C\sqrt{\delta}/a_*$，(4) 所需的对数至多 $C H$。这就能应用 (4)。若 $D/H$ 有界，直接用 $0\le\gamma_q\le 2m$。得到 (1) 首式，再从 $q=0,1$ 起累加即得次式。

给定 $A$，取固定整数 $Q>2A$。若 $E_Q\le A m Q$，由 (1) 有 $D\le C_A H$，从而 $D$ 大时 $a_*^2\le C_A\delta e^{-c_A D}\le C_A m e^{-c'_A D}$，$D$ 有界时由 $a_*^2\le C m$ 吸收。这证明 (2)。要保留全格读数，选一个只依赖 $A$ 的固定充分大偶数 $k$，使 (7) 累加会推出 $E_Q>A m Q$。故若 $m\le1/(2k^2)$，(4) 的前提必须失败，于是
$$
 a_*^2\le C_A g(l)e^{-c_A l\delta}
 \le C'_A G_\infty(\lfloor 1/(k^2m)\rfloor e_1)e^{-c'_A D}
$$
（全格轴向读数递减）。$m$ 更大时取 $c'_A$ 充分小，使全格读数位于零距，扩大常数即可。

最后，在 $t\ge h/m$、$t\ge4$ 时，从 $G_B(t;x,x)$ 分出首项，余下谱在时间 $\lfloor t/2\rfloor$ 处的读数至多为 $C/t$，另半段至少衰减 $e^{-t\delta/4}$。这给 (3) 的同点界，异点用 $P^t$ 的正半定性。$t<4$ 时 $m$ 一致离零，可扩大常数直接处理。
取 $l_0$ 为不小于 $1/m$ 的最小正偶数。由[整带估计 (2)](band.md)及 (3)，在 $m\le1$ 时，
$$
 \|\Pi_{\eta_A\delta} z_x\Pi_{\eta_A\delta}\|^2
 \le 2 e^{2l_0\eta_A\delta}\sum_{j\ge0} G_B((2j+1)l_0;x,x)
 \le C_A e^{6\eta_A D}m e^{-c_{A,1}D}.
$$
级数用 $G_B((2j+1)l_0;x,x)\le e^{-2j l_0 m}G_B(l_0;x,x)$。选 $\eta_A<c_{A,1}/12$ 得到 (3a)，$m>1$ 直接用酉性。临界性用于从 (4) 推到 (1) 与 (3) 的全格红外输入。

若题设的临界上界失败，按[纪录近线性谱](../lee/spectrum.md)有同一列上 $R E_q\le C q$ 到某个趋于无穷的荷。只要这列上 $Rm$ 有统一正下界，就能取固定 $A$ 使 (2)–(3) 适用。因此若同时有 $D\to\infty$，整个宏观时间距离的一荷自旋关联必须指数压低。这里仍未排除这种谱权压低，也未处理 $Rm\to0$ 或中性隙不分离的可能性。
