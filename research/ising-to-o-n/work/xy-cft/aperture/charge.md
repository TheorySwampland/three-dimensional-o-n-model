# 在同一份余图上重设硬壳与全格磁矩

**条件推导，待复核。** 取三维最近邻自由 XY、磁化率端点 $\beta_\chi$、[非零全格距磁极限 W](../normalization.md)和[标准柱曲率界 H](../../os/vector/twist.md)。若[固定剂量正场环检验 U](../winding/replace.md)失效，则任意固定阶的**全格零场**磁矩要满足下述增量约束。与[根腿命中后反向](../screening/charge.md)的两荷增量不同，此处在首次入面时留下根，在同一份余图中反复另放一道全正壳。只增一荷，且可去掉外边界的损失。

## 全格读数

$Q_R$ 是最大范数格盒。用[接线指数](../smoothing/ladder.md)的 $W_j(r,R),\lambda_j$，$g_R=a_R^2=G_\infty(0,Re_1)$，$a_R$ 正规变化指数 $-\Delta$。下标 $\infty$ 只用于真实零场全格。以 $U_t,V_R$ 表以下两窗上的均匀概率，
$$
     Q_t(4te_1),\qquad
     Q_{\lfloor R/16\rfloor}(\lfloor3R/4\rfloor e_1).
$$
$z_F$ 表按 $F$ 平均的复自旋，$C(jU-jV)=\langle z_U^j\bar z_V^j\rangle$。对任意固定整数 $j\ge1$ 和 $K\ge64$，令
$$
     P_j(K)=\lim_{R\to\infty}
       \frac{C_\infty(jU_t-jV_R)}{a_t^j a_R^j},\qquad t=\lfloor R/K\rfloor .
