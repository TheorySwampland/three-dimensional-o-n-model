# 去主模实场落在四阶亏损的平方根尺度

**研究推导，待复核。** 在[实场磁极点](quench.md)的基础上，把实场方差及增边参数与一的距离一起缩到 $\sqrt d$。典型配分这时读取整条磁根剖面。这个结论允许实场使用所有颜色，并保留任意固定阶的局部二次和与格点磁插入。下文不要求剖面具有严格的四次指数尾。

## 结论

固定有限整数 $N\ge3$，三维最近邻零场单位球面，取[偶周期磁化率端点](../../continuity/endpoint.md)在该温度的周期热力学极限，假设 W，取[前页](quench.md#结论)的可积二荷纪录、主窗和共同子列。记
$$
       d=1-\langle M_1^4\rangle_0/3,\qquad
       \eta=d^{1/4},\qquad \tau=\eta^2,\qquad
       \mathcal L(z)=\lim_R
           e^{-|z|^2/(2\tau)}\langle e^{z\cdot M/\eta}\rangle_0 .
$$
用[磁根的取限](../continuation/response/ising.md)再取共同子列。令
$$
 r_*=\sup\left\{r:\int_{\mathbb R^N}
                  e^{r|z|^2/2}\mathcal L(z)\,dz<\infty\right\}>0 .
$$
固定 $x\in\mathbb R$、实半正定色阵 $Q=\operatorname{diag}(q_j)$，仍在其特征基里计算。$T=\operatorname{tr}K$，$\xi$ 为标准高斯表，
$$
 \begin{aligned}
 Z_{x,Q}&=\left\langle\exp\left\{
     \tfrac12(1+x\tau)|M|^2+\eta\sum_j\sqrt{q_j}\,\xi_j^\top P Y^j
                                  -\tfrac12\tau T\operatorname{tr}Q
                                 \right\}\right\rangle_0,\\
 A_j&=(1-c)q_j+c\bar q,\qquad
           \bar q=\operatorname{tr} Q/N,\qquad
           c=\lim\alpha b_R/g_R .
 \end{aligned}
$$
则按纯噪声概率，
$$
 \boxed{\quad
        \eta^N Z_{x,Q}\ \longrightarrow\
          I(x,Q)=\int_{\mathbb R^N}
               \exp\left(\tfrac12\sum_j(x-A_j)z_j^2\right)
                    \mathcal L(z)\,\frac{dz}{(2\pi)^{N/2}} .
       \quad}                                                       \tag{1}
$$
右侧有限等价于 $x<r_*+\min_j A_j$。有限时以该积分归一为 $Z\in\mathbb R^N$ 的分布，$d_j(Z)=c(Z_j^2-|Z|^2/N)$，以 $\pi_{x,Q}$ 表真实归一律。对固定整数 $k\ge0$ 和多项式 $p$，
$$
  \boxed{\quad
    \left\|\pi_{x,Q}[p(\tau D)(\eta Y)^{\otimes k}]
        -\mathbb E[p(d(Z))(v Z^\top)^{\otimes k}]\right\|_{\rm HS}
                    \ \longrightarrow\ 0\quad\text{依概率}.
       \quad}                                                       \tag{2}
$$
特别 $\eta M$ 的分布和所有固定次矩均按这个剖面计算。若在 $Q$ 上另加任意共同方差 $aI$，同时将 $x$ 增加 $a$，则 (1)–(2) 的所有极限不变。

## 有限宽度的端点

把 $\langle e^{h M_1}\rangle_0=\prod_j(1+\lambda_j h^2/2)$ 的参数降序排列，按共同子列记 $\lambda_j/\tau\to\ell_j$，$\sigma^2=1-\sum_j\ell_j^2$。则
$$
       \mathcal L(z)=e^{-\sigma^2 |z|^4/8}
               \prod_j (1+\ell_j |z|^2/2)e^{-\ell_j |z|^2/2}.
$$
由 $\sum(\lambda_j/\tau)^2=1$ 截尾即得。若 $\sigma>0$ 或 $\sum\ell_j=\infty$ 则 $r_*=\infty$，后一情形只需保留任意多枚首根作上界。否则 $r_*=\sum\ell_j$。事实上在任意更小参数仍可只用首根支配，而 $e^{r_*|z|^2/2}\mathcal L(z)\ge1$。这也证明 (1) 所述条件的必要性，包括恰在端点而只有一根最弱轴的情况。

## 先放整份正增边

从 $x=0,Q=0$ 开始，把 $e^{|M|^2/2}$ 作高斯积分，辅助参数换为 $z/\eta$。未归一的外积分乘 $\eta^N$ 后为
$$
      e^{-|z|^2/(2\tau)} \langle e^{z\cdot M/\eta}\rangle_0
                                           \frac{dz}{(2\pi)^{N/2}} .
$$
它有 $C e^{-c_0 |z|^2}$ 的密度上界，由[全轴根亏损 (7)](../continuation/response/ising.md)，且密度逐点趋于 (1) 的相应主项。内律是原图按 $e^{z\cdot M/\eta}$ 倾斜，记为 $\mu_z$。以下的未来报告匹配只须对 $\eta P Y$ 使用，即[前页的张量测度](quench.md#保留下一份报告)中输入改为 $\eta Y,\tau D$，报告改为 $\sqrt b\,\eta P Y+\zeta$，$b$ 任意固定非负数。参考输入为 $v z^\top,d(z)$，所以该报告只是纯噪声。

固定 $z$，在 $\mu_z$ 下，各固定阶平均范数下有
$$
                         \eta M\to z,\qquad \tau D\to d(z).
                                                                    \tag{3}
$$
第一式见[单层实场 (2)](../continuation/response/ising.md)。第二式对 $z\ne0$ 用[匹配窗的预测 (8)](../blocktilt/pole.md#临界应用)及 $Kv=v$。具体地，宏观主特征窗 $F$ 及其势 $p_F$ 在盒内成固定比例，故该页的张量窗为常数窗；乘回 $2R^3 b_R/\lambda_1$ 及相应的比例常数即可，比例系数也可由前页初值的二次混合矩读出。$z=0$ 则用零场二荷矩。

为说明 (3) 在整份未来报告上仍够用，令 $m=\mu_z Y$，$G_z$ 为垂直于场的一轴二点矩阵。由[任意强度的实场估计 (2)–(3)](refill.md#任意实场下横向平方谱和)，有
$$
 \eta\|m\|\le|z|,\qquad
 \eta\|Pm\|\lesssim \eta |z|^2,\qquad
              \tau\|G_z\|_{\rm HS}\lesssim \eta^2+\eta |z|.
$$
且 $\tau|\mu_z D_j|\le C |z|^2$，由[一访上界](unseen.md#原图实场)。在此处可先旋转场，再用整个横向子空间的对称性。于是 $\eta M,\tau D$ 的任意固定阶矩都至多为 $1+|z|$ 的固定多项式，由[一根没有场的轴](quench.md#一根没有场的轴)的行和证明。该处取一根与场正交的时间轴。对 $\tau D$ 的非轴向分量，可在包含场轴的各平面上使用同一证明中的复平方的虚部，再取横向旋转。

在 $\mu_z$ 下取两份独立输入，以撇号表示第二份。令
$$
         R=\tau\langle P(Y-m),P(Y'-m)\rangle .
$$
对每个固定 $b$，充分大的格距编号上
$$
                   \mu_z^{\otimes2} e^{2 b R}
                  \le \exp\{C_b(\eta^4+\eta^2 |z|^2)\}.              \tag{4}
$$
确实对各轴使用[居中重叠 (3)](refill.md#各轴的报告只付平方精度)，再用 Hölder 即可。又 $\tau\langle Y,Y'\rangle$ 的固定阶矩同样只有多项式增长，且对固定 $z$ 在各固定阶趋于 $|z|^2$。这由两列居中的[重叠与单腿 (2)–(3)](../largefield/center.md#同一图或两份独立图上的重叠)和上列均值、平方谱和估计给出。

先对报告作平移，把信号改为 $\sqrt b\,\eta P(Y-m)$，总变差范数不变。用 $p(\tau D)(\eta Y)^{\otimes k}$ 作权的测度，其密度相对纯噪声的二阶范数平方为
$$
 \mu_z^{\otimes2}\left[p(\tau D)p(\tau D')
                   (\tau\langle Y,Y'\rangle)^k e^{bR}\right].
$$
对固定 $z$，$e^{bR}\to1$ 在二阶成立，由 (4) 和中心化后的 Jensen。故此式趋于 $p(d(z))^2 |z|^{2k}$。与目标常张量的内积也由 (3) 得到，给出二阶匹配。平移量在固定 $z$ 趋零，所以原报告有总变差匹配。对任意 $z$，由 Cauchy 及 (4) 右边所给的范数上界只有多项式乘 $e^{C_b\eta^2 |z|^2}$。于是可对辅助参数积分。归一后，这就给出起点的匹配，包括任何固定精度的未读余模报告。

## 在缩放后的信号上递进

先取 $\min_j q_j=0$ 且 $x<r_*+\min A_j$。在 $0\le s\le1$ 同时使用 $s x,sQ$。[前页的真实小步](quench.md#真实小步)中用输入 $\eta Y,\tau D$，(5) 改为
$$
       H=\tfrac12\left(x|\eta M|^2+
                  \sum_j q_j(\tau D_j-(\eta M_j)^2)\right).
$$
真实全色增边系数 $1+s x\tau$ 对充分大的格距编号始终非负。空轴保持，故 (4) 型的小指数界在该信号单位继续成立，所需均值、二点的 Hilbert–Schmidt 范数及 $\pi_{s x,s Q}\tau D_j$ 由当前的匹配保证。参考侧在 $s$ 处的密度正比于
$$
                   e^{s\sum (x-A_j)z_j^2/2}\mathcal L(z).
$$
确实代 $v z^\top,d(z)$ 到 $H$ 得 $\sum(x-A_j)z_j^2/2$，而 $P v=0$，任何匹配报告都没有参考信号。由严格宽度余量，参考密度有统一的小正平方指数矩。故与前页相同，按三项低阶界选定步长，每步用报告以前的二阶近似处理 $e^{\Delta H}$，只走有限步。每步配分比的参考值均为固定正数，归一无损，得到 (1)–(2)。

若 $u=\min q_j>0$，则先用 $Q-uI,x-u$，仍有同样的宽度余量。末次共同方差只须作真实匹配报告，因为全色平方和为常数。报告的主模扣除正好补回 $u\tau |M|^2/2$，参考侧仍为纯噪声。这也说明收敛时可保留任意固定强度的未来余模报告。若宽度有限且 $x\ge r_*+\min A_j$，用配分的单调性，先降低 $x$ 到有限区间再从左逼近端点，得归一配分趋于无穷。
