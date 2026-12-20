# 荷二整盒四阶矩、慢变化与白噪声

在三维零场最近邻铁磁 XY 中先取全空间自由极限。写
$$
 z_x=e^{i\theta_x},\quad q_x=\Re z_x^2,\qquad
 G(x)=\langle z_x\bar z_0\rangle,\quad K(x)=\langle z_x^2\bar z_0^2\rangle,\quad
 g(t)=G(te_1),\quad k(t)=K(te_1),
$$
$$
 Q_R=[-R,R]^3\cap\mathbb Z^3,\qquad X_R=\sum_{Q_R}G,\qquad Y_R=\sum_{Q_R}K .
$$
本页给出三个结论。

1. 对任意固定 $\beta>0$，整盒荷二平均有无对数的四阶矩上界。证明只用两个远盒的乘积二阶矩。
2. 在 $\beta_\chi$，若[平坦磁谱](projectionlimit.md)中的 $S(2R)/S(R)\to1$ 沿全部二进半径成立，则 $Y_{\lfloor tR\rfloor}/Y_R\to1$ 对每个固定 $t>0$ 成立。此前只知 $Y_R=R^{o(1)}$ 及 $Y_R/\log R\to\infty$。
3. 只要 $Y$ 慢变化，任一固定实分量的荷二场按自然方差归一后就趋于白噪声。在临界自由态，结合全阶矩界可得两个分量联合收敛到复白噪声。在上述临界全列平坦分支，复白噪声与磁场极限独立。收敛均指任意有限组测试的联合分布。

## 整盒四阶矩

对 $|h_x|\le1$ 有绝对常数 $C$ 使
$$
 \boxed{\displaystyle
 \left\langle\left|\sum_{x\in Q_R}h_x z_x^2\right|^4\right\rangle
 \le C (|Q_R|Y_R)^2 .}                                               \tag{1}
$$
设 $Z_D=\sum_{x\in D} z_x^2$，$F_R=\langle |Z_{Q_R}|^4\rangle$。因所有 Fourier 矩非负，只需估计 $F_R$。若两个直径至多 $l$ 的小盒 $D,E$ 在一张整数坐标面的两侧，各自离该面至少 $2l$，则
$$
 \langle|Z_D Z_E|^2\rangle \le C |D||E|Y_l^2 .                       \tag{2}
$$
事实上[逐腿反射 (3)](pointmirror.md)给出逐对的 $C k(\lfloor r/8\rfloor)k(\lfloor s/8\rfloor)$ 上界，$r,s$ 分别为盒内两点的最大范数距离。而 $\sum_{|u|_\infty\le l} k(\lfloor |u|_\infty/8\rfloor)\le C Y_l$，由 $K(v)\ge k(|v|_1)$ 及各一范数壳点数与半径平方可比得到。允许小盒为不完整格点块，可在包围盒中应用逐点界。

固定充分大的整数 $m$。对 $R\ge2m$，取 $l=\lfloor R/m\rfloor$，按各坐标每 $l$ 点一段将 $Q_R$ 分成至多 $C m^3$ 个小盒，末段可短些。展开 $F_R$。若四个点的直径小于 $10l$，则按第一个点所在小盒分类，每类的和至多 $F_{12l}$，因为四点都在一个半径 $12l$ 的平移盒中且各项非负。否则指定相距至少 $10l$ 的一对及它们所在的小盒 $D,E$。这两盒在某个坐标上隔得足够远，满足 (2)。允许其余两个点任取于 $Q_R$，所求和只增大。此时无论指定的两腿同号或异号，合并求和后作 Cauchy–Schwarz 都至多得
$$
 \langle|Z_D Z_E|^2\rangle^{1/2}\sqrt{F_R}\le C l^3 Y_R\sqrt{F_R}.
$$
因此
$$
 F_R\le C m^3 F_{12l}+C_m R^3Y_R\sqrt{F_R}.
$$
令 $D_R=F_R/(R^3 Y_R)^2$，用 $12l<R$ 和 $Y_{12l}\le Y_R$ 得
$D_R\le C' m^{-3}D_{12l}+C_m\sqrt{D_R}$。取 $m$ 使第一项系数小于 $1/4$，归纳即得 (1)。起始半径用 $Y_R\ge1$ 和单点模为一，故常数不依赖温度。这个证明只在取极限后的整格上使用反射。

## 全列平坦时的慢变化

