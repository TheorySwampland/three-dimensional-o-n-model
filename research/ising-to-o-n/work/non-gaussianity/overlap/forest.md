# 首达以后任意多条真点桥的存活部分

**研究推导，待复核。** [两条真点桥](couple.md)的第二步需要第一条桥后另一真点的二阶界。这里先保留原桥的续走权，换序时直接用初图上的[真点批量换序](separate.md)。不需对新增桥的真起点取空间平均。

## 结论

沿用[两真点桥](couple.md#结论)的三维最近邻零场单位球面、固定整数 $N\ge3$、偶周期磁化率端点 $\beta_*$ 的原温度周期热力学极限、W 与 $3/2<\rho<2$ 宽二荷纪录。读原桥 $w\to h$ 在真面入步处的报告，保留 $a>0$，记当前图 $q$，真入点按 $V_q(b,h)=1$ 规范。取开正侧中任意固定有限批确定性格点列 $x_1,\ldots,x_n$，极限位置互异，均和 $h$ 有[切向间隙](../fock/packet.md#表与参考计算)。仍用该页磁单位。在首达报告上选定确定性候选列，要求下文全部首达误差消失。写
$$
      G=G(h,h),\quad p_j=(G*h)(x_j)>0,\quad c_j=\ell(x_j),
               \quad p_I=\prod_{i\in I}p_i .
$$

从 $q$ 起按 $i\in I$ 各走一条 $x_i\to h$ 指定普通桥。用 $\mu_I$ 表共表未归一测度，$I$ 为下标时表示仅扣去该子表后用余半径读取。令
$$
 \begin{gathered}
     Z_I=V_I(b,h),\quad \tau_I=Z_I\mu_I,\qquad
     U_{I,j}=V_I(x_j,h),\quad C_{I,j}=V_I(b,x_j),\qquad j\notin I,\\
     P_I(s)=\langle e^{tX_h}\rangle_I,\qquad
     Q_I(s)=\langle X_b e^{tX_h}\rangle_I/t,\qquad t^2=2s .
 \end{gathered}
$$
对全部子表和未用真点同时有
$$
 \begin{aligned}
     \|\mu_I\|&\to p_I\Big(1+a\sum_{i\in I}c_i/p_i\Big),&
     \|\tau_I\|&\to p_I,&
     \int C_{I,j}\,d\mu_I&\to p_I c_j .
 \end{aligned}                                                       \tag{1}
$$
按 $\tau_I$ 读取时 $Z_I$ 紧，在极限满足 $0<Z_I\le 2G/(Na)$。$U_{I,j},C_{I,j}$ 也紧，并有
$$
 \boxed{\begin{aligned}
     P_I(s)&=e^{Gs}(1+a Z_I s)+o_{\tau_I}(1),&
     Q_I(s)&=Z_I e^{Gs}+o_{\tau_I}(1),\\
     U_{I,j}&=p_j+a C_{I,j}+o_{\tau_I}(1).
 \end{aligned}}                                                      \tag{2}
$$
误差在复紧集上一致依测度趋零。这对按较大的 $\tau_K$ 抽取、仅扣 $I\subset K$ 也成立。换回 $\mu_I$，(2) 在任一 $Z_I$ 有正下界的部分成立，且 $Z_I$ 在 $\mu_I$ 下一致可积。

按任一预定次序加桥，取 $\tau_I/p_I$ 的共同极限概率，令 $\mathcal H_I$ 保留已读子表中的全部上述读数和任意预定的紧值可测报告，随子表增大而增大。写
$$
              Y_I=1/Z_I,\qquad L_{I,j}=C_{I,j}/Z_I .
$$
若 $J=I\cup\{k\}$，则
$$
 \boxed{\begin{aligned}
      0&\le E[Y_J\mid\mathcal H_I]-Y_I
                              \le a L_{I,k}/p_k,\\
      E[L_{J,j}\mid\mathcal H_I]&\le L_{I,j}\qquad(j\notin J).
 \end{aligned}}                                                      \tag{3}
$$
特别 $E L_{I,j}\le c_j$。下文只在存活部分使用倒数，不把它当作完整原始质量的恢复公式。

## 续走到磁窗或另一真点

用 $\zeta=(X+\mathrm iY)/\sqrt2$，$W_3$ 为另一正交实色。以 $d=|I|$，第一份质量等于
$$
          \frac1{d!}\Big\langle
               \prod_{i\in I}\zeta_{x_i}\ \bar\zeta_h^d
                            \Big\rangle_q .
$$
$\tau_I$ 的质量再加一枚 $\zeta_b$ 和一枚 $\bar\zeta_h$ 后除以 $(d+1)!$。末一份用第一式同时插入 $W_3(b)W_3(x_j)$。用[无活动腿](../fock/remove.md#结论)和[带活动腿](../fock/packet.md#带活动腿)两表，第一种可改一条边，后两种不改，得 (1)。

写 $\sigma_{I,j}=C_{I,j}\mu_I$，$\pi_I$ 忘去多出的指定桥。则在微观路径和停留时间上，
$$
 \begin{aligned}
       \|(\pi_I)_*\tau_J-p_k\tau_I\|_{\rm TV}&\to0,\\
       \|(\pi_I)_*\sigma_{J,j}-p_k\sigma_{I,j}\|_{\rm TV}&\to0
                                               \qquad(j\notin J).
 \end{aligned}                                                       \tag{4}
$$
并且有
$$
          \int\left|\langle Y_bY_{x_j}e^{tX_h}\rangle_I
                         -C_{I,j}e^{Gs}\right|d\mu_I\to0 .          \tag{5}
$$
(5) 也可将绝对值换为任一复紧集上的上确界。

确实将 $\tau_I$ 乘回原报告的概率，分母消去，剩下初图上的一条 $w\to h$ 完整桥和 $I$ 中的桥，再除以原图 $V(w,h)$。对 $\sigma_{I,j}$，第一条完整桥改成 $w\to x_j$，因为入点处还没有扣本次停留。此时 $x_j$ 在面另一侧，完整桥从 $w$ 读起必有该次首达。故[初图逐桥换序 (1)](separate.md#结论)给 (4) 的首达概率平均，任一有界的微观测试可连同首达资料一起选择。第一种中的 $w$ 是光滑起点，可按起点积分所引结果，因为 $w$ 的支撑与全部真点及 $h$ 有正距，对其上任意起点列都成立。第二种将主桥反读即是另一真点到光滑窗。带 $Y_b,Y_{x_j}$ 的配分中两腿直接相接，故同一完整桥的末图磁矩恢复给 (5)。整函数界由[初图同向插入](separate.md#同一终窗的三个恒等式)，用一份与真点分离的罩窗包含全部体窗，正项展开即可。这样 (4)、(5) 都可在选定首达报告时一并要求。

## 不预设下一根真腿的强场背景

按 $|I|$ 归纳 (2)。空表的生成式用[当前磁表](../fock/cap.md)与[带活动腿的表](../fock/packet.md#带活动腿)。设已得 $I$ 的两份生成式和 $Z_I$ 在 $\tau_I$ 下的紧性。由于 (1) 和
$$
           \tau_I\{Z_I\le\epsilon\}\le\epsilon\|\mu_I\| ,
$$
可先把 $Z_I$ 限在正紧区间。$U_{I,j},C_{I,j}$ 在 $\mu_I$ 下的一次矩有界，分别用 $\|\mu_{I\cup\{j\}}\|$ 和 (1)，所以在 $\tau_I$ 下也紧。此处未要求这两个量一致可积。

在仅扣 $I$ 的图上，记 $R(u,v)$ 为指定两条 $u\to h,v\to h$ 桥的未归一质量。按 (4) 首式，
$$
            R(b,x_j)=Z_I p_j+o_{\tau_I}(1).
                                                                    \tag{6}
$$
确实总变差就是按 $\mu_I$ 的绝对误差积分，随后可限 $Z_I$ 有界。沿上述好报告列取一份确定性候选列，略去下标 $I$，以 $Z>0,U,C$ 记相应极限值，置 $A=aZ,\ b'=b/Z_I$，后者用格距下的实际值。

由[单腿交错](../traceaxis/tilt.md#与普通源相同的交错)，场 $tX_h$ 下的横向二点沿进一步子列满足
$$
             K_s(x_j,h)\longrightarrow
                             u+\frac{d}{1+A s},\qquad u+d=U .
$$
下面证明 $u=p_j$。用
$$
               D_0(v,v')=V_I(v,h)V_I(v',h)-R(v,v').
$$
它是[带场半正定型](../plateau/current.md#带场的二次型界)
$(K_s-\operatorname{Cov}_s(X,X))/(2s)$ 在 $s\downarrow0$ 的极限，由两个同号腿分别接到场的展开即得。由 $P_I,Q_I$ 的系数，$D_0(h,h)\to A^2,\ D_0(h,b')\to A$，且 $D_0(b',b')\le1$。故 $D_0(h-A b',h-A b')\to0$。又 $D_0(x_j,x_j)\le U_{I,j}^2$ 有界，故
$$
     A d=\lim D_0(h,x_j)
             =A\lim D_0(b',x_j)=A(U-p_j).
$$
末式用 (6)，首式由 $K_s(x_j,h)$ 在零点导数给出。因此 $u=p_j$。再由 (5) 和[两个相反的零方向](couple.md#两个相反的零方向)，
$$
              d=A(C/Z)=a C .
$$
这就证明 (2) 末行，同时给出[真点起桥 (1)](distant.md#一根弱起腿)所需的全部条件，参数为 $G,A,p_j,C/Z$。这里先用真续走的总变差确定背景，不需要在扣 $I$ 的图上估计另一对真点的带场二点。

## 加入一桥

在给定 $I$ 的上述候选列上另走 $x_k\to h$。写 $\lambda$ 为这一步裸测度中 $z=Z_J/Z_I$ 的任一极限。由[一根弱起腿 (2)–(3)](distant.md#一根弱起腿)，
$$
 \begin{gathered}
       \|\lambda\|=p_k+aC,\quad \int z\,d\lambda=p_k,\qquad
                       \lambda\{0\}\le a C ,\\
       P_J=e^{Gs}(1+a Z_Js)+o(1),\quad
                       Q_J=Z_J e^{Gs}+o(1),
 \end{gathered}                                                       \tag{7}
$$
这里 $C$ 取 $C_{I,k}$ 的极限。一步中的 $z^2$ 一致可积，故也能按 $z$ 改权取限。改权的一步正给 $\tau_J$ 相对 $\tau_I$ 的未归一转移。先限旧读数有界、$Z_I$ 有正底，再由 (4) 首式放开限制，就得到 $J$ 在 $\tau_J$ 下的两份生成式和 $Z_J$ 的紧性。若这一步不能传递，可在旧读数的紧区间上选择满足前述全部极限的确定性违例列，与 (7) 矛盾。由单窗的[密度非负条件](persistent.md)，$a Z_J\le 2G/N$。这完成归纳。$\int_{\{Z_I>M\}}Z_I\,d\mu_I=\tau_I\{Z_I>M\}$，故有裸表上的一次一致可积性。对子表的转移由 (4) 首式逐步得到。

最后在 (7) 中按 $z/p_k$ 改权。$1/z$ 的条件均值介于 $1$ 和 $1+a C/p_k$，乘回 $Y_I$ 给 (3) 首行。为说明取条件律，可先在旧资料紧区间上用 $\min(M,1/z)$ 测试。相对裸转移的被积函数是 $\min(M z,1)$。对任一候选聚点，放开 $M$ 后其积分为 $\|\lambda\|-\lambda\{0\}$，故在所述区间。等价地可将一步的条件有限测度作为额外资料一起取极限，再向旧资料作条件期望。

对 (3) 末行，在实际格距有 $\sigma_{I,j}=L_{I,j}\tau_I$。用 (4) 第二式，将左侧 $L_{J,j}$ 先作有界截断，在旧读数 $L_{I,j}$ 有界处乘任意非负有界连续测试。右侧按 $L_{I,j}\tau_I$ 取限，左侧用单调收敛放开截断。再耗尽旧读数即得结论。用 $I=\varnothing$ 逐次应用可得可积性，故可处理任意固定的紧值报告。从 $I$ 到 $J$ 的这两种条件读法都只涉及同一批真实桥，并未重新抽取首达位置。
