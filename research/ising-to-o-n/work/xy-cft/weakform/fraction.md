# 分数阶偏移矩和远端磁窗

**研究推导，待复核。** 取[两个截面的运输界](transport.md)的 W、$H_0=P_u,\ p=P_v,\ K_L$ 和 $\mu_L$。记 $d=\Delta-1/2$，$\eta$ 为[外整锥模偏移的有限部分](../atlas/spectrum.md#两个切面的归一)。假设对某个 $0<\beta\le1$ 有
$$
                  \eta(1)=1,\qquad
                \int|\lambda|^\beta d\eta(\lambda)<\infty .         \tag{1}
$$
$\beta<1$ 时不要求 $K_\infty$ 有限一阶矩。

## 结论

对[物理磁点热输入](transport.md#静止磁窗的极限方向) $\xi(a,V,y_0)$，有
$$
                  W_2^2(\mu_L,\mu_\infty)=o(L^{-\beta}).
                                                                    \tag{2}
$$
因此对任意 $h\in C_c(\mathbb R\setminus\{0\})$，同页 (4) 的实平移远端极限对所有 $R\to\infty,\ R=O(L^\beta)$ 成立。另有纯质量形式。此处改以 $R$ 表实际半径，$H=\mathsf M^2/4,\ g=e^{-aH}\gamma$，$\sigma$ 为[光面标准化形状](../modular/shape.md)。当外窗尺度 $X\to\infty,\ X=O(L^\beta)$ 时，
$$
 \boxed{\quad
  X^3\left\langle e^{iLH}g,\,
        \int h\left(\frac{R z}{L X}\right)d\sigma(z)\ e^{iLH}g\right\rangle
             \longrightarrow
                \frac{\|\mathsf M^{3/2}g\|^2}{4\pi}
                         \int h(t)|t|^{-4}\,dt .
       \quad}                                                       \tag{3}
$$
$R=0$ 时把乘子补零。(1) 尚未由 W 得到。末节还给不要求一阶矩的对角子列。

## 剖面亏损的积分上界

取[逐点解析下盖](poisson.md#结论)中的 $y=1$。只用 $\eta(1)=1$，有
$$
       b_o(t)=1-\|u(t+i)\|^2
         \le C_d\int \min\left(1,\frac{1+|\lambda|}{1+|t|}\right)
                                                         d\eta(\lambda).
                                                                    \tag{4}
$$
确实在 $t>1,\ |\lambda|\le t/4$ 用[单侧展开](poisson.md#贴近实边的单侧一阶展开)，误差由 $C_d(t^{-2}+|\lambda|/t)$ 上盖，其余用尾概率。负轴同理。因此 $\beta<1$ 且 (1) 成立时，$b_o(t)=o(|t|^{-\beta})$。

对 $\xi(a,V,y_0)$ 满足
$$
          K_L[\xi]\ \le\,
              C_\xi\left(1+\int\min(L,1+|\lambda|)\,d\eta(\lambda)\right)
                                  \qquad(L\ge1).                    \tag{5}
$$
事实上[有限截面生成元](offset.md#高相位与整锥偏移)中先把 $Q_0$ 换成一次半径，$L H_0$ 与二次项精确抵消，剩下有界。原来的额外项是
$$
           L^{-1}(Q_1-Q_0)[e^{iL H_0}\xi],
$$
$Q_1$ 为含横向部分的一次光面二次矩。由[质量导数乘子](../coboundary/mellin.md#将截面向过去送)，在 $m$ 上求导并作 Mellin 变换即可。具体地，$m$ 上的导数为
$$
      -\frac{a-iL}{2p}\,m\exp\left(-\frac{(a-iL)m^2}{4p}\right)
$$
乘不含质量的因子。Mellin 变换用测度 $m^{2d-1}dm$，平方模除去该因子后为
$$
       C_d |a-iL|^{1-d} p^{d-1} e^{t\arctan(L/a)}
                               \left|\Gamma\left(\frac{1+d-it}{2}\right)\right|^2 .
$$
因而积分在 $dp\,dk$ 上有限，$p$ 近零时横向高斯再给 $p^{1/2}$。由 Gamma 函数的指数衰减及 $b_o$ 为偶，额外项至多
$$
          C_\xi L^{-d}\int_0^\infty (1+t)^d e^{-c_a t/L}b_o(t)\,dt.
$$
用 (4) 后，括号中每个 $\lambda$ 的积分可分别以 $C L$、$C(1+|\lambda|)$ 上盖，后一项只用 $d>0$。这就证明 (5)。同一计算也适用于
$$
                   \xi(p,k,m)=\varphi(p)\chi(k)e^{-a m^2/4}
                                                                    \tag{6}
$$
的物理一次向量，$\varphi$ 支在 $1/2<p<2$，$\chi$ 为固定 Schwartz 单位窗。此时相位中的 $a$ 换成 $ap$，额外项常数可对归一化的 $\varphi$ 一致。原生成元中的常数项只需在两个时刻相减时消去。

## 有限截面的求和

$\beta=1$ 已由[运输界 (2)](transport.md#结论)给出。取 $\beta<1$，由 (1) 及支配收敛，(5) 右端为 $o(L^{1-\beta})$。$K_L[\xi]$ 在 $L\ge1$ 有固定下界，由单调性。故
$$
                       K_{2L}[\xi]-K_L[\xi]=o(L^{1-\beta}).
$$
由[两个有限截面的运输界](transport.md#结论)及三角不等式，
$$
    W_2(\mu_L,\mu_\infty)
        \le\sum_{j\ge0}
                \sqrt{\frac{K_{2^{j+1}L}[\xi]-K_{2^jL}[\xi]}
                                 {2^{j+1} L\,p[\xi]}}
                         =o(L^{-\beta/2}).
                                                                    \tag{7}
$$
比较时只须 $\mu_{2^nL}$ 的弱极限，由 $\eta(1)=1$ 和探测器强收敛给出。最后用比率 $2^{-\beta/2}$ 的几何级数。远端读数按[耦合与连续模](transport.md#静止磁窗的极限方向)即可取得。

## 将光向动量固定为一

对 (6) 取 $\varphi$ 光滑归一，使 $|\varphi(p)|^2dp/p$ 集中至 $p=1$。在 (7) 的二进增量中，一次项只留下 $Q_1[\xi]/(2L)$，其中横向部分与 $\varphi$ 的导数无关。另一项由 (5) 证明中的正积分估计，因此 $\beta<1$ 时的 $o(L^{-\beta})$ 对 $\varphi$ 一致。$\beta=1$ 时用
$$
      K_\infty[\xi]-K_L[\xi]
       =\tfrac{\gamma_o}{2\pi}\|\xi\|^2
                 +Q_1[\xi]/L-(Q_1-Q_0)[e^{iL H_0}\xi]/L .
$$
确实共同的物理伸缩项精确抵消。这一公式对每个固定 $L$ 可先送 $\varphi$ 至 $p=1$。最后一项在此固定纤维仍趋于 $\gamma_o\|\xi\|^2/(2\pi)$，由[逐点极限](poisson.md#结论)及上节 Gamma 函数公式。具体地，正轴主项的 Mellin 密度在 $p=1$ 为
$$
     \frac{4^{1+d}|a-iL|^{1-d}}{32\pi}
                    e^{t\arctan(L/a)}
                 \left|\Gamma\left(\frac{1+d-it}{2}\right)\right|^2.
$$
令 $t=Lr$，用 $t b_o(t)\to\gamma_o/\pi$ 和有界性、$d>0$ 作支配收敛，得到
$4^{1+d}\Gamma(d)\gamma_o/(16\pi (2a)^d)$，正是 $\gamma_o\|g\|^2/(2\pi)$，按质量谱的同一常数归一。这里 $\|\xi\|^2=\|g\|^2$。负轴及 $\tau$ 在固定紧段的读数趋零。故固定 $p=1$ 的两份概率也满足 (2)。对固定 $L$ 的弱收敛由 $p$ 纤维上的平移群强连续，以及真实二次矩和形状在 $\mathcal K$ 中的共同谱取得。

在 $p=1$，有限概率是两个独立量之和。一项为 $\chi$ 上 $Y/L+k/2$ 的谱律，即 $e^{iL k^2/4}$ 共轭后的 $Y/L$；另一项为 $e^{iLH}g$ 上按光面形状取样的 $Rz/L$。前者所有固定阶矩在 $L\ge1$ 一致有界。在整锥概率上，由[条件方向均值 (3)](circle.md#休止系中的条件角平均)，给定 $k,m$ 后是 $k/2+(m/2)Z$，其中 $Z$ 的密度为 $2/(\pi(1+z^2)^2)$。$k,m$ 按归一的 $|\chi(k)|^2dk$ 和 $|g(m)|^2m^{2d-1}dm$ 取样。因此 $X^3$ 倍的远端极限只留密度尾系数
$$
                 \frac2\pi\frac{\|\mathsf M^{3/2}g\|^2}{8\|g\|^2}.
$$
可先以 $k,m$ 紧截断，再以 $Z$ 的尾概率上盖 $C(1+t)^{-3}$ 和有限高阶矩放开。由 (2) 及耦合传回有限截面。有限截面中删去横向量也不改这个极限，因为该量超过 $\epsilon X$ 的概率为 $O_\epsilon(X^{-4})$，余下仍用连续模及远窗的 $O(X^{-3})$ 概率上界。撤去 $\|g\|$ 的归一即得 (3)。

## 对角子列

即使不知道 $\beta=1$ 的矩，对固定磁热输入，若 $\eta(1)=1$ 及 $K_L[\xi]=o(\log L)$，则仍有一列 $L\to\infty$ 使 (2) 右侧为 $o(1/L)$。若只知 $O(\log L)$，同理可沿一列取得 $O(1/L)$。由 (5)，相同量级的截断模偏移一阶矩已足够。

事实上写 $a_n=K_{2^{n+1}}[\xi]-K_{2^n}[\xi]\ge0$，则
$$
        2^n W_2^2(\mu_{2^n},\mu_\infty)
                    \le C_\xi\sum_{j\ge0}2^{-j/2}a_{n+j}.
$$
由 (7) 的第一步及 Cauchy 即得。右侧在 $1\le n\le N$ 的平均分别是 $o(1)$ 或 $O(1)$，先在每个 $j$ 对 $n$ 求和再用指数权支配收敛。故有相应子列。前一情形给[对角光面远窗](transport.md#结论)的完整极限。后一情形对任意固定非负非零 $h\in C_c(\mathbb R\setminus\{0\})$，取 $R=c L$ 且 $c>0$ 充分小，仍有 $R^3\mu_L(h(\cdot/R))$ 的严格正下极限。确实在 $h$ 有正下界的开段取一段紧内窗，整锥概率至少 $c_h R^{-3}$，耦合位移超过余量 $\epsilon R$ 的概率至多 $C_\xi c/(\epsilon^2 R^3)$，选择 $c$ 即可。