$$
极限由[全矩收敛和归一换算](../normalization.md#标度和指数)给出。格盒指标可用光滑概率密度逼近，因二点的局部可积性和复 Wick 得到每个固定阶的误差趋零。各项非负。

若 U 失效，对每个固定 $j$ 及 $0<\sigma<\lambda_{j+1}$，
$$
 \boxed{\qquad
                   P_j(K)\le C_{j,\sigma}
                               K^{2-\Delta-\sigma}\qquad(K\ge64).
       \qquad}                                                       \tag{1}
$$
因此，若某一 $j$ 和某个 $\nu<\lambda_{j+1}-(2-\Delta)$ 在任意大的固定 $K$ 上有 $P_j(K)\ge c K^{-\nu}$，则 U 成立，进而[普通桥命中常数](../screening/layer.md)一致有界。这里没有假设磁场极限共形或 $P_j$ 有主幂。尚未从 W、H 证明这种间隙存在。

## 同一根到任意内壳的费用

若 U 失效，按[半盒纪录 (3)、(4)](../screening/half.md#假定单根比较有无界损失)取 $s\to\infty$ 的纪录列、$A=A(s)\to\infty$、图和 $Q_s$ 上的有限正场 $h$。从弱外端 $x$ 向全部 $h$ 抽一条真实路，质量为 $m=m_h(x)$。在[随机首入面](../screening/face.md)处停下，记 $u$ 为入口，$p$ 为此时**未切断**的全图余振幅，$M=m_h^p(u)>0$ 计原场。按 $u$ 平移以下各盒。$M_l$ 表在 $p$ 图上只将 $\partial Q_l$ 全钉正的 $u$ 磁化，$F_l$ 是 $Q_l$ 的均匀概率。令 $r=\lfloor\eta s\rfloor$，$\eta$ 如该文。

任意给定 $\epsilon>0$，可在至少一半的联合概率上同时保证 $1\le l\le r$ 时
$$
   \boxed{\qquad
      G_p(u,F_l)\le \frac{C_\epsilon}A a_l M (s/l)^{2-\Delta+\epsilon},
       \qquad
      M\le M_l\le C_\epsilon (s/l)^{2-\Delta+\epsilon} M .
        \qquad}                                                     \tag{2}
$$
$G_p$ 用未切断图的撤场点积，所有读数均带实际振幅。第一式是所引文 (2) 的证明在切断前的版本。确实按[首次进入重拼 (6)](../erasure/entrance.md#首次进入时重拼)，前缀上 $G_p(u,i)$ 在撤场权下积分至多 $G(x,i)$。首入面均匀取层，每个 $i$ 最多用 $2l+1$ 次。于是同文对二进 $l$ 的平均和取并仍可用。以下在第一式和所引文 (1) 的末式中都可把额外幂先取为任意小的 $\epsilon_0>0$。

给出第二式的细节。左边由加硬壳与分隔。令 $3-2\gamma<d<2$ 如[局部覆盖](../screening/face.md#贴面和局部的覆盖数)，$\chi=1+2\gamma-d>0$。置
$$
   l_i=\lfloor l/8^i\rfloor,\quad
   N_i=\left\lceil N(8^i s/l)^{2\epsilon_0/\chi}\right\rceil,\qquad
   i_*=\min\{i:l_i<N_i\}.
$$
$i<i_*$ 时在该层以 $b_i=\lfloor l_i/N_i\rfloor$ 为步长用[有孔壳 (1)](../report/cut.md#一道壳)。由于 $u$ 周围的孔在每座 $Q_{l_i}$ 上的 $b_i$ 覆盖数至多 $C(s/l_i)^{\epsilon_0}N_i^d$，坏中心也至多是这一数量级。这里 $N$ 取大，检查的固定扩大盒都留在 $Q_{l_i}$ 内。好中心的十二倍盒完整，根在其外，故小盒换端可直接用纪录 $A$。十倍盒重数有界，得到
$$
   M_{l_i}
      \le C N_i^3 A\,G_p(u,F_{l_i})/a_{l_i}
               + C(s/l_i)^{\epsilon_0}N_i^{-\chi} M_{l_{i+1}} .
                                                                    \tag{3}
$$
第一项只用了 $a_{b_i}\gtrsim a_{l_i}$。若 $l_{i_*}\ge1$，终层用 $M_{l_{i_*}}\le1$ 和 $G_p(u,u)=1$，仍有 (3) 首项的上盖。因 $N\ge2$ 且可增大，有 $l_{i_*}\ge1$，例如取 $N\ge16$ 即可。第二项系数至多 $C N^{-\chi}$。先让 $\epsilon_0(1+6/\chi)<\epsilon$，再增大 $N$，代入第一式对 $i$ 作几何求和即得 (2)。各层只改硬壳，既有的 $p$ 不动。

## 前缀上所有固定比例的磁矩

写 $C^p_b$ 为余图加纵场 $b$ 的荷矩，不写 $p$ 表示首入前的原图。先给一个有限图比较。对任意带号表 $P$，根 $w$ 和纵场 $b\ge0$，有
$$
 \begin{split}
 m_b(w) C_b(P)&\le C_b(w+P)
          +\sum_{\ell\in P}G(w,\ell) C_b(P\setminus\ell),\\
 0\le\int [C_b(P)-C^{p_{\rm end}}_b(P)]\,d\mu_{wb,b}
      &\le\sum_{\ell\in P}G(w,\ell) C_b(P\setminus\ell).
 \end{split}                                                        \tag{4}
$$
$P\setminus\ell$ 去掉对应带号标签，$G$ 忽略其符号，$p_{\rm end}$ 为整路后余振幅。各标签可各自按非负权线性求和。由 Ginibre，左上项至多为 $[C_b(w+P)+C_b(-w+P)]/2$。两项中 $w$ 接至场的贡献相同，均为 $\int C^{p_{\rm end}}_b(P)d\mu_{wb,b}$。其余配偶必须直连异号标签，先读该路，所付两倍横向核撤场后至多 $G(w,\ell)$，其余荷矩由 Ginibre 恢复。由[同场实际配偶](../marked/aperture.md#取阶及其实际配对)即得两行。删掉部分时间的损失也由第二行上盖。

固定 $K$，另给任意有限个固定比例 $R/s$，$R\le r$，置 $t=\lfloor R/K\rfloor$。$U_t,V_R$ 均以随机 $u$ 为原点。对上述所有比例，可在 (2) 的事件中选同一份记录，使
$$
    \frac{C^p_0(jU_t-jV_R)}{a_t^j a_R^j}
       \ge P_j(K)-C_{j,K}g_s/g_R-o(1).
                                                                    \tag{5}
$$
这里 $o(1)$ 先在全部比例固定时随纪录 $s\to\infty$，系数 $C_{j,K}$ 不依赖比例清单。为证，令 $D$ 为 $Q_{5s}\setminus Q_{3s}$ 的均匀概率。对 $jD-jD$ 用 (4) 第二行，根 $x$，场 $h$。每个剩余的 $2j-1$ 腿矩至多 $C_j a_s^{2j-1}$，由[有场复 Wick 与一臂](../marked/aperture.md#取阶及其实际配对)和体积求和。又 $G(x,D)\lesssim a_s m/A$，故按整路归一后，$2j$ 腿矩下降的期望至多 $C_j a_s^{2j}/A$。每一项的差都非负，固定比例的两窗密度均由 $D$ 乘固定常数上盖。这允许事后选 $u$，也允许只取前缀。与 (2) 同时选取时可使各窗的归一差都为 $o(1)$。

初图带场矩至少是其零场矩，后者与全格零场矩之差至多 $C_{j,K}g_s g_R^{j-1}$。事实上保留全格中所有明路都留在完整邻域的项，删弱外部后这些项只增。对离开邻域的项指定一对先读，其出界质量至多 $C g_s$，其余 $j-1$ 对按普通 Wick 求和，见[从全格退到内盒](../marked/shift.md)。另一方面，[两枚明腿接至背景场 (3)](../../large-charge/cavitymoment.md#从撤场图回到零场)给
$$
       0\le C^p_h(jU_t-jV_R)-C^p_0(jU_t-jV_R)
                   \le C_{j,K} g_s g_R^{j-1},
$$
因为每处的原场磁化被距离 $\asymp s$ 的全正一臂上盖，剩余标签再用有场 Wick。这就证明 (5)。

## 另放一圈终场

在同一份 $p$ 图上，将原场完全撤掉，改为只在 $\partial Q_R$ 上全钉正。下标 $R$ 表这份新场。对 $P=jU_t-jV_R$、$w=u$ 用 (4) 首行，将新场由有限强度送硬。由于 $C^p_R(P)\ge C^p_0(P)$，有
$$
          M_R C^p_0(P)
             \le C^p_R(u+P)+o(M a_t^j a_R^j).
                                                                    \tag{6}
$$
确实对每个固定比例，$G_p(u,U_t)+G_p(u,V_R)=o(M a_R)$，由 (2) 第一式及对 $F_R$ 的密度比较即可。其余 $2j-1$ 腿在新壳内均离壳固定正倍 $R$，由全正一臂和复 Wick 付 $C_{j,K}a_R^{2j-1}$。只有这项误差允许任意依赖 $K$。

对主项用
$$
       C^p_R(u+P)
         \le C_j M_t\, a_t^j a_R^j\,
                         W_{j+1}(8t,\lfloor R/2\rfloor).            \tag{7}
$$
先把 $z_u$ 预测到 $\partial Q_t$，模至多 $M_t$，仍带一荷。$U_t$ 在壳外而在 $Q_{8t}$ 内。给定 $\partial Q_{\lfloor R/2\rfloor}$ 时，$V_R$ 已在外侧。按[共同转角 (2)](../wire.md#两张角表的共同转角)的有限图部分，内侧净荷为 $j+1$，环内削弱在去相位后可用 Ginibre 补满。留下的绝对矩只须在新壳的真概率中平均，以 Cauchy 分开两窗。对每个窗的 $2j$ 阶绝对矩，按有场复 Wick 界分别付 $C_j a_t^{2j}$ 和 $C_j a_R^{2j}$。这里使用 $U_t$ 自己的二点行和，故 (7) 常数不依赖 $K$。

## 反复换壳

取 $P_j(K)>0$，固定 $\sigma<\lambda_{j+1}$ 为正数。先取 $L$ 充分大，使 $R_0=\lfloor s/L\rfloor\le r$，并使 (5) 中的 $C_{j,K}g_s/g_{R_0}$ 在大 $s$ 时小于 $P_j(K)/4$。对任意固定整数 $n$，取 $R_{i+1}=\lfloor R_i/K\rfloor$，直到 $i+1=n$。所有更小半径的同项也可压到 $P_j(K)/4$，只需用固定倍率的正规变化极限。$L$ 可独立于 $n$。

对 $R=R_i,t=R_{i+1}$，(5)–(7) 在同一份记录上给
$$
       M_{R_i} P_j(K)
             \le C_{j,\sigma} K^{-\sigma} M_{R_{i+1}} ,
$$
这里先固定 $n$ 后取 $s$ 充分大，以 $M\le M_{R_i}$ 吸收误差。各项相乘，再由 (2) 得
$$
       P_j(K)^n
        \le (C_{j,\sigma} K^{-\sigma})^n
              C_\epsilon (2 L K^n)^{2-\Delta+\epsilon}.
$$
取 $n$ 次根，先送 $n\to\infty$，再令 $\epsilon\downarrow0$，就有 (1)。在同一份前缀上重设终场才可让相邻两层的根磁化相消。全格矩只用固定倍率收敛，未把它换成随格距增长的倍率上的一致收敛。
