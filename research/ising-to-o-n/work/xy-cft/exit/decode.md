# 在真短表比较中保留粗检验的均方根

**适用范围修订。** [字典序首行下界](../isolation/line.md)排除了球形整表按字典序时所需的真实前史小尾。以下涉及这一前提的推导仅保留作改换观测方式时的中间估计，不能据此取得 XY 的唯一性。双侧的真实条件另见[整表重叠](turn.md)。

**条件推导，待复核。** 本页结合[局部罕见事件](rare.md)、[任意粗高斯表](broad.md)及[有界短核差](../isolation/hellinger.md)。取同一个连续单位下的两份共形磁场 $P,Q$，二点系数一致有正上下界。假设 $P$ 的每个有界径向谱带有限维，并在两份场上有[局部罕见事件](rare.md#一致径向准备)中 $K=48,N=200,\theta=1$ 的一致准备。磁维数在 $(1/2,1)$ 的固定紧区间。只用 $P$ 的谱隙选定[粗检验的 $\eta$](broad.md)。

## 尺度和两种观测

用[格胞再生](noisy.md#再生与噪声)阶数 $k=128$ 的固定实窗 $\psi$，取[各自单位格](../isolation/unit.md)的报告，记 $H_m$ 为两份在 $[-m,m]^3$ 整数格上报告的 Hellinger 距离。给定
$$
    a\ge 1000,\qquad D=\sup_{m\ge1}m^{-a}H_m,\qquad
    \epsilon=D^{1/48},\quad 0<\kappa a<\eta/100,\quad
       M=\lceil\epsilon^{-\kappa}\rceil,\quad L=\epsilon^{-1}.
$$
仅在 $0<D\to0$ 时讨论，$D$ 的连续性及分离性见[单位格比较](../isolation/unit.md)。取
$$
            Q'=\operatorname{Law}(e^t\phi_Q),\qquad
              t=(\Delta_Q-\Delta_P)\log\epsilon .
$$
由[该文 (1)](../isolation/unit.md#一只固定盒已经控制两种单位)，$|t|\le C D|\log D|$。

细表取 $\epsilon O(i+u)$ 在半径 $L$ 球内的格，按字典序，双分量信号按 $\epsilon^{\Delta_P}$ 取单位，另加标准高斯。按 $P,Q'$ 读到的细表恰好是 $P,Q$ 各自单位格的相应子表。点数 $n\lesssim\epsilon^{-6}$。短前史保留距离不超过 $M$ 的已读格，距离按格数及最大范数。记 $P_i,Q_i$ 为给定全部前史的真实条件，$p_i,q_i$ 为给定短前史的真实条件。假设
$$
    \mathbb E_{O,u}\sum_i\left(
         \mathbb E_P H^2(P_i,p_i)+\mathbb E_{Q'}H^2(Q_i,q_i)
                 \right)\le C D^2\epsilon^2.                        \tag{1}
$$
这是各场**分别**在自己的单位格上的真条件截断，不比较两份场的条件核。以下证明不预设其它短表界。

粗表取 $1\le m\le\epsilon^{-1/20}$，按单位格窗 $\varphi_a$ 取信号 $S$，如[粗表检验](broad.md)。仅作索引时 $a$ 也记窗及分量。设内部不变 $|f|\le1$，
$$
           G(v)=\mathbb E_Z f(v+Z),\quad F=G(S),\quad
          \|f(S+Z)\|_{L^2(P)}+\|f(S+Z)\|_{L^2(Q)}
                          \le C\omega,\qquad D\le\omega\le 1 .
$$
这里粗表在 $P,Q$ 的原来单位，$Z$ 独立。按[远区加表](far.md)取 $b=8$，令 $R_F$ 为同一张固定表对 $W^+$ 的插值余项。则有 $B<\infty$ 与 $\theta$ 无关，使每个充分小的 $\theta>0$ 满足
$$
        \boxed{\quad
              |(\mathbb E_{Q'}-\mathbb E_P) R_F|
                    \le C_\theta D \epsilon^{\eta/3}
                                           m^B\omega^{1-\theta}.
             \quad}                                                 \tag{2}
$$
这个结论中仍用 $Q'$。撤回原单位并对两份场的最优检验应用 (2) 另作处理。

## 细格中解码粗表

记细表为 $Y=X+Z'$，令
$$
        A_{aj}=\epsilon^{3-\Delta_P}\varphi_a(x_j),\qquad
        \widehat S=AX,\qquad
        F^{\rm obs}(Y)=\mathbb E_\xi f(AY+\xi),
                 \qquad \xi\sim N(0,I-AA^*).
$$
各 $j$ 按双分量配对。再生及矩界给两场 $P,Q'$ 下
$$
       \|\widehat S-S\|_r\le C_r m^{3/2}\epsilon^{128}
                \quad(1\le r<\infty),\qquad
       \operatorname{tr}(AA^*)\le C m^3\epsilon^{3-2\Delta_P}.
$$
故协方差为正，$|\widehat S-S+AZ'|>1$ 的概率是 $O(\epsilon^{200})$。按条件高斯先积分得 $G(\widehat S)$，与 $G(S)$ 的均值误差是 $O(m^{3/2}\epsilon^{128})$。对观测测试的二阶范数，
$$
       \|F^{\rm obs}\|_{L^2(P)}
           \le C\omega,\qquad
       \|F^{\rm obs}\|_{L^2(Q')}
           \le C\epsilon^{-1/4}\omega .                            \tag{3}
$$
确实任意有界函数在两律的二阶范数之差至多为上确界乘 Hellinger 距离。高斯加噪后这个距离至多为所用两信号均方根差的一半，故再生误差如上。将 $Q$ 的粗信号改成 $Q'$ 的代价至多 $C|t|m^{3/2}$，小于 $C\epsilon^{-1/4}\omega$。因而[罕见事件 (4)](rare.md#与细格共用噪声)可对两份律分别用 $\omega$ 及 $\epsilon^{-1/4}\omega$ 的常数倍，超过一时直接用一。

## 真条件链的好坏集

定义
$$
      c_i=2(q_i-p_i)/(p_i+q_i),\qquad C=\sum_i c_i,\qquad
      \tau=\epsilon^{14},\qquad \mathcal B_i=\{|c_i|>\tau\}.
$$
由[短盒联合律](../isolation/short.md#短盒联合律足够)，对两份真律各有
$$
         \|c_i\|_2\le C_0 H_M\le C_1 D\epsilon^{-\kappa a},
          \qquad \Pr(\mathcal B_i)\le C_2 D^2\epsilon^{-2\kappa a}\tau^{-2}.
                                                                    \tag{4}
$$
这是 $|c_i|\le2$ 与短前史的真实条件公式，边界也成立。另有 $|\mathbb E_P c_i|\le C_3 H_M^2$。每个 $\mathcal B_i$ 只依赖 $B_{C M\epsilon}(x_i)$ 的真场与细表噪声，此半径小于 $\epsilon^{1/2}$。因 $|C|\le2n$，在坏集 $\mathcal B=\bigcup_i\mathcal B_i$ 对 $F^{\rm obs}$ 的两个均值及 $\mathbb E_P C F^{\rm obs}$ 都用[罕见事件 (4)](rare.md#与细格共用噪声)，总费用至多
$$
       C_4 n^2\left(\epsilon^{-5/4}\omega D^2
                            \epsilon^{-2\kappa a}\tau^{-2}
                             +\epsilon^{200}\right)
                    \le C_5 D\omega\epsilon^2.                     \tag{5}
$$
这里用 $48-12-28-5/4-2\kappa a>2$。在 $Q'$ 的准备中同时将磁场单位和观测事件缩回 $Q$ 即可。

在好集上写 $\ell=\log(\prod q_i/\prod p_i)$，则 $|\ell|\le C_6 n\tau$，且
$$
            |e^\ell-1-C|\le C_7 n\tau\sum_i|c_i| .
$$
按 (3)、(4) 对真 $P$ 积分，乘 $F^{\rm obs}$ 的费用至多 $C_8 n^2\tau D\epsilon^{-\kappa a}\omega$。令 $p,q$ 为两份真实细表密度，$\tilde p,\tilde q$ 为短核乘积。在好集上 $\sqrt{\tilde q}=e^{\ell/2}\sqrt{\tilde p}$，所以
$$
     \|\mathbf1_{\mathcal B^c}(\sqrt q-e^{\ell/2}\sqrt p)\|_2
                          \le H(q,\tilde q)+C_9 H(p,\tilde p).
$$
由[停止的平方根似然 (3)](../isolation/hellinger.md#从单步到整表)及 (1)，右边的网格平均为 $O(D\epsilon)$。另一因子是两份真实平方根之和乘 $F^{\rm obs}$，按 (3) 支付 $C\epsilon^{-1/4}\omega$。故结合 (5)、短核的均值及再生误差，得到
$$
   (\mathbb E_{Q'}-\mathbb E_P) F
         =\mathbb E_{O,u}\sum_i\operatorname{Cov}_P(c_i,F^{\rm obs})
                                      +O(D\omega\epsilon^{1/2}).     \tag{6}
$$
所用坏集只由一个个实际短核给出，没有将整表 Hellinger 的平方作为此处的余项。

## 撤去共享噪声

记 $D_i=J_i\cup\{i\}$ 为本站和短前史，用 $c_i^\circ=c_i-\mathbb E_P c_i$。定义
$$
          U_i=\mathbb E_{Z'}c_i^\circ,\qquad
          V_{ij}=\mathbb E_{Z'}[Z'_j c_i^\circ]\quad(j\in D_i).
$$
由 (4)、$|c_i|\le2$ 与条件 Hölder，有固定 $p>2$ 使
$$
             \|U_i\|_p+\|V_{ij}\|_p\le C_p D\epsilon^{-\eta/10}.
                                                                    \tag{7}
$$
例如先把 $c_i$ 的阶数略提至 $p'>p$，使 $2(48-\kappa a)/p'>48-\eta/10$，再用噪声的高阶矩。

给定真场后，$Z'_{D_i}$ 与 $AZ'+\xi$ 均为标准高斯，交叉协方差为 $A_{D_i}$ 的转置，矩阵只取 $D_i$ 的列。条件期望从后一高斯空间映到前一空间，扣掉次数零和一次后，其二阶算子范数至多 $\|A_{D_i}\|_{\rm op}^2$。这是奇异值分解后各坐标的 Hermite 多项式按相应幂相乘，由高斯指数生成函数直接得到。因此
$$
 \begin{split}
  \operatorname{Cov}_P(c_i,F^{\rm obs})
       &=\langle U_i G(\widehat S)\rangle_P+
             \sum_a\sum_{j\in D_i} A_{aj}\cdot
                 \langle V_{ij}\partial_a G(\widehat S)\rangle_P
                         +R_i,\\
  |R_i|&\le C D\epsilon^{-\kappa a}\omega
                                 M^3\epsilon^{6-2\Delta_P}.
 \end{split}                                                       \tag{8}
$$
第一阶系数由对标准高斯平移微分给出。余项先对噪声用上述算子界，再对场用 Cauchy、(4) 及再生后粗测试的二阶矩。每个细格只碰有界个 $\varphi_a$，所以 $\|A_{D_i}\|_{\rm op}^2$ 用平方和即可。仅 $O(m^3\epsilon^{-3})$ 个 $i$ 有这些列非零。由 (5) 所在的[导数公式](broad.md#各环上的导数)，将 $\widehat S$ 换回 $S$ 的全部费用至多 $C n D\epsilon^{-\eta/10}m^{3/2}\epsilon^{128}(1+M^3\epsilon^{3-\Delta_P})$。

## 对插值余项求和

在固定表的每个余弦上同时用 (6)–(8) 的对应展开。可直接按[有界短核比较](../isolation/short.md#平均短条件的使用)及[共享噪声项](noisy.md#先撤去局部噪声)进行，此处 $n\lesssim\epsilon^{-6}$，$K=48$，再生阶数为 $128$，所有全表二次和再生费用均有至少一阶 $\epsilon$ 增益。条件尾的平方根由 (1) 即有一阶增益。固定表若含非内部不变余弦，仍按原高斯去噪公式，因两份模型及局部核内部不变，也可把读数平均后再使用。插值系数总和受[粗表估计 (1)](broad.md#插值与结论)控制。

在 (8) 中取 $s=C_0 M\epsilon$，用[向量投影 (3)](broad.md#插值与结论)。先将 $A_{aj}$ 中的窗系数换到 $x_i$，再取完整局部规则中 $V_{ij}$ 的最低磁分量。所有相关 $i$ 距大盒边界至少 $L/2$。各 $j-i$ 的系数相同，平均 $u$ 后恰给公共系数乘
$$
              \sum_{a,l}\int \varphi_a^l(x)
                     \langle\phi^l(x)\partial_a G(S)\rangle dx
                 = N(F).
$$
它在 $R_F$ 中消失。系数与固定余弦使用的是同一个 $V_{ij}$，高斯一阶系数同为读数的第一导数。剩余费用至多
$$
    C_\theta D m^{B+3}\omega^{1-\theta}
            \epsilon^{-\eta/10} M^3\epsilon^{-\Delta_P}s^{\Delta_P+\eta}.
$$
$U_i$ 的主项按[补整格](noisy.md#恢复空间平均)处理。因 $m\ll L$，[粗表远区 (4)](broad.md#插值与结论)使盒边修正至多
$C_\theta D m^B\omega^{1-\theta}\epsilon^{-3-\eta/10}L^{3-b}$。位移及旋转平均后，按[粗表响应 (2)](broad.md#插值与结论)，内部积分至多
$$
     C_\theta D m^B\omega^{1-\theta}\epsilon^{-\eta/10} M^3 s^\eta.
$$
因 $\kappa a<\eta/100$，以上各项和 (8) 的噪声余量在增大 $B$ 后均给 (2)。本页式 (1) 在这一观测几何中已被排除。这里的 $48,128$ 是便于一次保留检验均方根的选择，未主张最优。