以下取临界全列平坦分支。证明
$$
 \boxed{\displaystyle
 \frac{R^3 k(R)}{Y_R}\longrightarrow0,\qquad
 \frac{Y_{\lfloor tR\rfloor}}{Y_R}\longrightarrow1\quad (t>0).}         \tag{3}
$$
由 $K(v)\le k(|v|_\infty)$，只需证第一式在二进半径成立，再对固定倍数的环带求和并用单调性即可。

写 $w_i=2^{3i}k(2^i)$。反设有 $c>0$ 和无穷列 $i$ 满足 $w_i\ge cY_{2^i}$。由[平坦磁谱 (4)](projectionlimit.md)及[半空间预测的尺度选取](interfaceprediction.md)，$Y_L/\log(2+L)\to\infty$，$Y_L=L^{o(1)}$。取 $j\ge i$ 最大化 $2^{-(j-i)/4}w_j$，最大值能取到是因为 $w_j\le C Y_{2^j}$。于是 $w_j\to\infty$，且
$$
 w_h\le 2^{(h-j)/4}w_j\quad(h\ge i),\qquad
 w_h\le C c^{-1} w_j\quad(h<i).
$$
由 $Y_{2^j}\le Y_{2^i}+C\sum_{h=i}^{j-1} w_h$ 得 $Y_{2^j}\le C_c w_j$。

对 $R=2^j$ 可用[振幅预测 (1)](shellprobe.md)。说明选尺常数的区别。该证明只需 $w_h\le C_c 2^{|h-j|/4}w_j$。由反射对数凸性有 $k(2R)\asymp_c k(R)$，向内取整的 $k(r)$ 上界仍为 $C_c k(2R)(R/r)^{13/4}$，而[平坦磁谱](projectionlimit.md)中的 $W_{j,2j}\asymp_c w_j$。故三点消失、预测尾部及后续结论均适用。

取 $x=Re_1$，$D=-x+Q_{\lfloor R/8\rfloor}$ 在过去半空间内，令 $B=\sum_{v\in D} q_v$。则
$$
 \mathbb E B^2\le C R^3Y_R,\qquad
 \mathbb E[B q_x]=\tfrac12\sum_{v\in D} K(x-v)
 \ge c' R^3 k(3R)\ge c'' R^3 k(R).
