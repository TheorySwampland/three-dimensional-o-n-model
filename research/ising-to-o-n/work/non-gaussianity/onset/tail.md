# 独立两层在非主模方向的指数尾与极点以外的高度

**研究推导，待复核。** 使用[极点报告](report.md)的三维最近邻零场单位球面、任意固定有限 $N\ge3$、偶周期磁化率端点先取周期热力学极限、W、可积二荷纪录及充分大的有限周期逼近。保留单层原律 $\mathbb P$，单轴磁读数 $Y$ 的归一核 $K$，正单位向量 $v$、$M=v^\top Y$、$P=I-vv^\top$ 及
$$
          \eta=(1-\mathbb E(M^1)^4/3)^{1/4},\quad
          \tau=\eta^2,\qquad
          U=M\cdot M',\qquad B=\langle P Y,PY'\rangle .
$$
内积包括全部分量。概率尾用两层独立的原图计算。对临界段以上的高度，使用[带号大场的反正切估计](arctan.md)把固定 $L/\tau$ 提高到 $\tau^{-1}$ 的严格大于一次的幂。

## 结论

任意固定 $0<\zeta<1/3$，记 $H_R=\tau^{-4/3+\zeta}$。存在 $c>0$ 使
$$
     \boxed{\qquad
          (\mathbb P\otimes\mathbb P)\{|B|>k\}
                           \le C e^{-(1+c)k}\qquad(1\le k\le H_R).
            \qquad}                                                  \tag{1}
