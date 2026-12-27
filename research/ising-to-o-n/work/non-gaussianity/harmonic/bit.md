# 在实场下只给一枚横向平方的随机签

**研究推导，待复核。** 在三、四分量的整个近高斯实场区，或一般分量的下述子区间，将[一根横轴的带噪真值](sample.md)换成只读该轴平方的一枚随机签。这里直接证明二荷在真实二荷单位下的二阶预测。对三、四分量，关键是把两块反序同时用于横向的四枚二荷和一对磁端。

## 结论

取[稀疏报告](sample.md#报告与结论)中的三维最近邻零场单位球面、固定有限 $N\ge3$、偶周期磁化率端点的周期热力学极限、W 与可积二荷纪录。主窗为 $M=\sqrt2\sum_i f_i s_i$，加场 $h n\cdot M$，$h\to\infty,\ \epsilon=1-2h^{-2}\log\langle e^{h n\cdot M}\rangle_0\to0$。仍写 $a=h^2/2,\ \eta=d^{1/4}$，记 $\beta_R'=b_R/g_R$，它只表示两个定标的比值。以下任一项足够。

* $N=3,4$。
* $h\eta=O(1)$。
* $\sqrt\epsilon\log(2/\epsilon)=o(\beta_R')$。

沿用[另一根磁窗](spatial.md#设定)的 $D_T(u),H(u)$，$|u_i|\le1$ 任意确定，允许逐格振荡。对固定实对称无迹 $T$，以圈号表示按带场律 $\pi_h$ 定心，则有
$$
 \boxed{\qquad
       h^{-1} D_T(u)^\circ -2(Tn)\cdot H(u)^\circ
                          \longrightarrow0\quad\text{于二阶均方}.
       \qquad}                                                       \tag{1}
$$
对 $u$ 一致。第二种条件直接用[移动磁窗的指数估计 (5)](spatial.md#小势下同时改变磁窗)，因 $1\le h\sigma=O(1)$，两个符号的对数指数矩均趋零。其余情形只需考虑 $h\eta\to\infty$，可在任一子列上再抽取。

固定 $j\perp n$ 为实单位轴，逐点独立以概率 $p$ 选取。给定真实自旋后，入选处独立生成一枚 $\pm1$ 签，条件均值为
$$
                   \lambda\big((j\cdot s_i)^2-1/N\big),
                                   \qquad 0<\lambda\le1 .
$$
以 $\mathcal O$ 表所选位置和这份签表。于是
$$
 \boxed{\qquad
    p\lambda^2 h^2 R^3 b_R^2\to\infty
     \quad\Longrightarrow\quad
       \sup_{|g_i|\le C f_i}
             \mathbb E_h\operatorname{Var}_h
              \left(\sqrt2\sum_i g_i(n\cdot s_i)\,\middle|\,\mathcal O\right)
                 \longrightarrow0 .
      \qquad}                                                        \tag{2}
$$
确实取 $T=jj^\top-I/N$，按[移动窗的反解](sample.md#把振幅读数改成噪声的平方)选有界 $u_i$。将签乘 $u_i$ 后求和并除以 $p\lambda R^3 b_R$，所得估计给定自旋后均值为 $D_T(u)$，方差至多 $C'/(p\lambda^2 R^3 b_R^2)=o(h^2)$。用 (1) 并按相同确定量定心即可。这里不要求给定签后仍有实锥，也未据此断言给定签后的条件零场谱律。

## 实际二荷单位的二访

旋转使 $n$ 为第一轴，先令 $u_i\ge0$。写
$$
 \begin{gathered}
      X_i=\sqrt2s_i^1,\qquad Y_i=\sqrt2s_i^2,\qquad Z_i=\sqrt2s_i^3,
      \qquad v_i=u_i/(R^3 b_R),\\
      Q=\tfrac12\sum v_i(X_i+\mathrm i Y_i)^2,\qquad
      Q_\perp=\tfrac12\sum v_i(Y_i+\mathrm i Z_i)^2,\qquad
      S_u=\sum v_i T_i .
 \end{gathered}
$$
$T_i$ 是一条普通桥在 $i$ 的实际时间。用 $\mu_{fg}$ 记初图的 $f\to g$ 桥测度，端点用 $\sqrt2$ 实轴，$R_h$ 为扣桥后的实场矩母函数与初图的比。令 $g=g(u)$ 是 (1) 所用的附加窗，$V_g=\langle X(g)^2\rangle_0$。则
$$
 \begin{aligned}
         \int S_u^2\,d\mu_{ff}&=8 V_g+o(1),&
         \int S_u\,d\mu_{fg}&=2 V_g+o(1),&
         \int S_u^4\,d\mu_{ff}&=O(1).
 \end{aligned}                                                       \tag{3}
$$
首项对固定光滑非负窗见[初图上的两次访问](../largefield/row.md#在主窗上先读一条新桥)，该处 $p_f$ 对应这里 $2g$。对一般有界 $u$ 可直接用[二访常数的上界](../continuation/space/pole.md#二访的常数与临界应用)，沿弱收敛子列取[格点权的零场初值](spatial.md#任意格点权的零场初值)，得到上极限不超过 $8\lim V_g$；以下只须上界。为说明等号，零场用 $\langle\Im Q\, X(f)Y(g)\rangle_0=\int S_u\,d\mu_{fg}$，由同一零场初值得第二式。首项的下界在使用 (4) 后由下文的 Cauchy 取等给出。三式中的第四次上界用[横向四枚二荷 (8)](../continuation/space/pole.md#普通平方和控制整桥的指数尾)的第一个不等式，右端在零场由二荷及磁矩控制。

将证明
$$
 \boxed{\qquad
      \int (1+S_u^2)|R_h-1|\,d\mu_{ff}\to0,\qquad
                    h^{-2}\pi_h|Q_\perp|^2\to0 .
       \qquad}                                                       \tag{4}
$$
在三、四分量，[两块反序](../continuation/weight/pole.md#与纵向场正交的两根轴)的证明也给
$$
       \pi_h[|Q_\perp|^4 |\zeta_f|^2]
                           \le\pi_0[|Q_\perp|^4 |\zeta_f|^2],
           \qquad \zeta_f=(Y(f)+\mathrm i Z(f))/\sqrt2 .
$$
确实给定 $Y,Z$ 的平面半径后，展开横向读数为平衡角荷的非负组合，Ginibre 给条件均值随半径不减；场块的磁指数均值不增。使用格条件即可。右边一致有界，所以再用上述横向四枚二荷的切口，得 $\int S_u^4 R_h\,d\mu_{ff}=O(1)$。同样有 $\pi_h |Q_\perp|^2\le\pi_0 |Q_\perp|^2$。由[亲和度 (2)](../plateau/affinity.md#两个实场)，
$\int(\sqrt{R_h}-1)^2\,d\mu_{ff}\le 2\epsilon$，故 Cauchy 给 (4)。

在第三种条件下，用[任意场强的树界 (3)](width.md#带实场的一条桥)得 $\int e^{c_1\beta_R' S_u}R_h\,d\mu_{ff}\le C$。在 $R_h\le4$ 直接用 (3) 和亲和度。在余下部分，$\int_{R_h>4} R_h\,d\mu_{ff}\le8\epsilon$，所以按 $\beta_R' S_u=C_1\log(2/\epsilon)$ 截尾，二次费用至多
$$
                   C(\beta_R')^{-2}\epsilon\log^2(2/\epsilon)=o(1).
$$
这证明 (4) 首项。对第二项，由[全场横向谱 (2)](width.md#横向谱的代价由主磁亏损支付)及[同点中心平方 (1)](half.md#一根空轴)，
$$
            h^{-2}\pi_h |Q_\perp|^2
                       \le C(\beta_R')^{-2}(h^{-2}+\epsilon).
$$
这里两根轴都是空轴，行权 $u_i$ 不增加估计。若 $h\eta\to\infty$，则 $h^{-2}=o(\epsilon)$，由[根亏损 (7)](../continuation/response/ising.md)即得。故有 (4)。

## 对任意另一根磁窗取等

按[磁端接法](../larger/pair.md#有限图上按磁端接法分开)，
$$
  \begin{aligned}
     2\operatorname{Var}_h(\Im Q)
           &=\pi_h|Q_\perp|^2+h^2\int S_u^2 R_h\,d\mu_{ff},\\
     \operatorname{Var}_h(\Re Q)&\le\operatorname{Var}_h(\Im Q),\\
     h^{-1}\operatorname{Cov}_h(\Im Q,Y(g))
                            &=\int S_u R_h\,d\mu_{fg}.
  \end{aligned}
$$
末式是把 $\Im Q=\sum v_i X_iY_i$ 的两腿分别接向一根磁场腿和给定的 $Y(g)$。由 (4) 及 $0\le g\le C f$，末式趋于 (3) 的第二项。又 $\pi_h Y(g)^2=V_g+o(1)$，同样只需 (4) 的零次项。于是 Cauchy 给 $\operatorname{Var}_h(\Im Q)/h^2\ge4 V_g-o(1)$，也就补足了 (3) 的首项下界。

为留住实部的一阶系数，注意对每个非负窗 $l$，
$$
             \operatorname{Cov}_h(\Re Q,X(l))
                        \le\operatorname{Cov}_h(\Im Q,Y(l)).
$$
两者之差为 $\sqrt2$ 倍沿正荷 $l$ 增场时 $Q$ 均值的导数，在正负磁荷源都取 $h f/\sqrt2$ 处计算。固定负荷源，按[同号对数导数比较](../continuation/weight/middle.md#纵向方差)，每处两枚正荷的均值是连续两次对数导数的乘积，两因子都非负且随正荷源不增。故有该号。在 $l=f$ 处两者除以 $h$ 的差趋零，因为 $\pi_h Q=h^2 c_a(u)$，旋转给右侧除 $h$ 为 $2 c_a(u)$，而 $|a\partial_a c_a(u)|\le c_0(u)-c_a(u)\to0$。由 $g\le C f$，两者在 $l=g$ 处除 $h$ 的差也趋零。最后 $\operatorname{Var}_h X(g)\le\pi_h Y(g)^2$，由[空轴比较](../../continuity/real-wick.md#被标记的一条路)。故实部和虚部的两个预测误差都在二阶趋零。由 (4) 次项及旋转得到全体 $T$，拆分正负表即得 (1)。
