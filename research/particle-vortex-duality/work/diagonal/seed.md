# 真实复标量的局部平移与热场正增量

**研究推导，待复核。** 采用[宏观热磁响应](macroheat.md#共同的压强差)的模型与极限。下面构造一类相对熵有限的比较律。即使实际裸二次系数 $\nu_x$ 为负，规范反项和标量反项仍各自抵消。无需已知带规范的开放路径衰减。

## 结论

$\mathbb P$ 为该页的实际基准律，含给定 $q,H,V_{\rm lat}$。另取该页同类质量轮廓 $W_{\rm lat}$，与 $V_{\rm lat}$ 只差在固定宏观紧集内，极限为 $W$。再按格上 $b=\sqrt{c/\mu}\,P B(F)$ 作实磁倾斜，$F$ 是任意实光滑紧支向量场，记变动后的律为 $\mathbb Q$。设 $\mathcal O$ 开，$U+H=0$ 几乎处处于其中，$\psi\in C_c^\infty(\mathcal O;\mathbb R)$。则存在概率 $\widetilde{\mathbb Q}$，保留 $\mathbb Q$ 的全部磁通边缘。在任何固定有限组实窗上有
$$
 \begin{aligned}
        T_L(f)&\longrightarrow \int f[z(W,U+H)+\psi^2],\\
        R_L(h)&\longrightarrow \int h\cdot\Pi F
 \end{aligned}                                                       \tag{1}
$$
依概率成立，且
$$
 \boxed{\quad
   \limsup L^{-3}\operatorname{Ent}(\widetilde{\mathbb Q}\mid\mathbb P)
       \le \lim L^{-3}\operatorname{Ent}(\mathbb Q\mid\mathbb P)
                    +\frac12\int V\psi^2 .
      \quad}                                                         \tag{2}
$$
可先选窗再选律。热窗指有界共同紧支的实格测试，宏观胞延拓在 $L^1$ 收敛。磁窗取任意光滑紧支实向量场。右边的熵极限由[共同指数 (5)](macroheat.md#热体积速度的联合指数)及其一次响应给出，写 $A=U+H$ 即
$$
  \frac12\|\Pi F\|_2^2+\int
     \left[-\tfrac12(W-V)z(W,A)-\mathcal P(W,A)+\mathcal P(V,A)\right].
                                                                    \tag{3}
$$
在 $A=0$ 的区域，$\psi$ 用来增加非负热密度，其代价与 $W$ 无关。取 $\mathcal O=\mathbb R^3$ 即包含真空和所有 $\alpha=0,\ H=0$ 的点阵。

## 恢复复标量

在[原环面模型 (1)](../lattice/maxwell.md#有限环面和方向)中恢复被吸收的站相位，写 $\phi_x$ 为复标量、$U_e^\circ$ 为原格圆周联络，保持 $X$ 不动。具体可在极坐标上各加一个独立均匀站相位，同时将键角改对应的梯度，整数跳动保留同一 $X$。有
$$
       \prod_{\partial p} U_e^\circ=e^{2\pi i X_p},\qquad
       \rho_x=|\phi_x| .
$$
给定 $X,U^\circ$ 及一个有限集外的复标量，该集内以二维 Lebesgue 为底的条件密度正比于 $e^{-S_V}$，其中只读触及内点的项，
$$
       S_V=\tfrac12\sum_{e=xy}|\phi_y-U_e^\circ\phi_x|^2
           +\sum_x\left[
                 (\mu^2 V_{\rm lat}(ax)/2-a_*g^2)|\phi_x|^2
                     +\kappa g^2|\phi_x|^4\right],\qquad
                     a_*=(8\kappa+1)G_* .
$$
此处 $a=\mu/L$。条件核连续于外部有限个变量，因四次项使有界外参上可支配。用[热力学极限的局部律](medium.md#结论)取任一恢复后的聚点即可，模长有紧性，键角紧，条件核仍成立。$\mathbb Q$ 取同一聚点按紧支质量改权和真实磁通实源改权，给定 $X,U^\circ$ 后只需更换标量作用为 $S_W$。两份律条件于 $X,U^\circ$ 都对 $\phi$ 的整体相位不变。故对只依赖 $X,U^\circ$ 的有限支撑平移 $u$，推前 $\mathbb Q_u$ 满足
$$
     \operatorname{Ent}(\mathbb Q_u\mid\mathbb P)
        =\operatorname{Ent}(\mathbb Q\mid\mathbb P)
          +E_{\mathbb Q}[S_V(\phi+u)-S_V(\phi)].                   \tag{4}
$$
确实在给定外数据的有限维条件律中换元，Jacobian 为一。两基准的密度比只读 $|\phi|,X$，故其熵为 (3) 对应的有限参数量。平移后投回这些变量只减小熵。用 $S_W$ 代 $S_V$ 也给相对 $\mathbb Q$ 的公式。

## 局部规范的代价

令 $X'=X-E_{\mathbb Q}X$。先取涨落的实势
$$
                 A'=2\pi R_{\rm b}^* G X',\qquad R_{\rm b}=*d .
$$
在无限格按每个键的行向量读，$G$ 为逐分量正 Laplace 逆。其行是 $\ell^2$，故由[任意倾斜的协方差界 (1)](spread.md#协方差和高斯性)在概率二范数定义。$R_{\rm b}A'=2\pi X'$，因为乘子 $R_{\rm b}R_{\rm b}^*G=P$，$X'$ 对所有平方可和梯度读数为零，由有限梯度稠密即得。尤其
$$
              E_{\mathbb Q}(A'_e)^2
                       \le (1+C g^{3/4})\,\tfrac23 g^2 G_* .         \tag{5}
$$
由立方对称，$R_{\rm b}^*G^2R_{\rm b}$ 的三个方向对角相同，迹的 Fourier 被积函数为 $2/\widehat{\mathcal L}$，于是每方向为 $2G_*/3$。这一系数在抵消中需要保留。

确定部分写成
$$
          E_{\mathbb Q} X = u(H)+r,\qquad
                    u(H)=v_q+B(H),\qquad \|r\|_2^2=O(c L^3).
$$
这里 $r$ 无散，界由[磁通均值 (6)–(7)](macroheat.md#热体积速度的联合指数)在改权后得到，包含 $b$ 本身。取 $D\gg1$ 固定，按格边长 $\lceil D/\mu\rceil$ 铺盒。在 $\psi$ 支撑附近，只保留无荷且满足
$$
                         \sup_{\rm 盒}|u(H)|\le\mu^2/D^2            \tag{6}
$$
的盒，检验时多留两层格步。由[常场替换 (4)–(5)](cloudline.md#在质量尺度上看局部常场)，固定 $D$ 下丢掉的宏观体积趋零，因为可把覆盖根的整盒放入根的半径 $C D/\mu$ 邻域，且 $U+H=0$ 于所用开集。另可将支撑预分为固定有限个立方，删去跨越这些立方边界的盒，也只丢趋零体积。

在每个保留盒内取实势 $A^0$ 使 $R_{\rm b} A^0=2\pi E_{\mathbb Q}X$，且
$$
             \sum_{\rm 盒}|A^0|^2\le C (D/\mu)^2
                           \sum_{\rm 盒} |u(H)+r|^2.                 \tag{7}
$$
给出选取依据。边长 $n$ 的盒内取首方向为轴，令首分量势为零。从截面 $x_1=s$ 累加首方向混合面得到另两分量的变化，平方和代价至多 $C n^2$ 乘混合面平方和。在截面上由 $23$ 面沿第二方向累加求第三分量，第二分量取零。选截面使其 $23$ 面平方和至多总和的 $C/n$，复制到全盒后代价仍至多 $C n^2$ 乘面平方和。实闭性恢复其余 $23$ 面，故 (7) 成立。于是 $e^{i(A^0+A')}$ 与 $U^\circ$ 在盒内之比是平坦圆周联络，可沿固定树取站相位消去，选法可测。

## 两份反项的抵消

在保留盒内用刚才的站相位给平移 $u$ 定向，令其在实势规范中为实数
$$
                   t_x=\sqrt\mu\,\psi(ax)\chi_x .
$$
$\chi$ 在盒的两层边带为零，离边界超过 $2\sqrt D/\mu$ 后为一，$0\le\chi\le1$，格差分至多 $C\mu/\sqrt D$。不保留的盒取零。先固定分立的宏观立方，再让 $D$ 充分缓慢地趋于无穷，使丢失总体积趋零，$D/L\to0$ 且 $D^2 c/\mu\to0$。允许各宏观立方整块换号，或仅平移部分立方。下列公式用相应立方上的 $\psi$，未选立方置零。

定向后 $u$ 的协变梯度项期望至多
$$
   \frac12\sum_{e=xy}(t_y-t_x)^2
        +\frac12\sum_{e=xy}|t_x t_y|
                              [ (A^0_e)^2+E_{\mathbb Q}(A'_e)^2].
$$
这是 $1-\cos s\le s^2/2$ 及 $E_{\mathbb Q}A'=0$。第一项为 $O_\psi(L^3(L^{-2}+D^{-1}))$。第二项中确定势按 (6)–(7) 付
$$
              C_\psi L^3(D^{-2}+D^2 c/\mu)=o(L^3).
$$
涨落势则按 (5) 及 $\sum_{e=xy}|t_xt_y|\le3\sum_x t_x^2$ 付
$$
                        g^2 G_*\sum_x t_x^2 +o(L^3).
$$
这里 $g^2\sum t_x^2/L^3\le C_\psi g^2/\mu^2$ 有界。

标量作用中对整体相位不变的平均使梯度交叉项、奇次及带两份相同相位的项均为零，四次项的期望增量为
$$
         \kappa g^2\sum_x[t_x^4+4t_x^2 E_{\mathbb Q}\rho_x^2]
                \le 8\kappa g^2 G_*\sum_x t_x^2+o(L^3).
$$
确实四次纯平移项有 $O_\psi(g^2/\mu)L^3$，第二项用[热均值 (4)–(5)](macroheat.md#物理读数)于 $\psi^2\chi^2$，其胞常值延拓收敛于相应 $\psi^2$。也可用 $\rho^2\ge0$ 直接放掉 $\chi^2$，因丢失宏观体积趋零。两份 $g^2\sum t_x^2$ 的系数之和恰为 $a_*=(8\kappa+1)G_*$，被 $S_V$ 里的负项消去。剩余 $\mu^2\sum V_{\rm lat}(ax)t_x^2/(2L^3)\to\int V\psi^2/2$。这就证明了 (2) 的上界，允许任意换号及选择部分立方。把 $V$ 换成 $W$ 得相对 $\mathbb Q$ 的同一上界。

## 用独立换号消掉交叉项

这里无需先令 $W$ 变小。用边长 $1/J$ 的宏观立方 $Q$ 覆盖支撑，$J$ 为充分大整数，所用小立方包含于 $\mathcal O$。先固定 $J$，按上一节去格距及送 $L$，最后送 $J$。以 $u_Q$ 表示限制在一份立方的上述平移。对一个非负热窗 $f$，记
$$
 \begin{aligned}
       T_Q&=T_L(f\mathbf1_Q),\\
       C_Q&=\frac{2\mu^2}{L^3}
                    \sum_x f_x\Re(\bar\phi_x u_{Q,x}),\qquad
       A_Q=\frac{\mu^2}{L^3}\sum_x f_x |u_{Q,x}|^2 .
 \end{aligned}
$$
则正负平移后的立方读数为 $T_Q^\pm=T_Q\pm C_Q+A_Q$。在以下各式中 $\limsup$ 先对给定 $J$ 取，常数与 $J,Q$ 无关。由 (4) 的熵上界和[热体积速度的指数公式](macroheat.md#热体积速度的联合指数)，任意固定 $K>0$ 有
$$
 \begin{aligned}
    \limsup L^{-3}\operatorname{Ent}
                    (\mathbb Q_{\pm u_Q}\mid\mathbb Q)&\le C|Q|,\\
    \limsup L^{-3}\log E_{\mathbb Q}
                         e^{K L^3(-T_Q)_+}&\le C_K |Q| .
 \end{aligned}                                                       \tag{8}
$$
第二式只增加质量 $2K f\mathbf1_Q$，$\mathcal O$ 内 $U+H=0$。另有 $\limsup A_Q\le C|Q|$，$T_Q$ 在概率及 $L^1$ 下趋于绝对值至多 $C|Q|$ 的常数，由小倍数的正负热倾斜得到。

由恒等式
$$
          |C_Q|\le |T_Q|+A_Q+(-T_Q^+)_++(-T_Q^-)_+
$$
及 (8) 的 $K=1$ 情形，熵不等式给 $\limsup E_{\mathbb Q}\sum_Q |C_Q|\le C$。同时
$$
           \lim_{J\to\infty}\limsup
                  \mathbb Q(\max_Q |C_Q|>\delta)=0
                                   \qquad(\delta>0).                \tag{9}
$$
确实先固定 $K$，再取 $J$ 使 $C_K |Q|<K\delta/8$ 并使 $|T_Q|+A_Q$ 的极限小于 $\delta/4$。若 $|C_Q|>\delta$，除掉 $T_Q$ 的趋零例外概率，某个 $T_Q^\pm<-\delta/2$。原 $\mathbb Q$ 下此负尾的指数率至少 $K\delta/4$。用事件熵界
$\nu(E)\log(1/\mathbb Q(E))\le\operatorname{Ent}(\nu\mid\mathbb Q)+\log2$
于两份 $\mathbb Q_{\pm u_Q}$，再对 $Q$ 求和，得到极限上界 $C/(K\delta)$。送 $K\to\infty$ 得 (9)。

故 $\sum_Q C_Q^2\le\max_Q |C_Q|\sum_Q |C_Q|$ 依概率趋零。各立方独立等概率选正负平移，则条件交叉项 $\sum_Q\varepsilon_Q C_Q$ 的方差正是该和，因而依概率趋零。正负部处理一般的有符号实窗，有限组同时成立。$\sum_Q A_Q\to\int f\psi^2$，磁通完全不变。按熵的凸性混合这些换号，最后按 $J$ 取对角列，得到 (1)–(2)。这个构造只要求给定的 $W$ 有正下界，常数随后才可依次令该下界变小。

## 在场的本性下确界为零的点集中热量

令 $A=U+H$，设 $V$ 连续，定义闭集
$$
        Z=\{y:\ \text{每个含 }y\text{ 的开球 }E\text{ 都有 }
                            \operatorname*{ess\,inf}_E |A|=0\}.
$$
对任意有限紧支正测度 $\lambda$ 支于 $Z$，(1)–(2) 中的 $\psi^2 dy$ 可换为 $d\lambda$，此时热窗取连续紧支测试的格点采样。尤其 $Z$ 可以没有内点。

为此在 (6) 取阈值 $\theta\mu^2$，$D^{-2}<\theta<2D^{-2}$，选 $\theta$ 使 $|A|=\theta$ 为零测集。对固定 $D$，由同一常场替换，保留盒指示在宏观紧集的 $L^1$ 中趋于 $\mathbf1_{E_D}$，$E_D=\{|A|<\theta\}$。在每个保留盒上把 $\chi$ 换成一份固定光滑紧支于单位立方的非负模板，二范数归一，按盒边长重标，梯度为 $O(\mu/D)$。先取任意固定光滑紧支 $\psi_D$。对格点采样，宏观极限中的正增量恰为
$$
                 d\lambda_D=\mathbf1_{E_D}\psi_D^2\,dy .           \tag{10}
$$
这是保留盒指示的 $L^1$ 收敛及模板平方的周期平均，后者对固定 $L^1$ 函数由先换连续函数即得。上述两次使用热均值的地方只需注意以下两点。

* 为计算四次项，实测的 $\psi_D^2\chi^2$ 可以振荡。在有界支撑和振幅下，$E_{\mathbb Q}T_L(f)$ 一致有界，常数可依赖 $D,\psi_D$。事实上在[实源分解 (2)](macroheat.md#共同的压强差)用正负小倍数，真空热项的短长时长及中间时长上界只用振幅和支撑，[行列式的两端控制](cloudline.md#全步长的根点和)同样只用热源振幅。加入 $b$ 时的余量仍由[均值和曲率 (7)](macroheat.md#热体积速度的联合指数)一致控制。由凸性得到所需界。此界在四次系数项中多乘 $O(g^2/\mu)=o(1)$，故 (5) 的抵消不受影响。
* 固定 $D$ 后令 $J\to\infty$ 的换号证明中，把 (8) 及其后的 $|Q|$ 换成 $\int_Q(1+\sqrt{|A|})$，常数可依赖 $D,\psi_D$。由[热响应 (3)](macroheat.md#物理读数)，大正剂量有此上界。所用立方在同一紧集，总和有界，最大值趋零，仍能用先固定 $K$ 再送 $J$ 的论证。

对 (2) 的额外误差可得与 $\psi_D$ 无关的上界
$$
                       C D^{-2}\lambda_D(\mathbb R^3).
$$
确实在每个保留盒中，模板梯度平方和按归一体积至多 $C D^{-2}$ 乘盒内 $\psi_D^2$ 的上确界，确定规范势 (7) 中来自 $u(H)$ 的项同样付 $C D^2\theta^2\le C' D^{-2}$ 乘此上确界。先固定 $D$ 送 $L$，这些带盒体积的上确界之和趋于 (10) 的总量，$\psi_D$ 本身的梯度项和含 $r$ 的项趋零。$V_{\rm lat}$ 的质量项按模板平方平均给 $\int V\,d\lambda_D/2$。

最后让 $\lambda_D$ 弱趋于 $\lambda$ 且支撑在固定紧集内。可先将 $\lambda$ 分配到一组直径趋零的有限小块，在每块内选其支撑点，使用该点的小球。每一小球与 $E_D$ 相交有正体积，所以能在球内取光滑函数使平方在 $E_D$ 的积分等于指定质量。同一有限组的不同点可取不交球，再把函数相加。$V$ 连续使附加质量代价趋于 $\int V\,d\lambda/2$。按 $D$ 取对角列即得推广。