$$
更精确地，记 $F=F_\delta$ 为按[固定小胞](../harmonic/cell.md#低空间模式与一层内部的符号簇)向每胞的 $v$ 投影，$D=I-F$，$0<\delta<1$ 固定。对任意 $b>0$、$L<\infty$，有
$$
       \Pr\{|\langle D Y,DY'\rangle|>b k\}\le e^{-L k}               \tag{2}
$$
于充分小的固定 $\delta$ 和充分大的 $k\le H_R$。$k$ 的下界可依赖 $\delta,b,L$。符号和幅度都由原层抽取。这里没有对 $k>H_R$ 断言同样的估计。

## 一张表上的例外

固定一根实轴，写 $s=1/k$，$X=\sqrt s\,Y^a$，$X'=\sqrt s\,(Y')^a$，本页 $a$ 表这根轴。在第二层给定该轴的绝对值及其它轴，抽[内部 FK 边](../duplicate/weight.md#参考律中的符号)，记各簇在方窗内的非负列为 $w_C=|X'|\mathbf1_C$，$a_C=v^\top w_C$。给定这张表后 $X'=\sum_C\sigma_C w_C$，其中 $\sigma_C$ 为独立公平符号。令 $\mathcal B_u$ 是[近点对覆盖](../duplicate/shell.md#盒质量与算子范数)中的 $O(u^{-3})$ 个有界重叠盒，$u$ 从一二进向下取至 $1/R$ 级，最后一档包含同点，取 $\mathcal B_1$ 为整窗。令 $v_J=v\mathbf1_J$，
$$
        A_{JC}=v_J^\top w_C,\qquad
        \kappa_J^2=v_J^\top K v_J\lesssim u^{6-\rho}
                          \qquad(J\in\mathcal B_u) .
$$
取固定小 $\xi>0$ 使 $2\rho+2\xi<3$，$\omega=3-\rho/2-\xi$。除去概率至多 $e^{-L_0 k}$ 的一份表集，$L_0$ 可任意固定且充分大，有
$$
 \begin{aligned}
   &\sum_{a_C\ge s}a_C+s^{-1}\sum_{a_C<s}a_C^2\lesssim1,\\
   &\sum_C A_{JC}^2\lesssim u^{2\omega},\qquad
        \sum_C r_C A_{JC}\lesssim u^\omega
        \quad(0\le r_C\le1,\ s\sum_C r_C^2\lesssim1).
 \end{aligned}                                                       \tag{3}
$$
常数可依赖 $L_0,\xi$ 及 $r_C$ 条件中的常数。确实
$$
     \mathbb E\exp\left(\sum_C
           \log\cosh(A_{JC}/(s\kappa_J))\right)
               =\mathbb E \exp(Y_{v_J}^a/(\sqrt s\,\kappa_J))
               \le e^{1/(2s)} .
$$
空盒忽略。对每份和用阈值 $C_{L_0}u^{-\xi}/s$ 后可对全部盒求并。由 $\log\cosh z\gtrsim\min(|z|,z^2)$，取整盒即得首行，对一般盒，$A_{JC}\ge s\kappa_J$ 的总和至多 $C u^{-\xi}\kappa_J$，其余项平方和至多 $C s u^{-\xi}\kappa_J^2$。大项直接相加、小项用 Cauchy 即得余式。例外只看去符号的第二层。

## 每个尺度的矩阵费用

写 $U_u=\sum_{J\in\mathcal B_u}v_J v_J^\top$，
$$
    \mathcal K=\sum_u u^{-\rho} U_u,\qquad
    \mathcal K_\delta=\sum_u u^{-\rho}\min(1,\delta^2/u^2) U_u .
$$
按[同一份核的双差分](../harmonic/cell.md#在核的两个变量上同时取差分)及[小簇矩阵](../duplicate/shell.md#盒质量与算子范数)，逐项有
$K\le C\mathcal K,\ |DKD|\le C\mathcal K_\delta$。下文只在 (3) 的好表上工作。令 $W$ 为全部小簇 $a_C<s$ 的列 $w_C$ 拼成的矩阵，$E=I+F$。取固定小数 $\lambda>0$ 和
$$
          \Gamma=C W^\top
               (\mathcal K_\delta+\lambda E\mathcal K E)W .
$$
该矩阵半正定且逐项非负。则对某个 $c_1>0$，
$$
          \|\Gamma\|_{\rm op}\lesssim s(\delta^{c_1}+\lambda),
               \qquad \operatorname{tr}\Gamma\lesssim s^{c_1}.       \tag{4}
$$
先看 $W^\top U_u W$。其算子范数至多为盒间矩阵的最大行和，故由 (3) 用 $r_C=(a_C/s)\mathbf1_{\{a_C<s\}}$，
$$
           \|W^\top U_u W\|_{\rm op}\lesssim
                   \max_J\sum_{a_C<s} A_{JC}a_C\lesssim s u^\omega .
$$
迹一方面至多为常数乘 $\sum_{a_C<s}a_C^2$，另一方面可按 $O(u^{-3})$ 个盒逐个求和。因此迹至多为
$C\min(s,u^{3-\rho-2\xi})$。这两种上界也适用于以 $EW$ 替换 $W$。事实上算子范数只需测试非负单位列，故两式都在估计盒质量的平方和。在 $u\ge\delta$ 时将盒放大固定倍，$u<\delta$ 时 $F$ 将质量在每个胞中按 $v_i^2$ 摊开，平方和至多为 $\delta$ 档上界乘 $C(u/\delta)^3$。有界倍放大可在最近的更大覆盖档支付。
因为 $\omega>\rho$ 且 $3-\rho-2\xi>\rho$，按二进尺度分别合计即得 (4)。

对大簇 $a_C\ge s$，任选其中部分相加为一列 $w$。由 (3) 有大簇数至多 $C/s$，故 $v_J^\top w\lesssim u^\omega$，盒质量平方和至多 $C u^\omega$，用到了总质量有界。仍由上述核界及胞平均，得
$$
       K(w,w)+K(Fw,Fw)\lesssim1,\qquad
                       K(Dw,Dw)\lesssim\delta^{c_1}.                \tag{5}
$$

## 在另一层取矩

对一列给定的 $g\ge0$ 记
$$
     \ell=K(g,g)+K(Fg,Fg),\qquad
            b(g)=K(Dg,Dg)+\lambda\ell .
$$
格距充分小时所有这样的 $g$ 满足
$$
       \log\mathbb E_{\mathbb P}
             \exp\big(\pm\sqrt{k/b(g)}\,Y^a_{Dg}\big)\le k .
                                                                    \tag{6}
$$
当 $g=0$ 约定指数为零。确实 $Fg\le C_\delta(v^\top g)v$，$v^\top g\le\sqrt{\ell}$。两根正窗 $Y_{Fg}^a/\sqrt\ell$ 和 $Y_g^a/\sqrt\ell$ 的方差至多一，首根四阶亏损四次根为 $O_\delta(\eta)$，见[正窗单调性](../summable/average.md#两对变量的正性)。所需实参数至多为 $\sqrt{k/\lambda}\le C_\lambda\eta^{-4/3+\zeta}$，由[有号大场 (1)](arctan.md#有号实场)得 (6)，门槛可依赖 $\delta,\lambda,\zeta$。也可对 $\lceil k\rceil$ 作同一估计。

给定第二层的全部自旋及 FK 边，把大簇按符号分成两份，分别应用 (5)、(6)。每份 $|\langle X,Dw\rangle|$ 超过 $\varepsilon>0$ 的条件概率至多为
$$
       2\exp\big(k[1-\varepsilon/\sqrt{b(w)}]\big).
$$
因此固定 $L_0$，取 $\delta,\lambda$ 充分小，便可使此概率至多 $e^{-L_0 k}$。

小簇同时控制。对 $g=W z,\ z\ge0$，由逐项核界有 $b(g)\le z^\top\Gamma z$。(6) 取双号并读 $\cosh$ 的 $2m$ 次项，$m=\lceil k\rceil$，给出
$$
        \mathbb E_{\mathbb P} (Y^a_{Dg})^{2m}
               \le (2m)!\left(C z^\top\Gamma z/m\right)^m .
$$
应用[非负极化和有序槽求和 (4)](../harmonic/aggregate.md#从正组合恢复全部平方)，由 (4) 得
$$
   \left\|\sum_{a_C<s}\langle Y^a,Dw_C\rangle^2\right\|_{L^m(\mathbb P)}
          \lesssim \operatorname{tr}\Gamma+m\|\Gamma\|_{\rm op}
          \lesssim s^{c_1}+\delta^{c_1}+\lambda .
$$
此处只给了第二层的去符号资料及内部开边。按同样次序选参数，除至多 $e^{-L_0 k}$ 的概率外，该平方和小于任给固定 $\sigma>0$。此时再取小簇的公平符号，$\sum_{a_C<s}\sigma_C\langle X,Dw_C\rangle$ 绝对值超过 $\varepsilon$ 的概率至多 $2e^{-\varepsilon^2 k/(2\sigma)}$。先按 $b,N$ 选 $\varepsilon$，再按 $L,N$ 选 $L_0$ 与 $\sigma$，逐轴合并即得 (2)。

## 有限个低模式

固定 $0\le r<1$，更一般地考察 $r|U|+|B|$。取 $F$ 内的任意固定范数上界的两列空间向量场 $u,u'$，每份逐点模都被 $C_\delta v_i$ 支配。用[原场谱隙式 (4)](../continuation/response/ising.md#保留任一分量的空间谱隙)在两层各自的 $\sqrt k u,\sqrt k u'$，合计得
$$
 \begin{split}
       \frac2k\log\mathbb E e^{\sqrt k(\langle Y,u\rangle+\langle Y',u'\rangle)}
       &\le |v^\top u|^2+\theta\|Pu\|^2+
                 |v^\top u'|^2+\theta\|Pu'\|^2+O_\delta(k\eta^4),
 \end{split}
$$
$\theta=1-\gamma/N<1$，$\gamma$ 为单层谱隙的统一正下界。误差一致趋零。记 $\theta_*=\max(r,\theta)<1$，给定 $b>0$ 很小。在 (2) 的例外之外，若 $r|U|+|B|>k$，必有
$$
       r (|M|^2+|M'|^2)+\|FPY\|^2+\|FPY'\|^2>2(1-b)k .
$$
对左边对应的拼接向量取有限的球面 $\epsilon$ 网。每个单位方向的对数矩母函数在任意有界倍数 $t\sqrt k$ 处至多为 $k(t^2\theta_*/2+o_\delta(1))$。在网中至少有一个方向取值超过 $(1-\epsilon)\sqrt{2(1-b)k}$，优化 $t$ 后得到每个方向的指数率至少为 $(1-\epsilon)^2(1-b)/\theta_* -o_\delta(1)$。
先固定 $b,\epsilon$ 使该数有严格大于一的下界，再对 $L>2$ 使用 (2)。网点数与 $R,k$ 无关。由此 (1) 在左边换成 $r|U|+|B|$ 后仍成立，常数可依赖 $r$。

## 用全耦合处理余尾

对每个 $r<1$ 非负和每个固定 $m\ge0$ 有
$$
    \boxed{\qquad
          (1+|B|+|U|)^m\,e^{|B|+r|U|}
       \quad\text{在 }\mathbb P\otimes\mathbb P\text{ 下一致可积}.
          \qquad}                                                   \tag{7}
$$
还可在 $|B|$ 的指数中给系数加 $c_r\tau$，$c_r>0$ 充分小。由[完整压力](../harmonic/terminal.md)和[主模图的余重叠](report.md#未缩放的余重叠)，$\mathbb Q_1$ 下 $B$ 紧，$\eta^N Z(1)$ 有正的有限极限。故[小例外推指数矩](../largefield/level.md#小的例外概率给全图的指数矩)的证明适用于 $q=1$，在层间作用 $e^{U+B}$ 的 $\mathbb Q_1$ 下，
$$
      \mathbb E_{\mathbb Q_1} e^{c\tau(|B|+|U|)}\le C .
$$
确实在 $B$ 有统一上界的一份任意高概率事件上，$\mathbb Q_1$ 对 $\mathbb Q_0$ 有统一的密度上界，该证明使用的就是这点。另由[共同报告的差模式](../largefield/pin.md#对主磁窗施加负平方势)，
$$
        \mathbb E_{\mathbb Q_1}e^{a |M-M'|^2}\le C_a\qquad(a<1/2).
$$
这两式都是在未放大 $B$ 的实际两层零场铁磁图上使用。

在 $|B|+r|U|\le H_R$ 上用前节的尾界，必要时把 $r$ 稍增并用增大以后的变量作截断。对余尾，由第二层整体反号对称性只须看 $B\ge0$。转入 $\mathbb Q_1$ 后多出 $Z(1)$ 及指数 $r|U|-U$，而
$$
           r|U|-U\le(1+r)|M-M'|^2/4 .
$$
右边系数严格小于 $1/2$。故先按 Hölder 留出相应的微小余量，再由第一个指数矩，余尾积分至多为 $C_{r,m}\eta^{-N}\tau^{-m}e^{-c'_r\tau H_R}$，可同时取所述 $c_r>0$。因 $\zeta<1/3$，此上界趋零。这证明 (7)。

特别地，固定实数 $|z|<1$、$|q|\le1$，现在有
$$
         \mathbb E e^{zU+qB}
                \longrightarrow (1-z^2)^{-N/2}
                     \prod_{j\ge2}(1-q^2\ell_j^2)^{-N/2},
                                                                    \tag{8}
$$
还可对 $z,q$ 求任意固定阶混合导数。由[单层中心重叠 (3)](../largefield/pressure.md#初始强场的重叠)在零场的联合收敛，$U$ 的极限是两组第一模高斯向量的内积，$B$ 在其余模式，二者极限独立。用 (7) 即可过极限。这里允许原图的反号空间耦合，不要求加权图保持铁磁。边界 $|z|=1$ 不在 (7)–(8) 的范围中。
