# 用质量谱的离散程度控制全部二荷余核

**研究推导，待复核。** 固定有限 $N\ge3$，取[微小近场](probe.md)的三维最近邻零场球面模型、偶周期磁化率端点 $\beta_*$、W 和可积二荷纪录，在同一条共同子列上工作。先取偶周期热力学极限。另设单色磁核的 Yukawa 测度有有限总质量
$$
            G(x)=\int\frac{e^{-q|x|}}{|x|}\,d\nu(q),\qquad
                    A=\int d\nu(q)<\infty.
$$
记 $K$ 为极限二荷核，$K_0=K-2\alpha^2G^2$ 为[独立余张量](../frequency/residual.md#等式)的协方差核单位。无需假定 $b_R/g_R$ 有正下界。

## 结论

定义
$$
 \begin{aligned}
    J(r)&=A\int\frac{e^{-2qr}}{r^2}\,d\nu(q),\\
    \Delta(r)&=J(r)-G(r)^2
       =\frac1{2r^2}\iint(e^{-qr}-e^{-pr})^2\,d\nu(q)d\nu(p) .
 \end{aligned}
$$
对于 $0<r\le1$，
$$
 \boxed{\quad
      K_0(r e_1)\le C\Delta(r)
                   \log\left(2+\frac1{r^2\Delta(r)}\right).
           \quad}                                                   \tag{1}
$$
右边按连续性在 $\Delta=0$ 时取零。常数允许依赖 $N,A$。因此若
$$
                          \int q\,d\nu(q)<\infty ,
$$
则
$$
      \boxed{\qquad K_0=0,\quad E=0,\quad
                    \alpha=1/\sqrt2,\quad K=G^2 .\qquad}            \tag{2}
$$
这允许多质量谱和非零单质量。更一般地，(1) 的右侧沿某列 $r\downarrow0$ 是 $o(1/r)$ 即足够。

## 细柱与真预测

取[薄柱](energy.md#结论) $B_z$ 的内部，边长 $\delta,\delta,\ell=\sqrt\delta$，$a=\log(\ell/\delta)$。用归一密度 $v_z=\mathbf1_{B_z}/(\ell\delta^2)$，记
$$
      S_\delta=2Aa/\ell,\qquad
      t_z(L)=L(v_z)/(\alpha S_\delta),\qquad
      T_{\delta,P}(L,x)=\int v_z(x)P(t_z(L))\,dz .
$$
沿用[连续无色圈表](../coloring/limit.md) $\{L_\gamma\}$，
$\theta=N/2$，以及[分层小盒的标记](screen.md#软命中的常数)
$$
     d\lambda_*=\mathbb E\sum_\gamma
        \delta_{L_\gamma}(dL)L_\gamma(K_*)\mathbf1_{K_*}(x)L_\gamma(dx)
$$
对每个紧盒 $K_*$ 取有限测度。用 $P_j(t)=(j^{-1}+t)^{-1}$，沿一条共同子列使 $T_{\delta,P_j}$ 在各 $L^2(\lambda_*)$ 弱收敛于 $q_j$，令
$$
       q_\infty=\lim_{j\to\infty} q_j,\qquad
       a_j=\int_0^\infty P_j(t)t e^{-t}\,dt\uparrow1,\qquad
       \mathcal A=\bigcap_{j\ge1}\{q_j=a_j\}.
$$
和引文相同，取相容版本即可。对非负连续紧支窗 $u,w$，定义
$$
      \Lambda_{u,w}(F)=\mathbb E\sum_\gamma L_\gamma(w)
                  \int u(x) F(L_\gamma,x)\,dL_\gamma(x).
$$
单圈权 $F$ 也可写作 $(L_\gamma)_F(u)=\int u F\,dL_\gamma$。

假设两窗间有固定坐标分面间隙。由[微小近场 (1)](probe.md#结论)与[逐质量能量 (1)](energy.md#结论)，再按[开根到真空表](../plateau/hit.md#从开根回到真空表)先取固定 $\delta$ 的格距极限，
$$
       \mathbb E\sum_\gamma L_\gamma(w)\mathbf1_{\{L_\gamma(B_z)>0\}}
            \le\frac{\theta\alpha}{S_\delta}
                  \int w(y)[J(|y-z|)+o(1)]\,dy ,
$$
其中 $z$ 限在 $u$ 支撑的充分小邻域，误差在 $\delta\downarrow0$ 时一致趋零。因 $tP_j(t)\le\mathbf1_{\{t>0\}}$，有
$$
       \Lambda_{u,w}(T_{\delta,P_j})
          \le\alpha S_\delta\int \sup_{B_z}u\
             \mathbb E\sum_\gamma L_\gamma(w)
                               \mathbf1_{\{L_\gamma(B_z)>0\}}\,dz .
$$
$\Lambda_{u,w}$ 关于足够大盒的 $\lambda_*$ 有有界密度。先用弱收敛，再对 $j$ 单调收敛，得
$$
             \Lambda_{u,w}(q_\infty)
                       \le\theta\alpha^2(u,w)_J .                    \tag{3}
$$
用 $(u,w)_H$ 表两窗对核 $H(x-y)$ 的积分。

## 反射下界和倒数尾

设 $w=u^\vartheta$ 为镜像。仍有
$$
  \mathbb E\sum_\gamma (L_\gamma)_{\mathbf1_{\mathcal A}}(u)
                       (L_\gamma)_{\mathbf1_{\mathcal A}}(w)
                  \ge\theta\alpha^2(u,w)_{G^2}.                     \tag{4}
$$
下面列出[反射选取 (9)](screen.md#反射选出全部权重)中需核对的条件。用 $B(r)=A/r$ 作为边积上界的径向函数，$v_0$ 为中心在零的柱密度。则
$$
 \begin{gathered}
    \sup_x (B*v_0)(x)\le (1+o(1))S_\delta,\qquad
    \|(G*v_0)/S_\delta-1\|_{L^2(v_0 dx)}\to0,\\
    \sup_{x,\lambda>0}
       \int_{\{\lambda\le B(x-y)\le2\lambda\}}
                     B(x-y)v_0(y)\,dy\le C S_\delta/a .
 \end{gathered}
$$
第一式按纵距小于 $\delta$ 与其余部分分开，分别至多为 $C A/\ell$ 和 $2Aa/\ell$。第二式用 $G/B\to1$ 于零。对纵向坐标与柱端均相距至少 $\ell/a$ 的点，双侧积分从 $\delta$ 至 $\ell/a$ 的纵距就有 $(1-o(1))S_\delta$，由横距不超过 $\sqrt2\delta$ 即可。余下的两端比例趋零。末式用半径 $r$ 的球与柱相交的概率至多为 $2r/\ell$。

因此[复制树](screen.md#复制时的树)的式 (6)–(8) 可逐项使用，把层数换成 $a$，各份 $A_m$ 换成 $S_\delta$。具体地，$G\le B$ 及 $B(d/k)=kB(d)$ 给逐图的电阻上界。最小树中一档只需付 $O(S_\delta/a)$，而一条不限制档的树边付 $O(S_\delta)$，故未连成一段的复制组仍消失。开链整段用 $G*v_0$ 的近等势性，复制出 $k$ 枚标记仍有 $k!$ 的极限系数。多项式逼近 $P_j$ 所用的一致小指数矩，由[单圈的树和 (3)](../nullcone/tree.md#一份自由窗和一个重复窗)取重复窗 $v_z$ 后按 $z$ 积分而得。于是同一反射内积更新给 (4)，因为 $P_j$ 有界连续，磁系数正是 $a_j$。这一步使用 $N\ge3$ 的非零字符分荷，未把 $K$ 当作径向核。

取 $u,w$ 均为概率窗，分别支在相距 $r$ 的两点各自的 $r/8$ 邻域，$0<r\le1$。有一致的
$$
                  \Lambda_{u,w}(\exp(c/q_1))\le C r^{-2}             \tag{5}
$$
对某个 $c>0$ 成立。为此对固定窗先取 $\delta$ 足够小。在
$\Lambda_{u,w}(T_{\delta,t^p})$ 内，对柱平移 $z$ 只须考虑柱遇到 $u$ 的支撑。用 $\sup_{B_z}u$ 提出这份权，最后按 $z$ 积分趋于一。对同圈的 $p+1$ 枚柱标记和一枚 $w$ 标记用[单圈的树和 (2)](../nullcone/tree.md#逐表的树和)。每项为一棵树再添一条接 $w$ 标记的边。先逐叶积掉不在圈上的标记，支付至多 $C S_\delta$ 每枚。圈中接 $w$ 标记的两条边合计至多 $C r^{-2}$，因为其它位置都在分离的柱内。按概率窗 $w$ 积去该点后，余下一条链，逐边再付 $C S_\delta$。共付 $p$ 份，抵消 $t_z^p$ 的分母。树与添边总数至多 $C^{p+1}p!$。因而
$$
           \limsup_{\delta\downarrow0}
                 \Lambda_{u,w}(T_{\delta,t^p})\le C^{p+1} p! r^{-2}.
$$
这里在 $\int\sup_{B_z}u\,dz\le2$、柱径充分小于 $r$ 后，上界对全部 $p$ 同时成立。由 Jensen，
$T_{\delta,P_1}^{-1}\le 1+T_{\delta,t}$，再用一次 Jensen 及指数级数。取弱极限时倒数的指数积分为凸的弱下半连续泛函，即得 (5)。

## 轴上的比较

取以上概率窗互为第一坐标镜像，两中心沿第一轴相距 $r$。在 $\mathcal A$ 上 $q_\infty=1$，由 (3) 和 (4)，
$$
       \Lambda_{u,w}(\mathbf1_\mathcal A)
                \ge\theta\alpha^2(u,w)_{G^2},\qquad
       \Lambda_{u,w}(q_1\mathbf1_{\mathcal A^c})
                \le\theta\alpha^2 (u,w)_\Delta .
$$
于是对 $M\ge1$，由 (5) 得
$$
 \begin{aligned}
  \frac N4(u,w)_{K_0}
     &=\Lambda_{u,w}(1)-\theta\alpha^2(u,w)_{G^2}\\
     &\le C (1+M)(u,w)_\Delta+C r^{-2}e^{-cM}.
 \end{aligned}
$$
首式是[无色圈二点](../coloring/limit.md#无色表与独立染色)。缩窗到两中心，利用正距连续性，再取 $M$ 是 $\log(2+1/(r^2\Delta(r)))$ 的充分大常数倍，得 (1)。若 $\Delta(r)=0$ 则送 $M\to\infty$。

若 $E$ 非零，必有某个 $d>0$ 使 $K_0(d e_1)>0$。事实上跨面 Cauchy 用轴值控制所有正距二点，且没有对角质量。由[近处反射范数控制全部远预测 (1)](../../continuity/prediction.md#结论)，
$$
        K_0(d e_1)\le C(r/d) K_0(r e_1)\qquad (0<r<d).
$$
为说明此处如何应用格点结论，取一个无迹实对称非零 $T$，以中心在原点的径向光滑概率窗读出余张量 $E_T$，支撑半径先小于 $r/8$。在格点用相同的张量窗减去磁平滑平方窗，平滑半径也小于 $r/8$，所用立方对称性保持。这个中心化局部读数的六个反射平方相等。在引用的式 (1) 中用 $\lfloor Rr/2\rfloor$ 和 $\lfloor Rd/2\rfloor$ 两个间距，先取格距极限，再去掉磁平滑及概率窗平滑，按[余张量的局部实现](../positive/mirror.md#张量余项的条件独立)及分离核连续性即得所述比较。因此只要沿某列 $r K_0(r e_1)\to0$ 就有 (2)。

最后，对 $0\le p\le q$，
$$
       \int_0^1\frac{(e^{-qr}-e^{-pr})^2}{r^2}\,dr
           \le\int_0^\infty\frac{\min(1,(q-p)r)^2}{r^2}\,dr
           =2(q-p).
$$
若 $\int q\,d\nu(q)<\infty$，则 $\int_0^1\Delta(r)\,dr<\infty$。所以必有一列 $r\downarrow0$ 使 $r\log(1/r)\Delta(r)\to0$。在这列上写 $z=r\Delta(r)$，则 $z\log(2+1/(rz))\to0$，由 (1) 得 $r K_0(r e_1)\to0$。这就证明 $E=0$，再由 $G(e_1)=K(e_1)=1$ 确定 $\alpha$。

若只知道总质量有限，(1) 仍给 $r^2K_0(r e_1)\to0$，因为 $r^2\Delta(r)\to0$。对于总质量无穷的磁核，[逐质量能量](energy.md)仍控制薄柱的真预测，但柱内的单色势不再由一份固定总质量乘牛顿势给出，以上常数尚不能闭合。
