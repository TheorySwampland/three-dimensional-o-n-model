# 两平面同偏移时磁谱支撑传到未加荷的方向

研究推导，待复核。三维最近邻零场，固定有限 $N\ge4$，$\beta>0$，$\mu>0$。用[单点磁隙](facet.md)中第一根平面 $z=X+\mathrm iY$ 的最优荷 $q_L$、首态 $\psi_L$ 和偏移转移 $P_L=e^{\mu Q}T/\lambda_L^\mu$。取第二根正交平面 $w=U+\mathrm iV$。沿同一宽度列再选子列，使得 $q_L/D\to x$ 且两个单点时间矩均有极限。记
$$
 \begin{aligned}
      C_+(n)&=\lim_L\langle z_i\psi_L,P_L^n z_i\psi_L\rangle
                                 =\int t^n\,d\nu_z(t),\\
      C_U(n)&=\lim_L\langle U_i\psi_L,P_L^n U_i\psi_L\rangle .
 \end{aligned}
$$
$C_U$ 在第一平面加化学势后仍是一个**真实实轴的二点**。可在柱上由长时间两端相反的 $q_L$ 荷插入取得，给定 $|U|$ 后此轴的号仍用零场 Ising，见[换色公式](exchange.md)。没有对第一平面的复角权作概率假设。

## 结论

有 $[0,1]$ 上的非负测度 $\nu_w$，满足
$$
     \boxed{\quad
          2e^{\mu n} C_U(n)=\int t^n\,d\nu_w(t),\qquad
                 \operatorname{supp}\nu_z
                        \subseteq \operatorname{supp}\nu_w .
           \quad}                                                   \tag{1}
$$
特别令 $\tau_U=-\lim_n n^{-1}\log C_U(n)$，$m_+$ 为 $\nu_z$ 支撑上端的负对数，则
$$
                \mu\le\tau_U\le\mu+m_+ .
$$
若 $g$ 在 $\mu$ 的右边不存在正长度、起自 $\mu$、斜率 $x$ 的仿射段，则
$$
    \boxed{\qquad
                \tau_U=\mu,\qquad
                E_L(q_L+1)-E_L(q_L)\longrightarrow\mu .
          \qquad}                                                   \tag{2}
