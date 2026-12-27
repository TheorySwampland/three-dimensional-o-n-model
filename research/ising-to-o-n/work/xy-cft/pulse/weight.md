# 两孔条件积中每个物理荷的概率

**研究推导待复核。** 取三维临界自由 XY 的任一伸缩不动磁聚点。在[一孔相位](phase.md)的同心方片几何，内片 $D$ 边长 $r$，外框 $C$ 边长 $R$，外端 $E=\Pi\setminus C$，$u=r/R\le1/40$。用[整补条件积](../clock/defect.md#一端是整个外部)的正则参数。记
$$
          p=p(dc)P_c(dx\,dy),\qquad q=p(dc)p_c^D(dx)p_c^E(dy),
          \qquad \Omega=\sqrt{dp/dq} .
$$
$\mathcal K=L^2(q)$ 为完整物理空间，$G$ 为[全局紧交换群](../comparison/symmetry.md#从有限表取出酉)。各非零荷空间 $\mathcal K_\chi$ 的正交投影 $Q_\chi$ 都是乘子，记其支撑为 $S_\chi$，其物理径向底能为 $d_\chi$。这里 $\chi$ 是 $G$ 的特征标，未取磁转角的 Fourier 系数。

## 结论

给定 $L>0$ 与 $0<\theta<1$，对上述两孔条件积有
$$
  \boxed{\qquad
                q\!\left(\bigcup_{d_\chi\ge L} S_\chi\right)
                          \le C_{L,\theta}\,u^{\theta L}.
       \qquad}                                                      \tag{1}
$$
反过来，给定 $L_0<\infty$，存在 $c_{L_0}>0$ 使
$$
  \boxed{\qquad
               q(S_\chi)\ge c_{L_0}\,u^{2d_\chi}
                             \qquad(0<d_\chi\le L_0).
       \qquad}                                                      \tag{2}
$$
常数不需依赖场或实际出现的荷数。特别若有一枚底能为三的非磁物理荷，则条件积落入其支撑的概率介于 $c u^6$ 与每个 $C_\epsilon u^{3-\epsilon}$ 之间。两种幂不同，未证其中之一就是实际指数。

## 用同一对正算子测出全部荷

物理空间可分，由[共同径向秩](../copy/purity.md#结论)即可见。取一列强星稠密的群成员 $g_j$。它们的联合特征值
$\underline\chi=(\chi(g_j))_{j\ge1}$ 区分所有出现的荷。在所有成员上使用同一对孔，令 $v_j=v_j(x,c)$ 为在内孔五倍片上实现 $g_j$ 且支在六倍片的局部相位。由[两孔相位分解 (1)](phase.md#按一只小孔的余面确定相位)，有
$$
       \underline v=(v_j)_j,\qquad \underline w=(w_j(y,c))_j,\qquad
       \underline v=\underline w\quad p\text{ 几乎处处},\qquad
       \underline v\,\overline{\underline w}
                =\underline\chi\quad q\text{ 几乎处处于 }S_\chi .
$$
特别给定 $c$ 取两份独立的 $P_c$ 样本 $l=(x,y),l'=(x',y')$，则
$\underline v(x,c)\overline{\underline v(x',c)}$ 的分布 $\lambda$ 在 $\underline\chi$ 处质量正是 $q(S_\chi)$。

取 $a>0$ 足够大，满足 $\theta/(1-\theta)<a/2$。在原格用[依阶数选参考 (3)–(5)](../clock/defect.md#依阶数选择的局部密度)及其整外端版本，得到局部正投影 $T_{D,n},T_{E,n}$，分别由四倍片及外框半边长以外的面角控制。下标 $n$ 为格距倒数，省略号的 $T_D,T_E$ 是它们在物理空间的单次压缩，皆为正收缩。这里所选参考可以依赖 $a$，不是前页对整个 $c$ 取的两张平均投影。写原格变量为 $z,l$，对应条件律为 $P_{n,z}$。有正权 $w_z(l)$ 使
$$
       E_{p_n} w_z^{-a}\le C_a,\qquad
             E_{P_{n,z}} w_z^2=1.
$$
对上面的两样本构造取原格版本，局部各 $v_{j,n}$ 取模一磁代表。另取同一份两样本测度乘 $w_z(l) w_z(l')$，将相位商的像测度记为 $\lambda'_n$，总质量至多一。取有界连续非负函数 $f\le1$，由 Hölder 和两槽 Cauchy，
$$
             \int f\,d\lambda\le C_\theta
                             \left(\int f\,d\lambda'\right)^\theta ,
             \qquad \lambda'=\lim_{\mathscr U}\lambda'_n .          \tag{3}
$$
这里先对有限相位表的函数取极限，未加权部分以[给定余面的条件表](../fixed/turn.md#三份连续记录)或两样本的 Fourier 矩传递。一般连续函数用紧乘积空间上的一致逼近。由有限测度正则性，(3) 也用于任意 Borel 事件。

$\lambda'$ 的每一枚 Fourier 矩恰是一份物理矩阵元。给定有限支撑整数表 $(k_j)$，令 $g=\prod_j g_j^{k_j}$、$v=\prod_j v_j^{k_j}$。用[同层两次插入 (5)](../clock/defect.md#从两次量子插入到真实重抽)，有
$$
 \begin{aligned}
         \int\prod_j t_j^{k_j}\,d\lambda'(t)
           &=\langle v^*\Omega,T_E T_D v^*\Omega\rangle \\
           &=\langle T_E\Omega,g T_D\Omega\rangle .
 \end{aligned}                                                       \tag{4}
$$
内积取第二槽线性。第一步是原格秩一核的直接乘法，$v^*\Omega$ 有强代表，两处投影有正离支撑，故可先压缩再相乘。第二步由 $v$ 在 $T_D$ 上实现 $g$、与 $T_E$ 对易及 $g\Omega=\Omega$。不要求不同 $v_j$ 的选择在整个平面上已构成群表示。

展开右端的共同荷，得到复测度
$$
               \sum_\chi \langle T_E\Omega,Q_\chi T_D\Omega\rangle
                                              \delta_{\underline\chi}.
$$
总变差至多一，由两个荷正交分解作 Cauchy。有限 Fourier 多项式决定测度，故它就是 $\lambda'$，特别各系数非负。

## 模四分之一次幂给出谱尾

以两孔中心为原点，$M_s$ 为半径 $s$ 的盘代数。可取 $T_D\in M_{4r}$、$T_E\in M_{R/5}'$。距离余量来自四倍内方片及外框半边长以外的支撑；对整外因子用[外端压缩](../pulserow/far.md)。令 $\Delta_s$ 为 $M_s$ 的真空模算子。群保真空且保持各盘，故任意荷投影之和 $Q$ 均约化 $\Delta_s$。取 $s=R/5$，则
$$
             \langle T_E\Omega,Q T_D\Omega\rangle
              =\langle\Delta_s^{-1/4}T_E\Omega,\,
                                     Q\Delta_s^{1/4}T_D\Omega\rangle.
$$
第一份范数至多一。把盘按物理长度除以 $s$，第二份用[缩盘 (5)](../copy/frame.md#较小的盘)。若 $Q=\sum_{d_\chi\ge L} Q_\chi$，则其像的径向谱皆不低于 $L$，故
$$
                    \|Q\Delta_s^{1/4}T_D\Omega\|
                                   \le (4r/s)^L .
$$
物理伸缩与平移均保持每个荷。将此估计用于 (4) 后的测度，再用 (3)，即得 (1)。

## 同一条件下只有有限多个相位有显著质量

记 $\mu_c$ 为给定 $c$ 后 $\underline v$ 或 $\underline w$ 的共同分布。它几乎处处为纯原子。确实 $P_c\ll p_c^D\otimes p_c^E$，在前者下两个相位相等；独立同分布的两相位在非原子位置相等的概率为零。故在 $P_c$ 的第一边缘下也不可能取非原子值。

固定 $L>0$，令 $\mathcal A_L=\{\underline\chi:d_\chi<L\}$，其大小 $N$ 由[共同秩上界](../copy/purity.md#结论)控制。记 $\delta_c$ 为从 $\mu_c$ 独立取两份后其商不在 $\mathcal A_L$ 的概率。则在每份 $c$ 下，$\mu_c$ 的前 $N$ 大原子以外的总质量满足
$$
                        \beta_c\le 2N\delta_c .
$$
事实上若最大原子质量小于 $1/(2N)$，给定任一份值后另一份落入允许的 $N$ 个值内的概率小于 $1/2$。否则固定第二份在一个最大原子，第一份落于该原子乘 $\mathcal A_L$ 外的质量至多 $2N\delta_c$。因此
$$
                            E_p\beta_c\le C_{L,\theta}u^{\theta L}.
                                                                    \tag{5}
$$
这里 $N$ 有限并且与 $u$ 无关，可依所需尾幂选取 $L$。

## 两份互为模共轭的收缩

给定非平凡 $\chi$、$d=d_\chi\le L_0$，由[盘的定量制备 (1)](../copy/frame.md#结论)有 $X_1\in M_1$，荷为 $\chi$、范数至多一，且
$$
               \|\mathbf1_{\{D_{\rm p}=d\}}\Delta_1^{1/4}X_1\Omega\|
                                \ge c_{L_0}>0.
$$
将 $X_1$ 缩至半径 $h=r/4$ 的盘得 $X$。令 $s=\sqrt{2Rh}$，$J_s$ 为 $M_s$ 的真空模共轭。置 $Y=J_s X J_s$，它支在半径 $s^2/h=2R$ 之外，故在外孔 $E$。此处用[物理反演 (1)](../fixed/inversion.md#结论)及等时共轭，$J_s$ 是这两者之积。于是 $Y$ 的荷为 $\bar\chi$，并有
$$
        \langle Y^*\Omega,X\Omega\rangle
             =\|\Delta_s^{1/4}X\Omega\|^2
             \ge c_{L_0}^2(h/s)^{2d}
             \ge c'_{L_0}u^d .                                    \tag{6}
$$
等式由 Tomita 关系 $J_s X^*\Omega=\Delta_s^{1/2}X\Omega$，第一处不等式仍由缩盘。

在 $q$ 图中 $f=X\Omega$、$g=Y^*\Omega$ 都支在 $S_\chi$。对任一有界 $y,c$ 乘子 $B$，$X$ 与之对易，故 $\|Bf\|\le\|B\Omega\|$。同理 $g$ 在 $x,c$ 上的模平方边缘由真空边缘上盖。这里的对易可先取严格留有余量的开片，再用[两孔乘子](../clock/defect.md#一端是整个外部)的有界代表或开片生成性。$X,Y$ 到相应孔沿均有正距。因而给定 $c$ 后，在 $w$ 的值为 $t$、$v$ 的值为 $\underline\chi t$ 的那部分，$f,g$ 的平方积分分别至多为 $\mu_c(t),\mu_c(\underline\chi t)$，其中 $\mu_c(t)$ 表单点质量。于是
$$
      |\langle g,f\rangle|
            \le E_p\sum_t\sqrt{\mu_c(t)\mu_c(\underline\chi t)} .
$$
将 $t$ 限在前 $N$ 大原子上，用 Cauchy 得
$\sqrt{N q(S_\chi)}$，因为独立相位的商等于 $\underline\chi$ 的条件概率正是 $\sum_t\mu_c(t)\mu_c(\underline\chi t)$。余下部分再用 Cauchy 上盖为 $\sqrt{E_p\beta_c}$。由 (3)–(5) 保留常数，
$$
             E_p\beta_c\le 2N C_\theta (20u)^{\theta L},\qquad
                      N\le e^{C(1+L^{2/3})}.
$$
取固定的 $\theta\in(0,1)$，再取 $L$ 充分大。因 $20u\le1/2$，对任一 $d\le L_0$，右边的平方根都至多为 (6) 下界的一半，$L$ 的选择只依赖 $L_0$。于是
$\sqrt{N q(S_\chi)}\ge c'_{L_0}u^d/2$，得到 (2)。

## 对一组局部相位的含义

若只考虑在所有底能小于 $L$ 的荷上均取值为一的群成员，则[一孔相位 (2)–(4)](phase.md#按一只小孔的余面确定相位)的幂 $b$ 可取任意 $b<L$。确实局部相位给定余面的两份独立值不等时，交叉样本的群值非一，因此落在 (1) 的高荷支撑内。控制圈取得充分小以便应用[局部效果 (1)](effect.md#结论)，只须把 (1) 的 $\theta$ 和该处的幂都取充分接近一。不同于[磁二荷给出的共同上盖](../pairball/charge.md#结论)，这里允许先指定希望检测的物理荷集。
