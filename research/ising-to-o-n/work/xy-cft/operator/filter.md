# 一枚能检测漂移且在小球上任意阶消失的真场测试

**伸缩不动磁聚点上的推导，待复核。** 接[单份整球原函数](cap.md)、[单腿修正](replacement.md)、[弱矩预测](../multiplication/weak.md)和[逐层物理响应](../multiplication/null.md)。可把原函数的局部表示条件放宽到任意固定多项式矩，且每一局部读数的支撑只需小于球面的一个负幂尺度。用有限个测试倍率清除径向谱上的固定带及所有相应的单腿接触。对零指数只作一次差，因而仍能读出线性漂移。

## 结论

令 $s=N^{-b}$，$b$ 是充分大的固定数。原表格距在球面上为 $s$，$B_s$ 取[原函数的记号](cap.md#记号与结论)。固定 $0<\delta<1$。在下文 $b$ 的下限只需依赖 $\delta$ 及原表的矩指数。对任意预定 $A<\infty$、$1<q<\infty$，可取有限个真场测试 $T_s$，使各固定有限阶矩一致有界，且
$$
 \boxed{\begin{aligned}
   \sup_{\substack{D\text{ 圆球}\\\operatorname{rad}(D)\le s^\delta}}
           \|E[T_s\mid\Phi\text{ 在 }D]\|_q&\le C s^A,\\
             E[T_s B_s]&=\frac{\log 2}{3}
                             I_{j_3^B H}(F)+o(1).
 \end{aligned}}                                                      \tag{1}
$$
每份 $T_s$ 对应一份固定的互离窗多项式 $F$，这些 $I_{(\cdot)}(F)$ 在所测维三层上联合单射。第一式中也可对任意不大于这些球的子记录作条件平均。

特别是只要沿所选一条无界列有
$$
       B_s=b_s+\sum_i H_i+o_{L^p}(1),\qquad
           \sum_i\|H_i\|_p\le s^{-C},\qquad
               \operatorname{diam}(\operatorname{supp} H_i)\le s^\delta
                                                                    \tag{2}
$$
于某个 $p>1$ 和固定 $C$，就得 $j_3^B H=0$。取 $q=p/(p-1)$、$A>C$ 即可，$b_s$ 为常数，测试居中。允许把和式换成积分。固定 $b$ 足够大以后，这里不要求 $C$ 与 $b$ 无关。下面先证明一个欧氏小球配对的恒等式。

## 从半径一到二

令 $F$ 为有限个实磁窗词的线性组合，每个单项内部各腿正离。近似所需的任意大整数 $M$ 已定，取[单腿消去 (3)](replacement.md#加入检测的条件)到 $M$ 阶，以及 $j_{\le D_0}F=0$，$D_0$ 可任取充分大。仍要求三以下的积分响应和 $N(F)$ 为零。写 $U$ 为保测作用，$\tau$ 为平移，$D_\sigma$ 为长度倍率 $\sigma$ 的伸缩。对单位球内 $L^p$ 变量 $Y$、多重指标 $\beta$，令 $n=|\beta|\le M$，
$$
          H_\beta(\sigma;Y)=\int_{\mathbb R^3}
             x^\beta E[(U_{D_\sigma}Y)(U_{\tau_x}F)]\,dx .
$$
$0<\sigma\le1$。若 $D_0>M+5$，则远处按[高带预测 (2)](../multiplication/weak.md#固定带以上的预测)有 $C_F(1+|x|)^{-D_0}\|Y\|_p$（未乘 $x^\beta$），近处直接用 Hölder，故 $|H_\beta|\le C_{F,p,M}\|Y\|_p$。

设 $T Y$ 是将 $Y$ 预测到半径二的球芽，再以倍率 $1/2$ 搬到单位球芽。允许 $Y$ 本身只读单位球芽，故 $T^kY$ 有定义。其第一次作用以后就是[真球芽半群](../oddgain/fixed.md#有限带在真球上的矩)在时间 $\log 2$ 的迭代。取一个非谱点 $J>M+4$。则当 $\sigma$ 充分小时，有
$$
       H_\beta(\sigma;Y)-H_\beta(2\sigma;T Y)
           =\sum_{\substack{d<J\\ d\ne3+n}}
                  \sigma^d C_{\beta,d}(Y)
                              +O(\sigma^J\|Y\|_p),                   \tag{3}
$$
和式取有限个 $d=3-\Delta+\mu+k$，$\mu$ 为内部半周奇能量，$k$ 为非负整数。$C_{\beta,d}$ 是有界线性泛函。

确实令 $Z=Y-U_{D_2}T Y$。若测试中只读半径 $2\sigma$ 外的场，则配 $U_{D_\sigma} Z$ 严格为零。窗口的零体积边界按二点估计略去。对于充分小的 $\sigma$，每项至多一腿碰到这只球。若该腿是 $\Phi^a(f)$，其它腿的积为 $G$，只须把 $f(y-x)$ 限在 $|y|<2\sigma$，其余腿距零点有固定下界。令 $y=\sigma u$，在 $-x$ 展开。每项给
$$
      \sigma^{3-\Delta+|\alpha|}
      \frac{\partial^\alpha f(-x)}{\alpha!}
                 E[(U_{D_\sigma} Y_{\alpha,a})(U_{\tau_x}G)],
      \qquad
           Y_{\alpha,a}=Z\Phi^a(u^\alpha\mathbf1_{\{|u|<2\}}).
$$
只测偶 $F$，故 $Y$ 可先取半周偶部。于是 $Y_{\alpha,a}$ 在半周奇部。对某个 $1<p_1<p$，它的 $p_1$ 阶矩范数至多 $C_\alpha\|Y\|_p$。用球上有界磁窗的二点和 Wick，将位置 Taylor 式的余项也按同一方法付费。只须在依赖 $F$ 的固定紧集积分，取到大于 $J$ 的阶数即可。将 $Y_{\alpha,a}$ 预测至半径四的球芽，对其作径向谱截断。每份有限带的能量 $\mu$ 项在上式给
$$
          \sigma^\mu
                 \langle e_{\alpha,a,\mu}(0)\, U_{\tau_x}G\rangle ,
$$
这里 $e_{\alpha,a,\mu}$ 是 $Y_{\alpha,a}$ 在该层的点态系数，已吸收固定半径的倍率。这份态只依赖 $Y,\alpha,a,\mu$，与所测哪一条腿无关。未取的余项按 $p_1$ 阶弱矩预测到固定半径再同 $G$ 配对，即得 (3) 的余项。此处点态只配固定分离的磁窗词，不须在场支撑相交时指定乘积。

剩下解释为何 (3) 中恰少了 $d=3+n$。换 $z=-x$，利用平移不变，此项只含下列各腿之和，
$$
       \sum_{\rm 腿}
          \int (-z)^\beta \partial^\alpha f(z)
                        \langle e_{\alpha,a,\mu}(z)\, G\rangle dz,
                  \qquad \mu=\Delta+n-|\alpha| .
$$
$\mu\ge\Delta$。将导数分部到位置多项式和点态上。若有 $l$ 枚导数到点态，能量为 $\mu+l$，剩余位置多项式的次数为 $m=n-|\alpha|+l$，恰有 $\mu+l=\Delta+m$。这是[单腿修正 (3)](replacement.md#加入检测的条件)的情形，逐项为零，证明 (3)。特别需要同时保留所有颜色和径向态的线性测试。

## 同一个伸缩多项式

记 $S h(\sigma)=h(2\sigma)$。有一个实多项式 $Q$，$Q(1)=1$，使对 $n=|\beta|\le M$，令 $V_n=2^{-3-n}S$，都有
$$
 \begin{aligned}
    |Q(V_n)H_\beta(\sigma;Y)|&\le C\sigma^{3+n}\|Y\|_p,\\
     |(V_n-1)Q(V_n)H_\beta(\sigma;Y)|
                             &\le C\sigma^{J-1}\|Y\|_p .             \tag{4}
 \end{aligned}
$$
取 $Q$ 的根为各个 $2^{d-3-n}$ 以及 $2^{\lambda-3-n}$，其中 $d$ 遍历 (3)，$\lambda<J$ 遍历全部径向能量，根一除去，余根各取二重即可。最后用常数使 $Q(1)=1$。

为证，先只对某个 $\beta$ 取一次 (3) 的每个非一根，记作用过这批因子的 $H_\beta$ 为 $H'$。则
$$
        H'(\sigma;Y)=H'(2\sigma;TY)+O(\sigma^J\|Y\|_p).
$$
在单位球芽上的 $\lambda$ 本征向量，$T$ 的乘数为 $2^{-\lambda}$。若 $\lambda\ne3+n$，再用一次相应因子即得 $O(\sigma^J\|Y\|_p)$。若 $\lambda=3+n$，从小到大迭代至某个充分小的固定区间，几何和给 $O(\sigma^{3+n}\|Y\|_p)$，另施 $V_n-1$ 后仍为 $O(\sigma^J\|Y\|_p)$。

一般 $Y$ 在单位球芽的条件平均取到 $\lambda<J$，这批有限项由[有限带的任意固定矩](../multiplication/weak.md#固定带以上的预测)上盖。扣掉它们后的 $Y'$ 满足
$\|T^kY'\|_p\le C 2^{-Jk}\|Y\|_p$，$k\ge0$，同一上盖在 $k=0$ 时也成立。此时上述迭代给 $C\sigma^J(1+|\log\sigma|)\|Y\|_p$。其余有限个多项式因子不改变所需幂，故得 (4)。不要求有一项关于 $\sigma$ 连续变化的渐近系数，也不必排除二倍伸缩下的周期系数。

## 平面图上的中心平均

取 $0<\rho<1$，写 $D_\rho$ 为北图中的伸缩，$h$ 为固定光滑紧支函数。记
$$
     T^h(\rho)=\int h(a) U_{\tau_a D_\rho}F\,da,
               \qquad (V T^h)(\rho)=T^h(\rho/2).
$$
若真读数 $G$ 支在平图中心 $y$、半径 $r$ 的球，$y$ 在固定紧集，取 $Y=U_{(\tau_yD_r)^{-1}}G$，$\sigma=r/\rho\ll1$。换 $a=y+\rho x$，对 $h$ 展开到 $M$ 次，得
$$
 E[G T^h(\rho)]=
       \sum_{|\beta|\le M}\rho^{3+n}
          \frac{\partial^\beta h(y)}{\beta!}H_\beta(\sigma;Y)
                                       +O(\rho^{4+M}\|G\|_p).
                                                                    \tag{5}
$$
Taylor 余项以 $|x|^{M+1}$ 计，在远处用 $F$ 的高带即可积分。$V$ 作用在每个主项时，恰为对 $H_\beta$ 施 $V_n$。

因此令 $\mathcal T^h=(V-1)Q(V)T^h$，则
$$
     |E[G\mathcal T^h(\rho)]|
          \le C\|G\|_p\big(\rho^{4+M}
                              +\rho^3 (r/\rho)^{J-1}\big).
                                                                    \tag{6}
$$
若用 $Q(V)T^h$ 而不作最后一差，则 $n\ge1$ 的所有主项合计至多 $C r^4\|G\|_p$，由 (4) 第一行。$h$ 可带参数，只需支撑和至 $M+1$ 阶导数有共同上界。

现在固定 $\rho=s^{\delta/2}$。取非负 $h$，$\int h=1$，支在北图一只固定小球内。取
$$
                         T_s=\mathcal T^h(\rho).
$$
在固定倍的较大紧集内的圆球用 (6)，$r=C s^\delta$。在其余圆球与测试有固定正隙时，读数先用[高带预测](../multiplication/weak.md#固定带以上的预测)，费用至多 $C\rho^{D_0}$。取 $M,J,D_0$ 依次足够大，即得 (1) 的第一式。亦可预先使
$$
                \rho^{4+M}+\rho^{D_0}\le s^5 .
$$
已用到的测试存在性见[有限阶单腿修正](replacement.md#加入检测的条件)。$T_s$ 的各固定阶矩上盖直接由保测、磁窗矩及有限和得到。

## 仍能读出漂移

令 $D^a=D-P_a$ 为以 $a$ 为心的平直伸缩速度，$P_a=\sum a_i P_i$。由[整球原函数沿路的等式](../screening/sweep.md#结论)，
$$
 \begin{aligned}
  E[B_s T_s]
    &=\int_0^{\log 2} (Q(V)W_s)(e^{-t}\rho)\,dt+O(e^{-cN}),\\
  W_s(\rho)&=\int h(a)E[(U_{\tau_aD_\rho} F)\Theta_s(D^a)]\,da .
 \end{aligned}                                                       \tag{7}
$$
确实伸缩 $e^t$ 的逆作用在测试上将 $\rho$ 换为 $e^{-t}\rho$，取整段路再作 $Q(V)$ 的有限线性组合。此处 $s$ 不随 $V$ 改动。

采用[除去三项速度后的公式 (4)](cap.md#运动速度除去三个球面方向)，记球面中心为 $x$，被积的局部读数为
$$
             G_{x,O}(X)=U_{xD_sO}\,W_s(x,O;X).
$$
等号右边为所引页的三参数记号。对固定单位速度，其 $p$ 阶范数至多 $C N^{C_0}$，$C_0$ 与 $b,M,J,D_0$ 无关，$p>1$ 必要时另取小些。离 $h$ 支撑有固定余隙的球面中心仍付 $C N^{C_0}\rho^{D_0}$。近区写 $x=q_y$，$y$ 在固定紧集。用 (5) 时分成 $D$ 及三枚 $P_i$，权分别为 $h(a)$ 与 $-a_i h(a)$，支撑半径 $r=C_1 N s$。所有 $n\ge1$ 的主项和 Taylor 余项经 $Q(V)$ 后的总贡献，含远区及 $s^{-3}$，至多
$$
          C N^{C_0} s^{-3}
                       \big((C_1Ns)^4+\rho^{4+M}+\rho^{D_0}\big)
                                  =o(1)
$$
于 $b$ 充分大时成立。

$n=0$ 时把四个权都取在 $a=y$，只剩 $h(y)G_{x,O}(D^y)$。令
$$
   \omega(y)=(1+|y|^2/4)^{-1},\qquad s_y=s/\omega(y),\qquad
                  Z_4=\omega_w(D,P_1,P_2,P_3).
$$
均匀于近区有某个正转动 $K_y$，使
$$
      G_{x,O}(D^y)=U_{\tau_y D_{s_y}K_y O}Z_4
                                        +O_{L^p}(C N^{C_2}s).
                                                                    \tag{8}
$$
确实 $x=q_y$ 的左乘将原点送至 $y$，原点处长度倍率为 $\omega(y)^{-1}$，故在局部图恰为平移、该倍率、转动 $K_y$ 及固定原点的特殊共形依次相乘。最后一项的参数在紧集内有界，从右对 $D_s$ 共轭后为 $O(s)$，于是只须[局部模板的一阶运动界 (3)](../rayleigh/group.md#表和检测)。第一枚速度 $D^y$ 在中心处为零，一阶矩阵为恒等，拉回即为 $D$ 加参数 $O(s)$ 的特殊共形。其余三枚速度的主项是按 $O^{-1}$ 旋转的三枚平移，取向不变。两边均读半径 $C_1Ns$ 内，扩大 $C_1$ 即可。于 (5) 的 $n=0$ 项使用 (4) 第一式，(8) 的误差在施 $Q(V)$ 后仅付
$C s^{-3} (C_1Ns)^3 N^{C_2}s=o(1)$。

现将 (8) 主项代回 $n=0$。暂不施 $Q(V)$，可对有限个倍率逐个计算。先把原来 $a$ 的积分换成 $a=y+\rho x'$；这一项的 $h$ 已取 $h(y)$。将 $y$ 处的平移和伸缩移到另一侧，令 $v=-\rho x'/s_y$，则在 $y$ 上积分以前，已在 $O$ 上平均后的结果为
$$
   h(y)s_y^3\int_{\mathbb R^3}\!\int_{SO(3)}
                E[F U_{\tau_{\sigma_y v}D_{\sigma_y}O}Z_4]\,dO\,dv ,
                    \qquad \sigma_y=s_y/\rho .
$$
用[整球检测的欧氏公式 (4)](../rayleigh/group.md#表和检测)，双积分为 $I_{j_3^B Z_4}(F)+O_F(N^{C_3}\sigma_y^\gamma)$。这里只要预先取高于九的固定带，$\gamma>0$ 与 $C_3$ 可沿用该处由弱矩传播、固定低谱隙及原表上盖给出的数。后面再要求更多的测试消去不改变它们。若 $b$ 充分大，$\sigma_y\le C s^{1-\delta/2}$ 给 $o(1)$，有限多个换倍率也保持。主项对 $\rho$ 不变，故 $Q(1)=1$ 正好保持。由于 $dx=\omega(y)^3dy$，有 $s^{-3}s_y^3dx=dy$。再用 $\int h=1$ 及[四次读数 (2)](../rayleigh/group.md#表和检测)，代回 (7) 即证 (1)。

因此[逐格给定后剩下的互离球读数](../guard/reveal.md#量词)必须保留 (1) 的全部主项。例如 $w=Ns$ 时，其余局部项的半径为 $s$ 乘 $N$ 的固定幂，总矩也是多项式。取 $b$ 足够大可用 (1) 逐项抹去。本文没有把整网投影拆成满足 (2) 的局部读数。