$$
事实上由[横块换态 (1)](facet.md#结论)有 $m_+=0$。而 $C_+$ 在每个宽度的谱支撑上端至多为 $\exp(\mu+E_L(q_L)-E_L(q_L+1))\le1$，故相邻能量差也必须趋于 $\mu$。此处先送宽度再取时间质量，未要求任一特定首态矩阵元有一致下界。$\tau_U$ 只读取完记录平均后的时间衰减，不是给定典型记录后的距离。

## 保持同一总荷的局部转动

记 $Q'$ 为第二个平面荷，设
$$
           P=e^{\mu(Q+Q')}T/\lambda_L^\mu .
$$
由[正交平面荷合并 (1)](../../../ising-to-o-n/work/continuity/charge-sum.md#定理)，$\|P\|=1$，且取第一平面单独最优荷得到的 $\psi=\psi_L$ 仍为首态，两荷为 $(q_L,0)$。这里 $\mu>0$ 故 $q_L\ge0$。$P$ 是非负自伴压缩。它在 $z_i\psi$ 的时间矩与 $P_L$ 相同，在 $w_i\psi$ 的时间矩多出 $e^{\mu n}$。$P_L$ 保持第二平面全部反射与转动，所以 $w_i$ 的两份实坐标相等且交叉项为零。这给出 (1) 的测度表示。

对实层窗 $\eta$，取共同酉群中的升降微分
$$
 B_+=\sum_j\eta_j (z_j\partial_{w_j}
                          -\bar w_j\partial_{\bar z_j}),\qquad
 B_-=B_+^*=\sum_j\eta_j (w_j\partial_{z_j}
                          -\bar z_j\partial_{\bar w_j}).
$$
两者是球面上的切向微分。用 $\mathcal E(\eta)=\sum_{j\sim k}(\eta_j-\eta_k)^2$，只计水平边。则
$$
 \boxed{\begin{aligned}
       \|B_+\psi\| &\le C_{\beta,\mu}\sqrt{\mathcal E(\eta)},\\
       \|B_-\psi\|^2&=\|B_+\psi\|^2+(q_L/D)\|\eta\|^2,\\
       \|[B_\pm,P]\|&\le C_\beta\sqrt{\mathcal E(\eta)} .
     \end{aligned}}                                                 \tag{3}
$$
末式是整个层空间的算子范数。这是使用两平面的地方。

写 $P=M C M/\lambda_L^\mu$，$M=e^{W/2}$，$W$ 为横作用，$C$ 为两个平面都加偏移的纵卷积。因两个偏移相同，每处的 $U(2)$ 都与 $C$ 对易。把 $B_\pm$ 写成两个实反自伴转动微分的复线性组合，即用 $B_+-B_-$ 和 $\mathrm i(B_++B_-)$。记其中任一个实转动为 $R$。与[自旋层的升降估计 (3)](wave.md#在自旋层作局部转动)相同，
$$
      \langle R\psi,(1-P)R\psi\rangle
                   \le \tfrac12\langle -R^2 W\rangle_\psi
                   \le C\beta\mathcal E(\eta).
$$
后一项逐边只涉及速度差平方。$B_+\psi$ 的联合荷为 $(q_L+1,-1)$，故该空间上 $P$ 的范数是 $\exp(E_L(q_L)-E_L(q_L+2))\le e^{-2\mu}$，用荷合并和最优性即得。加上两份实转动的估计，得到 (3) 首行。第二式来自 $[B_+,B_-]=\sum_j\eta_j^2(Q_j-Q'_j)$ 以及平移不变性。

为证第三式，令 $J=RW$ 为实乘子。对 $a\in\mathbb R$ 有
$$
       e^{a R}P e^{-a R}
            = e^{\Delta_a/2} P e^{\Delta_a/2},
       \qquad \Delta_a=e^{aR}W-W,\qquad
       |\Delta_a-aJ|\le C\beta a^2\mathcal E(\eta).
$$
左端是幺正共轭，故 $P^{1/2} e^{\Delta_a} P^{1/2}\preceq I$。用 $a,-a$ 两式相加得
$$
        P^{1/2}\cosh(aJ)P^{1/2}
                    \preceq e^{C\beta a^2\mathcal E(\eta)} I.
$$
在非零能量取 $a=\mathcal E(\eta)^{-1/2}$，由 $\cosh u\ge u^2/2$ 得 $\|J P^{1/2}\|\le C_\beta\sqrt{\mathcal E(\eta)}$。零能量时 $J=0$。因 $[R,P]=(JP+PJ)/2$，得到 (3) 末式。这里只对有限截面的光滑向量求导，交换子由右式有界延拓。

## 二维横截面的对数截断

对任一 $F\in C_c^\infty(\mathbb R)$，
$$
          \|[B_+,F(P)]\|\le C_{\beta,F}\sqrt{\mathcal E(\eta)}.
$$
由 Fourier 反演和 $[R,e^{\mathrm i tP}]$ 的 Duhamel 公式即得，常数只用到 $\int |t\,\widehat F(t)|\,dt$。也可先在 $e^{aR}P e^{-aR}$ 的范数可微族上计算，因此 $F(P)$ 保持转动生成元的定义域。

选 $\eta_i=1$，令 $\eta$ 为横半径 $R$ 内的对数截断，
$$
            \eta_j=\left[\frac{\log(R/(1\vee|i-j|_\infty))}
                                      {\log R}\right]_+ .
$$
$R\ge3$ 且 $L>4R$ 时 $\|\eta\|\le C R$，按环带求和有 $\mathcal E(\eta)\le C/\log R$。因 $[B_+,w_i]=z_i$，
$$
 \begin{aligned}
       \langle z_i\psi,F(P)z_i\psi\rangle
          &= \langle B_- z_i\psi,F(P) w_i\psi\rangle
                    +O_{\beta,\mu,F}((\log R)^{-1/2}).
 \end{aligned}                                                      \tag{4}
$$
确实先在 $F(P)$ 右边代入 $z_i\psi=B_+(w_i\psi)-w_i B_+\psi$，再移过 $F(P)$ 用 (3)。另由 $[B_-,z_i]=w_i$ 及 (3)，$\|B_-z_i\psi\|\le C_{\beta,\mu,x}(1+R)$ 于充分大的横宽。

取支撑避开 $\operatorname{supp}\nu_w$ 的非负 $F$。先固定 $R$ 送 $L$ 趋无穷，因 $\|F(P)w_i\psi\|^2\to\int |F|^2\,d\nu_w=0$，(4) 的明列项趋零。再送 $R$ 趋无穷，得 $\int F\,d\nu_z=0$。所有这样的 $F$ 均可使用，即得支撑包含。

同偏移是为了仅在证明中转动两个平面。结论使用的 $C_U$ 始终在单平面偏移下。若 $N=3$，缺少第二平面的共同转动；将第三根轴和第一平面直接混合时，偏移后的纵卷积不再与局部转动对易。
