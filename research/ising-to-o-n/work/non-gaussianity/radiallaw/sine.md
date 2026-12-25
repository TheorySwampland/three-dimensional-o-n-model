# 从双访磁窗另开一条局部桥，给定第三根远臂后读前两阶占用

**研究推导，待复核。** 三维最近邻零场单位球面，$N=3,4$，取[三个前缀](prefix.md#试验)及[两轴磁和无迹张量](twocolor.md)的记号和全部条件，另加[三荷的两个内向条件](../replica/majorization.md#假设与结论)。先取偶周期热力学极限，再送格距。$v$ 取径向非负光滑窗，正集为一座球，其闭包为 $B_0\subset Q_{1/10}$。令 $P_0=[p]$，另取非负非零光滑 $h$ 支在 $(4,5)^3$，$H_0=[h]$。三枚外末端都取 $W$。

## 两种测度和结论

在原测度 $\nu$ 上，三条臂为 $i\to W,i\to W,P_0\to W$。将前两臂合为 $\gamma:W\to W$，第三臂记为 $\delta:P_0\to W$。于是 $\nu$ 是两条普通桥按 $\gamma$ 的 $v$ 时间取一次切口 $i$，用 $v(i/r)/(r^3 b_r)$ 乘实际停留。令 $\xi$ 为改用 $v(i/r)/(r^3\sqrt{k_r})$ 取切口、再在余图上开一条普通桥 $\omega:i\to H_0$。两种测度都只除原配分一次，临时加入余图重抽时不改记号。$L^\omega$ 是 $\omega$ 的实际停留除以 $m_r=r^3 b_r$，按 $r$ 作空间缩放。

取任意固定大盒 $Q_A$，$J$ 是 $\delta$ 从起点至初离 $rQ_A$ 的有界非负筛选，允许依赖格距，统一不超过一。对 $w$ 非负光滑紧支及 $j=0,1,2$，有
以下结论。若按 $J\,d\nu$ 取 $i/r$ 的边缘极限为 $\lambda(dx)$，则 $J\,d\xi$ 下 $L^\omega(w)$ 的边缘紧，任一弱极限 $\pi_w$ 都满足
$$
       \boxed{\quad
       \int l^j\,d\pi_w(l)
           =\frac1{\sqrt3}\int d\lambda(x)\,
                              \mathcal B_{xh}[L(w)^j] .
               \quad}                                                \tag{1}
$$
$\mathcal B_{xh}$ 为从 $x$ 到 $h$ 的未归一布朗桥测度，质量 $(G*h)(x)$，生成元 $\Delta/(4\pi\alpha_0)$，$L$ 为其占用。即
$$
    \mathcal B_{xh}(F)=\alpha_0^{-1}
          \int_0^\infty\mathbb E_x[h(B_a)F(B_{[0,a]})]\,da .
$$
(1) 是在弱极限里读矩，不宣称已得格上二次矩一致可积。可保留有限个 $w$ 的联合极限，用非负组合极化得相应混合二次矩。

## 参考端两条普通桥的格点磁

下面需要的参考窗 $a,b,c,d$ 如下，每个都是普通磁窗，$f=[f_D]$ 仍为远盒参考端，
$$
                 (a,b;c;d)=(f,f;H_0;f),\
                             (f,H_0;f;f),\
                             (f,f;f;H_0).
$$
允许交换 $a,b$。先取两条普通桥 $\gamma:a\to b$、$\delta:P_0\to d$，测度 $\mu_{ab;d}$，并在余图重抽 $Y$。记
$$
      M=\sum_i\frac{v_iT_i^\gamma Y_i}{r^3\sqrt{k_r}},
       \qquad M_\epsilon=\sum_i\frac{v_iT_i^\gamma}{m_r}
                                 Y_{[\eta_{\epsilon,i/r}]} .
$$
$\eta$ 为以前的近似单位，$T_i^\gamma$ 为真实停留。则
$$
 \begin{aligned}
      \limsup_{D}\limsup_r\int M^2 d\mu_{ab;d}&<\infty ,\\
      \lim_{\epsilon\downarrow0}\limsup_D\limsup_r
          \int |Y_{H_0}|\,|M-M_\epsilon/\sqrt3|\,d\mu_{ab;d}&=0 .
 \end{aligned}                                                       \tag{2}
$$

为证第一行，切开 $\gamma$ 的两次访问 $i,j$ 并把余下磁二点读作 $ij$ 桥，有
$$
 \int T_i^\gamma T_j^\gamma Y_iY_j\,d\mu_{ab;d}
 = \Pi(i a,ij,ij,j b,P_0 d)+\Pi(i b,ij,ij,j a,P_0 d) .
$$
取 $l=(e_1+\mathrm i e_2)/\sqrt2$、$u=(e_1+\mathrm i e_3)/\sqrt2$，下标记与 $\mathbf S$ 收缩。此和至多为下式的固定常数倍，
$$
           \langle l_i^3\bar l_j^3 u_a u_b u_d\bar u_{P_0}\rangle .
$$
确实所有实配对的内积非负，所需图均有正系数。普通四腿自身的真空矩为零，故可将 $l_i^3\bar l_j^3$ 定心。由[两访近对角](../replica/smoothing.md#两枚三荷)的反射论证，四个普通窗与两处高荷在第一轴有正间隙，因此 $s\asymp1+|i-j|\ll r$ 时上界为
$C_D k_r(r/s)^{3+\epsilon_0-1/2}$，其中 $\epsilon_0<1/2$ 是内向条件中指数。这就允许在固定 $D$ 下去近对角。

剩余部分用[两枚三荷取等](../replica/fusion.md#消去常数项)及[普通腿积分](../replica/pole.md#普通窗及一枚实张量)读高斯配对。至少两条普通腿接入高荷，故 $i,j$ 之间至多两条线，积分由 $1+G^2$ 控制。每枚 $f$ 到任一固定位置紧区的势一致有界，且两枚 $f$ 不可能彼此配对，因为 $u\cdot u=0$。所以取格距极限后的上界与 $D$ 无关，得第一行。

第二行先固定 $D$。在只读第一条桥以后取另一根与 $Y$ 垂直的实轴 $Z$，则
$$
     \int|M-M_\epsilon/\sqrt3|\,d\mu_{ab;d}
            =\int Z_{P_0}Z_d\,|M-M_\epsilon/\sqrt3|\,d\mu_{ab}.
$$
确实将两枚 $Z$ 腿彼此配对，全部 $Y$ 坐标只在新余图内读取。固定有限图可用连续函数的多项式逼近。由 Cauchy 与[单桥平滑 (1)](../replica/smoothing.md#二阶逼近)，固定 $D$ 先送格距再送 $\epsilon\downarrow0$，右侧趋零。因此在共同极限里 $M$ 等于布朗占用沿独立高斯场的平滑积分极限除以 $\sqrt3$。具体地，固定 $\epsilon$ 的 $M_\epsilon$ 由两条普通桥的带时间收敛和末图磁矩读取，平滑积分在 $\epsilon\downarrow0$ 时二次平均收敛。再用上述一次绝对误差识别 $M$ 的联合弱极限。

固定 $D,\epsilon$ 时第二行被积量有一致可积性，由第一行、普通磁矩高阶和固定平滑宽度的带时间高矩。
在上述共同极限中，第二条桥给出的质量 $G(p,d_0)$ 一致有界，$d=[d_0]$。首条桥命中 $B_0$ 的布朗质量亦有统一上界，因 $f_D$ 的质量 $O(D)$，从其支撑命中球的概率 $O(1/D)$，末端势有界。用 Cauchy，磁腿 $Y_{H_0}$ 在此限制下给有限常数，平滑积分的二阶误差则由[单桥的平滑计算](../replica/smoothing.md#两次时间和普通磁窗)在 $B_0$ 上用布朗端势的共同上界控制，趋零与 $D$ 无关。这就证了 (2)。

## 给四臂的支配

在 $\xi$ 上只取前三个从 $i$ 出发的臂及从 $P_0$ 起的第四臂的前缀，读到首次出 $rQ_D$ 或更早在 $H_0$ 终止。取给定三枚 $i$ 臂中某一对上的非负有界测试，另可读末图一根被动轴在盒内的全部实际坐标。若不使用前缀资料中尚未标明的已离盒臂的终点类型，测试的 $\xi$ 积分上限至多为三种参考测度上限之和的常数倍。三种参考测度都在 $\mu_{ab;d}$ 上按 $v_i/(r^3\sqrt{k_r})$ 取一次时间，再开 $\omega:i\to c$，记 $\xi_{ab;c;d}$，被测试的一对重拼为 $a\to b$。比较常数与 $D$ 无关。

这是[同号前缀比较](prefix.md#前缀的比较)的另一个版本。把 $H_0$ 在四条臂上的位置平均，在原测度一侧用非负性只留所需读法，至多付固定排列数。
一枚 $H_0$ 的提前终止和末图实轴按[三条前缀](../replica/threeprefix.md#终止也能停止密度)处理，不改变三个相同外末端的实根性。反射平方舍去筛选后，每侧一枚 $i$ 处三荷，普通腿支撑和真三荷彼此分离，用[三荷分离](../reconnect/three.md#等距量级的多点)给所需上界。同一窗的多重普通腿可移入横向分离的一侧，用普通磁高矩。如 $\bar z_f$ 要在 Laplace 窗两侧分割，仍可在乘上近侧部分的反射平方中选另一根坐标将这些普通腿与高荷分开。去筛选的参考端有正底由[真三荷磁投影](../replica/pole.md#结论)即可。其余同前。尤其按固定大 $D$ 读常数测试，$\xi$ 的总质量有一致上界。

## 加上张量相位的抽腿式

在 $\gamma$ 上以 $I$ 记留在 $rQ_D$ 内的各极大段，$M_I,M_{I,\epsilon}$ 只用段内的停留。$L_I=\sum_i v_i T^I_i/m_r$，段权 $\chi_I=\mathbf1_{\{L_I\ge e\}}$，先固定 $e>0$。一旦取过切口就令 $I$ 为包含切口的段。这里 $D>A$。下面 $T$ 取[两轴结论](twocolor.md#结论)中的 $T_B$ 或 $T_2$，记 $\theta=T_{YY}$，$Y$ 是特征轴。对 $u\in\mathbb R$，$s>0$ 有
$$
  \begin{aligned}
   &\int J Y_{H_0}e^{\mathrm i u D_T(w)}
                     \sum_I\chi_I\frac{\sin(s M_I)}s
                                          \,d\mu_{WW;W}\\
   &=\int J\chi_I\cos(sM_I)
           e^{\mathrm i u[D_T(w)+\theta L^\omega(w)]}\,d\xi .
  \end{aligned}                                                       \tag{3}
$$
左边 $\mu_{WW;W}$ 指 $\gamma,\delta$ 都已读完，尚未取切口。两边 $D_T$ 和 $Y$ 一律用各自的末图。给定这两条桥，按[一根磁腿微分 (4)](../replica/cube.md#对一根磁腿微分)，从 $Y_{H_0}$ 向任一 $M_I$ 的磁腿抽取一条桥。若中间经过张量插入，它们沿 $Y$ 色相乘，每次给 $\theta$，按实际时间排序求和给所写指数。其余未接入该桥的张量和磁腿在新余图读取。即为[切口公式](../tensor/cut.md#原格点恒等式)在特征轴上的应用。每张有限图可直接按级数计算。

取 $s=D^{-3/4}$。在 (3) 右端去掉余弦的绝对误差在格距、$D$ 的两步极限中消失。确实相位模一，可用四臂支配对
$\chi_I(1-\cos(sM_I))$ 作比较。给任一参考端，用 (3) 在 $u=0$、$J=1$ 时的零频差，取 $\sigma=3/4$，
$$
 \begin{aligned}
   \int\chi_I(1-\cos(sM_I))\,d\xi_{ab;c;d}
    &\le C s^\sigma \int\sum_I\chi_I|Y_c|\,|M_I|^{1+\sigma}\,
                                                     d\mu_{ab;d}\\
    &\le C s^\sigma\left(\int M^2\,d\mu_{ab;d}\right)^{(1+\sigma)/2}
       \left(e^{-1}\int L(v)|Y_c|^8\,d\mu_{ab;d}\right)^{1/8}.
 \end{aligned}
$$
用 $\sum\chi_I\le L(v)/e$ 和给定路径后 $M_I$ 两两内积非负。第一括号由 (2) 一致有界。末括号的八次根在格距极限后至多 $C_e\sqrt D$，因 $G(f_D,f_D)=O(D)$，带标记质量有共同上界，且普通桥末图磁场独立。于是误差为 $O_e(D^{-1/16})$。

## 给定前缀后取极限

把 (3) 左端写在有切口的 $\nu$ 上，即
$$
     \int \frac{\chi_I}{L_I} J Y_{H_0}
              \frac{\sin(sM_I)}s e^{\mathrm i u D_T(w)}\,d\nu .
                                                                    \tag{4}
$$
先把 $M_I$ 换成 $M_{I,\epsilon}/\sqrt3$，按格距、$D$、$\epsilon\downarrow0$ 的次序误差消失。对相位取模后只需 $\gamma$ 的该段和末图 $Y$，故可由[保留单轴的支配 (4)](return.md#保留被动记录的比较)交给参考端。固定 $D,e,\epsilon$ 先截断 $Y_{H_0}$，再用末图磁高矩解除。在参考端只有一个触球段时，两个正弦差除以 $s$ 后至多为 $|M-M_\epsilon/\sqrt3|$，积分中 $L_I$ 与整条桥的标记总权抵消，故由 (2) 控制。多个触球段的参考标记质量上极限是 $O(1/D)$，因给定切口后至少一边从盒外回到 $B_0$。用 $2/s$ 控制正弦差及参考端的标记磁八阶矩，误差为 $O_e(D^{-7/8}/s)$。

固定 $\epsilon,e$，还可将平滑后的正弦除以 $s$ 换成线性项。确实 $L_I$ 依测度紧，由[整臂二阶界](return.md#转移时的一致可积)；除以 $L_I$ 后，两项都被 $C\sup_{x\in B_0}|Y_{[\eta_{\epsilon,x}]}|$ 控制。此上确界在 $\nu$ 下有共同的任意固定阶磁矩，由对平移中心取有限个导数的积分估计，每个导数都用光滑正包络和[末图磁矩 (8)](prefix.md#整体末图磁矩)上控。故可先截断，再线性化。也由此可用有限网处理平滑磁窗的移动。

现在 $\chi_I,J$ 及各切口相对权 $v_i T_i^I/(m_r L_I)$ 只读前缀。因此用[两轴条件式 (1)](twocolor.md#结论)，在固定平滑宽度可将
$$
        Y_{H_0}Y_{[\eta_{\epsilon,x}]}\,e^{\mathrm i u D_T(w)}
$$
换成相应高斯均值，误差在上述极限中消失。积分内平均切口与直接用实际切口相同，因保持 $I$ 内的切口总权不变，$J$ 不读该切口。在高斯侧，
$$
  \mathbb E_{\rm G}
       [\Phi_Y(h)\Phi_Y(\eta_{\epsilon,x}) e^{\mathrm i u Q_T(w)}]
          \longrightarrow
       \mathbb E_{\rm G}[ e^{\mathrm i u Q_T(w)}]\,
           \mathcal B_{xh}[e^{\mathrm i u\theta L(w)}]
                                                                    \tag{5}
$$
在 $x\in B_0$ 一致。先对实光滑窗用高斯平方倾斜，$\Phi_Y$ 的新协方差为
$G+\mathrm i u\theta\alpha_0 G w(I-\mathrm i u\theta\alpha_0 G w)^{-1} G$。
等价地，在 $\sqrt wG\sqrt w$ 的实特征基上对角化，平方核 Hilbert–Schmidt，Wick 定心使相位按二次平均收敛。这个核作用在 $h$ 上的函数正是从 $x$ 出发的带相位布朗势，按首次积分展开可见二者满足同一方程，唯一性来自 $\sqrt wG\sqrt w$ 自伴。带相位势受 $G*h$ 控制，代回积分方程得连续性，去平滑即为 (5)。

最后送 $e\downarrow0$ 可以在两端去掉 $\chi_I$。在 $\nu$ 下，只须用一座固定的大盒 $Q_{D_0}$ 的前缀作比较。大盒包含该固定盒，相应段的 $v$ 时间不减，固定盒内参考布朗切口的 $v$ 时间严格为正。在 $\xi$ 下，同样用 $D_0$ 的四臂支配。对每种参考端，在 $s=u=0$ 用 (3) 的连续值，$0<L_I<e$ 的质量至多为
$$
 \left(\int M^2\,d\mu_{ab;d}\right)^{1/2}
 \left(\int Y_c^2\mathbf1_{\{\exists I:\,0<L_I<e\}}\,
                                             d\mu_{ab;d}\right)^{1/2}.
$$
第一项由 (2) 和固定 $D_0$ 的证明有界，第二项按[短段下尾 (6)](../replica/cube.md#很短的一段)趋零。此处多一条普通桥，只添固定布朗质量。具体地，几乎每根布朗轨迹在盒边和 $B_0$ 之间只作有限个穿越，每次触球后即进入正集，所以在一致曲线收敛下不可能出现任意短的正占时触球段。

## 由两个张量消去未知的余图方差

由 (3)–(5)，沿结论中的子列，在 $J\,d\xi$ 下
$D_T(w)+\theta L^\omega(w)$ 的特征函数趋于
$$
     \frac1{\sqrt3}\mathbb E_{\rm G}[ e^{\mathrm i u Q_T(w)}]\,
                \int \mathcal B_{xh}[e^{\mathrm i u\theta L(w)}]\,d\lambda(x).
                                                                    \tag{6}
$$
右边在 $u=0$ 连续，所对应的测度有有限二阶矩，因布朗占用二阶由紧支势迭代而得。尤其零频给出所称质量。

取一组坐标置换使 $T_2$ 的所有置换之和为零。在左侧每个置换可只转动余图，时间项系数 $\theta$ 不变，故每个和式都紧，合计除以置换数就给 $L^\omega(w)$ 的紧性。由这些和式与时间之差，再取 $T_2$ 的任意正交共轭，知整个无迹张量紧。在任一联合弱极限中它连同时间有有限二阶矩。以下在该弱极限上用未归一积分。因共同旋转只动末图张量，不动时间，
$$
       \int D_T=0,\qquad \int D_T L^\omega=0,\qquad
                         \int D_T^2=c\operatorname{tr}(T^2).
$$
高斯侧同样如此。由 (6) 读一次矩即得 (1) 的 $j=1$。二次矩给
$$
      c\operatorname{tr}(T^2)+\theta^2\int(L^\omega)^2
         =c'\operatorname{tr}(T^2)
           +\frac{\theta^2}{\sqrt3}\int
                    \mathcal B_{xh}[L(w)^2]\,d\lambda(x) .
$$
对于 $T_B,T_2$，$\theta^2/\operatorname{tr}(T^2)$ 分别为 $1/n-1/N$ 和 $1/2$，在 $N=3,4$ 都不相同。消去 $c-c'$ 即得 $j=2$。整个比较只用两种相位的弱极限，未在含真三荷的格点测度下先微分误差。