$$
末步由 $k(2R)^2\le k(R)k(3R)$。故给定过去全部振幅的条件均值满足
$$
 \frac{\|\mathbb E[q_x\mid q_v,\ v_1\le0]\|_2^2}{k(2R)}
 \ \ge\ \frac{(\mathbb E Bq_x)^2}{k(2R)\mathbb E B^2}
 \ \ge\ c''' \frac{w_j}{Y_{2^j}}\ge c_*>0 ,
$$
与振幅预测消失矛盾，证得 (3)。这里正常数可以依赖反设中的 $c$。

## 慢变化时的实白噪声

现在只要求 (3) 中的慢变化，不需要临界或平坦。对实连续紧支撑 $f$，记
$$
 T_R(f)=\frac{1}{\sqrt{R^3Y_R}}\sum_v f(v/R)q_v .
$$
则
$$
 \boxed{\displaystyle
 (T_R(f))_f\ \Longrightarrow\ (T(f))_f,\qquad
 \mathbb E[T(f)T(h)]=\tfrac12\int f h,\quad T\ \text{为中心高斯场}.}     \tag{4}
$$
由旋转对称，任意固定角度的实投影都适用。本节只同时测试同一投影。

由 $\mathbb E q_u q_v=K(u-v)/2$，先在 $|u-v|_\infty\le\epsilon R$ 用连续性，在 $\epsilon R<|u-v|_\infty\le C R$ 用 $Y_{\lfloor CR\rfloor}-Y_{\lfloor\epsilon R\rfloor}=o(Y_R)$，得到 (4) 的二点极限。分片连续的有界测试在有限个长方体面处的间断也允许，可由二阶矩逼近，因为每行在支撑内的和至多 $C Y_R$。因此不同小块的协方差趋于零。

给出独立化步骤。对不交点集上的实线性组合 $L,H$，记 $L_+,H_+$ 为系数取绝对值后的线性组合。由[振幅正关联](../switch/observation.md)，
$$
 |\operatorname{Cov}(e^{iL},e^{iH})|\le4\operatorname{Cov}(L_+,H_+).
$$
这里指数的协方差不取共轭。事实上 $L_+\pm\cos L,L_+\pm\sin L$ 皆递增，另一边同理，四个实协方差各受右边不带 $4$ 的量控制。将支撑所在固定立方体分成 $m^3$ 个半开小块，各块贡献记为 $L_D$。固定 $m$ 时逐块用此界，$T_R(f)$ 的特征函数与各块特征函数的乘积之差趋零。由 (1) 和二阶矩界，
$$
 \limsup_R\max_D\mathbb E L_D^2\le C_f m^{-3},\qquad
 \limsup_R\max_D\mathbb E |L_D|^4\le C_f m^{-6}.
$$
这里使用直径 $O_f(R/m)$ 的包围盒，并先固定 $m$ 取格点极限，常数可取与 $m$ 无关。各块中心化，三阶绝对矩和上极限为 $O_f(m^{-3/2})$，方差和趋于 $\tfrac12\int f^2$。故将各块特征函数展开到二阶再令 $m\to\infty$，得到 $\exp(-\int f^2/4)$。将多组测试先实线性合并即得 (4)。

## 与磁场的独立性

回到 $\beta_\chi$ 和全列平坦假设。对任意有限组测试，(4) 的同一实分量与按 $\sqrt{R^3 X_R}$ 归一的普通磁场渐近独立。先证对任意固定 $D>0$，取非负磁窗 $M=\sum_v h_v z_v$，支撑在 $Q_{\lfloor DR\rfloor}$ 且 $h_v\le C_D/\sqrt{R^3 X_R}$，有
$$
 \sum_{x\in Q_{\lfloor DR\rfloor}} \langle M^2\bar z_x^2\rangle^2=o(Y_R).
                                                                         \tag{5}
$$
取覆盖该盒的最小二进半径 $2^j\ge\max(R,DR)$。因 (3) 可选 $n=n(j)$ 使 $n-j\to\infty$ 且 $Y_{2^n}\le 2Y_{2^j}$。由[平坦磁谱 (8)](projectionlimit.md)，归一的 $Q_{2^j}$ 等权窗的左边为 $o(W_{j,n})$，而 $W_{j,n}\le C Y_{2^n}=O_D(Y_R)$。由 $X_{2^j}\le C_D X_R$ 和磁矩非负，等权窗逐点支配本窗至固定倍数，故得 (5)。

令 $L=T_R(f)$，$L_+$ 如上。任取有符号普通磁测试 $J=\sum(u_v X'_v+w_v Y'_v)$，其中 $X'_v=\Re z_v,Y'_v=\Im z_v$，两列实系数绝对值受上述 $h_v$ 控制。给定全振幅，$e^{iJ}$ 的条件均值 $D_q$ 等于两个条件余弦均值之积。取
$$
 A=\cosh\Big(\sum h_v X'_v\Big)-\cosh\Big(\sum h_v Y'_v\Big).
$$
则 $A_q\pm D_q$ 递增，其中 $A_q$ 为条件均值。确实，逐项展开有符号余弦时，每个单项式的条件均值增量由绝对权的双曲余弦对应项控制，证明同[振幅预测 (8)](shellprobe.md)。利用正关联，得
$$
 |\operatorname{Cov}(e^{iJ},e^{iL})|
 \le 2\operatorname{Cov}(A,L_+)
 \le \frac{C_{f,D}}{\sqrt{R^3Y_R}}
       \sum_{x\in Q_{\lfloor DR\rfloor}}\langle M^2\bar z_x^2\rangle
 =o(1).
$$
这里 $D$ 取得足够大以包含全部测试。第二步用[振幅预测 (9)](shellprobe.md)的抽取双荷伙伴和可和的阶乘界，因 $\langle |M|^2\rangle=O_D(1)$。末步用 (5)。递增性和正关联不等式先在有限自由盒中使用，固定 $R$ 取自由极限。这证明所述联合收敛与独立性。

## 两个分量和磁场的联合极限

下面另用[整盒高矩界 (2)](hardycharge.md)，即任意固定 $p$ 有
$\|\sum_{Q_R} h_v z_v^2\|_{2p}\le C_p\sqrt{Y_R}\|h\|_2$。在该界适用的临界自由态，若 $Y$ 慢变化，则
$$
 \mathcal Z_R(f)=\frac1{\sqrt{R^3Y_R}}\sum_v f(v/R)z_v^2
 \quad\Longrightarrow\quad
 \mathcal Z(f)=T_1(f)+i T_2(f),                                      \tag{6}
$$
其中 $T_1,T_2$ 是相互独立的 (4) 型实白噪声。临界全列平坦时，整个复白噪声与普通磁场极限独立。仅知所有实投影各自是高斯场还不能直接推出 (6)，因为不同块需要不同投影方向。

先固定有限个两两不交的有界半开立方块 $D_i$，取 $\mathcal Z_R(1_{D_i})$ 的任意联合极限，记作 $Z_i$。在全列平坦时同时保留有限组普通磁场测试，记极限向量为 $\Phi$。只证 (6) 时下文略去 $\Phi$。由 (4) 与旋转对称，对每个固定 $\alpha$，各个 $\Re(e^{i\alpha} Z_i)$ 独立，且分别为方差 $|D_i|/2$ 的中心实高斯，其中 $|D_i|$ 是体积。每个复变量 $Z_i$ 因而是圆对称复高斯。所引高矩界给出这些变量的逐阶一致可积性，普通磁窗则有复 Wick 上界，故混合矩也收敛。极限向量的每个实坐标都有高斯尾，所以有限维联合矩确定其分布。

**逐块翻号。** 对任意固定块 $D_i$，同时把 $Z_i,\bar Z_i$ 乘 $-1$ 而不改变其余变量，联合律不变。为证，取一个含 $Z_i,\bar Z_i$ 总次数为奇数的混合单项式，其他块和普通磁窗的次数任意。格点期望的绝对值由下列实矩乘一个只依赖总次数的常数控制。把每个荷二块因子都换成相应的 $\Re\mathcal Z_R(1_D)$，把每个普通磁窗或其共轭换成以测试绝对值为权的实部磁窗。事实上这些实部因子展开成 $z_v^{\pm 2}$ 或 $z_v^{\pm1}$ 时，所有系数非负，全部 Fourier 矩非负，所需的每个原始项取绝对权后都被包含，费用至多为二的总次数幂。由 (4) 及上一节的独立性，这个实矩的极限为零，因为指定实块变量的次数为奇数。得到全部所需的零矩，再用矩确定性即得逐块翻号。这里保留普通磁窗时可将其测试和绝对值测试一同抽取极限。

**小块平方和。** 为求实线性组合的特征函数，先对两个实连续紧支撑测试 $f,g$ 取同一个大立方体内的分块常数逼近，等分成 $m^3$ 个半开立方块，各块值记为 $a_i,c_i$。边界可取在支撑外。由二点界，该逼近的均方误差在 $R\to\infty$ 后随 $m\to\infty$ 消失。固定 $m$ 取任一上述联合极限，令
$$
 A_i=\Re Z_i,\qquad B_i=\Im Z_i,\qquad H_i=a_i A_i+c_i B_i .
$$
对任意普通磁场实线性测试 $J(\Phi)$（不保留磁场时取零），逐块翻号给
$$
 \mathbb E\exp\Big(iJ(\Phi)+i\sum_i H_i\Big)
 =\mathbb E\Big[e^{iJ(\Phi)}\prod_i\cos H_i\Big].
$$
右侧把乘积换成 $\exp(-\tfrac12\sum_i H_i^2)$ 的误差至多
$C\sum_i\mathbb E H_i^4=O(m^{-3})$，因为每一块单独是复高斯。再有
$$
 \left\|\sum_i H_i^2-\tfrac12\sum_i(a_i^2+c_i^2)|D_i|\right\|_2
 =O(m^{-3/2}).
$$
确实，分别对 $A_i$、$B_i$ 和 $(A_i+B_i)/\sqrt2$ 三个投影，各自跨块独立同尺度高斯，故其中心化平方的有界加权和方差至多 $C\sum_i|D_i|^2$。用 $2 A_i B_i=(A_i+B_i)^2-A_i^2-B_i^2$ 即得。没有假设不同投影跨块独立。

所有误差对固定大立方体和测试一致，不依赖所取联合极限。令 $m\to\infty$，联合特征函数即为普通磁场特征函数乘 $\exp[-\int(f^2+g^2)/4]$。这证明 (6) 和全列平坦时的联合独立性。

在该分支，荷二场具有白噪声极限仍允许当前距离壳上有小于整盒方差的非零长程关联。(3)–(6) 尚未排除这样的行为，也未据此证明非高斯性。
