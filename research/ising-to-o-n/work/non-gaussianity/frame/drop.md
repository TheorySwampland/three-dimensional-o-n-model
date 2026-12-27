# 整盒失效的尺度按轴值的实际下降计费

**研究推导，待复核。** 在[整盒外部预测](../fock/exterior.md)中保留轴值，并将一批会在不同余图上检查的试验放在同一张表里。每个尺度可检查整批普通腿的位置误差，区分正负偏差时不必再把尺度分成两组。下文的[真切口应用](ticket.md)保留决定盒心的端点及入点处的额外一臂。

## 振幅事件

取三维最近邻零场单位球面，$N=3,4$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度的周期热力学极限 $\pi$。置 $z=s^1+\mathrm i s^2$，$G(i,j)=\pi z_i\bar z_j$，$g_l=G(0,le_1)$。不用 W。真点 $b$ 固定，$R=2^n$，$s=2^j,\ 0\le j<n$。可只在某些确定的 $j$ 试验。给每个试验一枚非负窗 $u_s$，支在 $b+Q_{Cs}$，要求
$$
           G(u_s,u_s)\le C,\qquad
                \sum_i u_s(i)\le C/\sqrt{g_s}.
$$
例如在[宽二荷纪录](../twoplane/regular.md#结论)上可用高度至多 $C/(s^3\sqrt{g_s})$ 的任意体窗。

以 $q$ 记平方半径。用一根实轴 $X=\sqrt2 s^1$，带当前实际半径。取固定正整数 $d$，定义整批误差
$$
   E_s(q)=
     \sum_{r=1}^d\sum_{i_1,\ldots,i_{2r}}
       \prod_l u_s(i_l)
       \left|\left\langle\prod_l X_{i_l}\right\rangle_q
                         -\pi\left(\prod_l X_{i_l}\right)\right| .
$$
允许位置重合。给定 $\epsilon>0$，称 $q$ 在 $j$ 处失效，若它在 $b+Q_{As}$ 内完整且 $E_s(q)>\epsilon$。$A$ 取充分大的固定数。令
$$
               c_j=\log_2(g_{2^j}/g_{2^{j+1}})\ge0.
$$
未试验处不计失效。取[主动平面](../arrival/monitor.md#同一张振幅表)，$a$ 为被动块的平方振幅，$\rho_q$ 是其在图 $q$ 的真空律，$\rho=\rho_{\mathbf1}$。有只读 $b+Q_{As}$ 以外振幅的递减事件 $D_s$ 和与 $s,A$ 无关的 $\eta>0$，使
$$
 \boxed{\qquad q\text{ 在 } j\text{ 处失效}
                   \ \Longrightarrow\ \rho_q(D_s)\ge\eta .\qquad}  \tag{1}
$$
并且给定 $\xi>0$，在 $A$ 充分大时，对任意 $u\ge0$，
$$
   \boxed{\qquad
       \rho\left\{\sum_j c_j\mathbf1_{D_{2^j}}\ge u\right\}
                       \lesssim_\xi 2^{-u+\xi n}.
          \qquad}                                                   \tag{2}
$$
以下证明及用法均可在有限偶周期图实行，原图均值先用该周期的值，固定 $R,A$ 后取热力学上极限。窗口至多有限个，(1) 中原均值与门槛可预留固定小余量。外部可取全周期的盒外，因而不必先对无限多个振幅定义一种在所有 $q$ 下通用的条件版本。

## 将整批变成一个单调事件

用 $F_i^A,F_i^B$ 表同一张位置表 $i$ 的单项式在两块上读，各用一根带 $\sqrt2$ 的实轴。取 $i$ 时也指定 $r$，记 $w_i=\prod_l u_s(i_l)$，$e_i=\pi F_i^A=\pi F_i^B$。给出振幅后两者的角平均均非负，对 $a$ 分别递减、递增。记 $H_i^A(S),H_i^B(S)$ 为原图上只给出 $a_S$ 的条件均值，令
$$
      L_s(S)=\sum_i w_i\big[(H_i^A(S)-e_i)_+
                                   +(e_i-H_i^B(S))_+\big].
$$
取 $S_s=(b+Q_{As})^c$，$D_s=\{L_s(S_s)>\epsilon/2\}$。由两块的格条件这是递减事件。

令 $P_i=\langle F_i^A\rangle_q=\langle F_i^B\rangle_q$。取 $\rho_q$ 下条件均值 $J_i^A,J_i^B$，仍只给出 $a_{S_s}$。按[固定外侧的比较 (1)](../arrival/scout.md#只在外面保留被动块的振幅)，$J_i^A\le H_i^A,\ J_i^B\ge H_i^B$，逐个位置用同一论证。故对 $P_i-e_i$ 的两种符号，分别用 $J_i^A-e_i$ 或 $e_i-J_i^B$ 的期望，在 $D_s^c$ 上合计至多 $\epsilon/2$。在 $D_s$ 上负偏差付 $\sum w_i e_i\lesssim1$ 乘事件概率，正偏差至多付
$$
      \rho_q(D_s)^{1/2}
                     \sum_{r=1}^d\langle X_{u_s}^{4r}\rangle_q^{1/2}
           \lesssim \rho_q(D_s)^{1/2}\big(1+E_s(q)\big).
$$
第一步先用非负的 $J_i^A$ 补全所有位置，再用条件 Jensen。第二步用[同窗高斯矩上界](../amplitude/tilt.md#一根外腿的高阶相对估计)及
$\langle X_{u_s}^2\rangle_q^r\le\langle X_{u_s}^{2r}\rangle_q
\le \pi X_{u_s}^{2r}+E_s(q)$。移项即得 (1)。同一尺度允许固定有限种 $u_s$，取事件的并、把 $L_s$ 换成各自的和即可。

## 嵌套外部

对 $t\ge s$，$d=1$ 时有
$$
           \rho L_s(S_t)\ \lesssim\ g_{\lfloor At/2\rfloor}/g_s .
                                                                    \tag{3}
$$
对一对普通腿由[两种染色 (1)](../fock/exterior.md#一张共同的外部表)和[过点镜面 (6)](../../continuity/real-wick.md#反射图和二阶球谐)立得。在 $2r$ 腿时，先对全部位置求和，按同一染色式只要估计至少一条真实配对桥离盒的质量。保留一条这样的桥，其余 $r-1$ 条在该桥的末图按全部配对读。给出首桥后，余图矩的高阶 Jensen 允许在轴值衰减的指数上损失任意小量。

令 $P_s(S)$ 是 $u_s\to u_s$ 开桥触及 $S$ 的质量。对普通 $2r$ 腿可用 Hölder，固定任意 $0<\gamma<1$，得到
$$
                 \rho L_s(S_t)
                       \le C_\gamma(g_{\lfloor At/2\rfloor}/g_s)^\gamma .
                                                                   \tag{4}
$$
确实固定一条离盒桥后，余图同窗 $2r-2$ 阶矩的 $h$ 次幂由 $h(2r-2)$ 阶矩上控，取足够大整数 $h$。去掉离盒限制并把第一条桥接回，积分至多原图 $2+h(2r-2)$ 阶矩，按同窗界一致有界。又 $P_s(S_t)\lesssim g_{\lfloor At/2\rfloor}/g_s$，因为 $A$ 足够大，六张镜面的反射点对至少隔 $At/2$。这证明 (4)。下文只需 (4)。

对 $T\subset S$ 及只读 $a_T$ 的非负递减 $U$，有
$$
          \rho[U L_s(S)]\le (\rho U)\rho L_s(S)+\rho[U L_s(T)] .
                                                                    \tag{5}
$$
逐项取 $Y=H_i^A(S)-e_i$ 或 $Y=e_i-H_i^B(S)$，均递减且均值零。$Y-Y_+$ 也递减，由 FKG 得
$\rho[U Y_+]\le (\rho U)\rho Y_++\rho[U Y]$。最后一项用塔式法则再取正部即可。这一步允许在每个尺度另选正负方向。

## 每组只取最早一次失效

固定大整数 $h$，把 $0\le j<n$ 按顺序分成长度 $h$ 的组，末组允许较短。每组有事件发生时只记最早的指标，得到子表 $j_1<\cdots<j_k$，置 $s_l=2^{j_l}$。暂时只要求这些事件发生。令
$$
       p_l=\rho\left(\bigcap_{i=l}^k D_{s_i}\right),\qquad p_{k+1}=1 .
$$
用 $D_{s_l}$ 的定义，先付一次 $2/\epsilon$，再把 $L_{s_l}$ 的条件集从 $S_{s_l}$ 递推到 $S_{s_k}$。每次用 (5)，第一项用 (4)，第二项去掉刚移到的事件。得到
$$
      p_l\le C_{\gamma,\epsilon}
              \sum_{i=l}^k
              (g_{\lfloor As_i/2\rfloor}/g_{s_l})^\gamma p_{i+1}.
                                                                    \tag{6}
$$
故 $p_1$ 按这张表的连续分段求和，分法至多 $2^k$ 种。取 $A\ge2^{h+1}$。对一段 $l$ 到 $i$，相应的负对数
$$
          \log_2(g_{s_l}/g_{\lfloor As_i/2\rfloor})
$$
至少为从 $j_l$ 起到 $j_i$ 所在组末尾的全部 $c_j$ 之和。各段的这些指标区间互不相交，且包含实际发生事件的全部指标。确实在任一有事组中，所用位置是最早的那次。

因此只要该子表能由 (2) 的事件产生，(6) 给出
$p_1\le (2+2C_{\gamma,\epsilon})^k 2^{-\gamma u}$。至多有 $(h+1)^{\lceil n/h\rceil}$ 种子表。总费用 $\sum_{j<n}c_j\le 3n+O(1)$，由[轴值下界](../../../../phase-diagram/work/response/annulus.md)及 $X_R\lesssim R^2$ 得到。先取 $\gamma$ 接近一，再取 $h$ 充分大，得 (2)。

若改问一个固定子表上事件同时出现，在这个子表上也可用 (6)。应用于真实路径时还需支付[每个已选指标一次的后验费用](ticket.md)，因而每组只取一次也适用于那个情形。
