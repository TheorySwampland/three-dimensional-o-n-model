# 只给临界磁输入时的实际温度和质量幂律

**条件定理，研究推导待复核。** 三维零场最近邻自由 XY 在 $\beta_c=\beta_\chi$。假设**非零全格距磁极限、磁共形律、标准柱曲率一致有界及单盒恢复 (P)**，未给出这些前提的联合证明。内部单态最低非真空能量 $d$ 无需先给上界，取[真实热键单位](floor.md)
$$
     p_R^2=\operatorname{Cov}_c(E_{(0,e_1)},E_{(Re_2,Re_2+e_1)}),
       \quad T_R=R^3p_R,\qquad v_R^2=X_R/R^3,\qquad y=3-d>1/4 .
$$
令 $b_R(t)=\beta_c-t/T_R$，正向三种键各降同一份量。则沿**全部整数 $R$**，对每个 $t\ge0$，包括任意移动的 $t_R\to t$，有

* 实际磁场按临界单位 $v_R$ 有极限 $\Phi_t$，保留全部互离核及重叠磁窗。对 $\lambda>0$，
  $$
      \Phi_t(\lambda\,\cdot)\ \overset{\rm law}=\
                            \lambda^{-\Delta}\Phi_{t\lambda^y}.
  $$
  任一对非负非零同色紧支光滑磁窗在 $t>0$ 时的配对严格小于临界。不同 $t$ 的场律不同。
* 存在 $0\le M<\infty$，使原格轴质量、可见磁谱底及法向、切向原流的分离二点谱底满足
  $$
         \boxed{\quad
           \lim_R R m_{\rm ax}(b_R(t))=\mathfrak m(t)=Mt^{1/y},
        \qquad M_\Phi(t)=\mathfrak m(t),\qquad
           M_{j,\parallel}(t)=M_{j,\perp}(t)=2\mathfrak m(t).
                 \quad}                                             \tag{1}
  $$
  流的结论适用于每个共同聚点。这里尚不由本页推出 $d\ge2$ 时真实热态的流核唯一。
* 记 $G_t$ 为点积磁二点，$\chi_t=\int G_t$，$\Psi_t(H)$ 为原格齐次场 $H/(R^3v_R)$ 的磁增压乘 $R^3$ 的极限，$\mathcal A_t$ 为其在零场的解析半径，非解析时取零。则[热律 (2)](law.md#结论)的磁增压、磁化率和李杨边结论仍成立。特别
  $$
                   M>0\ \Longleftrightarrow\
             \chi_1<\infty\ \Longleftrightarrow\ \mathcal A_1>0 .
  $$
  若 $M>0$，原格 $\tau\downarrow0$ 时 $\xi=1/m_{\rm ax}(\beta_c-\tau)$ 满足 $\tau T_{\lfloor\xi\rfloor}\to M^{-y}$，质量是指数 $1/y$ 的正规变化函数。若 $M=0$，同一乘积趋于正无穷。

这里仍不能确定 $M$ 是否严格正。没有把[旧热律](law.md)中关于所有流接触、温度高阶导数和原格质量导数的其余结论自动移到 $d\ge2$。下文只需[临界小团的热级数](cumulant.md)及[实分母](positive.md)，不使用全空间真实温度下的局部热导数。

## 先得磁场和质量上界

在任意有界紧支非正温表上，[非正温表的分母 (1)](positive.md)及[分子级数](cumulant.md)给出实际磁矩的全格距极限，允许所有表按体元弱收敛。对整空间有界非正温表，按[核外开迹 (4)](../thermal/hot.md#核外改变的开迹代价)，把温表截在物理半径 $D$ 内，任一固定紧支磁窗词的误差至多 $C/D$，只用临界一臂和 Wick。固定 $D$ 先求极限即可。临界 Wick 上盖传到 Schwartz 窗、紧性和矩确定性。实际齐次温度下，互离磁核由临界一臂预测、转移及分离解析图给紧性，也可直接用[多盒预测](../thermal/pair.md#用自由盒一阶范数预测多个标签)的纯磁部分。磁矩已唯一，故互离紧集上一致收敛。温表旋转协变由体元级数的临界互离核逐项给出，齐次时把截断盒同转即可。平移及平面反射正性在齐次列传递。

取 $S=\lfloor\lambda R\rfloor$ 给所述尺度律。由[热磁三点 (3)](positive.md#临界热磁三点)，任意非负非零同色磁窗二点，沿充分小的非零非正紧支热窗有严格下降，继续升温由 Ginibre。若两正剂量的场相同，按尺度律可把任何一正剂量乘固定比例 $<1$ 而不变。迭代至零，用温度连续性，与严格下降矛盾。

特别沿 $0\le t_R\le L$ 有
$$
                     Rm_{\rm ax}(b_R(t_R))\le C_L.                  \tag{2}
$$
取小而固定的 $\lambda>0$，在 $S$ 单位下的剂量属于零附近。由上述移动参数收敛与临界分离磁二点严格正，$S,2S$ 的实际轴值比有正下界。原格正转移给比值至多 $e^{-Sm_{\rm ax}}$ 即得。

## 不微分整张热背景的硬端比较

设 $r\le R$，$A=Q_r,\ B=\partial Q_{8r}$，在 $Q_{6r}\setminus Q_{2r}$ 取 $0\le w\le H/(r^3 v_r)$。对任一图 $J$，记 $F_J(w)$ 为 $w$ 存在时 $A,B$ 的全正混合压强，见[整格正场屏蔽](../current/screened.md)。先把全正换成有限非负场。写 $D_A,D_B$ 为加相应场后的增量。若 $b=b_R(t)$，则
$$
      \lim_{\rho\downarrow0}\limsup_{R\to\infty}
       \sup_{\substack{0\le t\le L,\ r\le\rho R\\ w\ {\rm 如上}}}
                         (F_b(w)-F_{\beta_c}(w))_+=0 .              \tag{3}
$$

为说明，固定 $D\gg1$，只在 $Q_{Dr}$ 内减键至 $b$。混合压强的误差至多 $C D^{-\gamma}$，某 $\gamma>0$，由[局部增量 (1)](../thermal/increment.md)对加 $A$ 用两次，带或不带 $B$，强度不进常数。此后用 $r$ 作格距分母，记 $f$ 为减键表，$f=-t T_r/T_R$ 于该区域，外面为零，故
$$
                \|f\|_\infty\le C L(r/R)^{3-a}
$$
其中 $a<3$ 如[累积量的选择](cumulant.md)。在这张紧支表上由 $u=0$ 到 $1$ 改变 $uf$，磁场 $w$ 不变。把非负表 $-f$ 分成有限份非负的 $h$，每份支在直径 $\le r/4$ 的格盒，因而对每份至少有一硬端 $E=A$ 或 $B$，距该份至少 $r$。用 $J=\beta_c+uf/T_r$，有
$$
   -D_A D_B\langle S(h)\rangle_{J,w}
      \le D_E\langle S(h)\rangle_{J,w}
      \le C_{D,H,L}\|h\|_\infty .                                   \tag{4}
$$
第一式用 Ginibre 丢掉加了另一端场时的非负增量，$S(h)$ 在 $r$ 单位中。第二式需要避免在整张实际图上直接插入热场。

的确，未加 $E$ 的一项有
$$
           \langle S(h)\rangle_{J,w}
                     = B'_r(uf;h)+O_{D,H,L}(\|h\|_\infty)
$$
由[实分母和复邻域](positive.md)，磁表取 $r^3 v_r w$。对于加了 $E$ 的一项，把 $uf$ 只保留在 $h$ 支撑的 $r/4$ 邻域，记为 $f'$。其余键恢复临界，均值只增。$f',h,w$ 都距硬端 $E$ 至少固定比例的 $r$，仍可用有远纵场的同一实分母和复邻域。故加端项至多
$$
               B'_r(f';h)+O_{D,H,L}(\|h\|_\infty).
$$
两个可能发散的一阶真空减项之差按[远槽比较 (2)](positive.md#两份温表的减项差)有界，得 (4)。这一步不需用热标和一枚磁腿的分离幂直接相加，也不用在硬端近处控制单键导数。

各份相加正是混合压强的 $u$ 导数。积分并送硬场，得
$$
               F_b(w)-F_{\beta_c}(w)
              \le C D^{-\gamma}+C_{D,H,L}(r/R)^{3-a}.
$$
此处 $D,H,L$ 固定后，估计先用于充分大的 $r$。有限个小 $r$ 对紧支减键直接用有界单键求和，$R\to\infty$ 时贡献趋零。令 $\rho\downarrow0$ 再送 $D$ 得 (3)。

## 原格质量不能对磁场不可见

在临界由[单盒恢复给真实角流投影取等](../../../ising-to-o-n/work/xy-cft/stress/singlebox.md)，用[流余量 (3)](../../../ising-to-o-n/work/xy-cft/smoothing/remainder.md#结论)的 $\delta=0$，再按[混合压强上盖](../thermal/increment.md#先加正项)，得到
$$
               \inf_{H<\infty}\limsup_{r\to\infty}
                         \inf_w F_{\beta_c}(w)=0.
$$
$w$ 的支撑、上限同 (3)，$v_r$ 与所引的轴单位可比。因此任意固定小门槛可先选 $H$，再选 $\rho>0$ 充分小，使 $r=\lfloor\rho R\rfloor$ 的实际 $F_b(w)$ 低于门槛。由 (2) 有 $r m\le C_0$，其中 $m=m_{\rm ax}(b)$。取[真实整格一次压强 (1)](../separation/full.md#只测实际温度的一次整格压强)所需的门槛，立即给出 $b<\beta_c$ 时的整层原子 $a(b)\ge c_L R^2 v_R^2$。

同一比较还给
$$
      \boxed{\qquad
       G_b(n e_1)\ge c_L v_R^2 (1+n/R)^{-2} e^{-mn}
                                           \qquad(n\ge R).\qquad}     \tag{5}
$$
说明二次幂的来源。以 $U_n$ 为时间位移 $n$ 时单端 $Q_r$ 钉正的最大磁化除以 $v_r$，$V_n$ 为两块 $Q_r$ 各接成自由角的点积对横移取上确界，$g_n=G_b(n e_1)$。从 $n\ge16r$ 起三列 $U_n,V_n,g_n/v_r^2$ 一致有界。按[两步去硬端 (7)–(8)](../separation/wall.md#任意距离的下界)，用整格的[一次单腿替换](../separation/full.md#只测实际温度的一次整格压强)，有
$$
             U_n\le C H\,\mathcal S(g/v_r^2)(n)+\eta\,\mathcal S U(n),
       \qquad V_n\le C H\,\mathcal S U(n)+\eta\,\mathcal S V(n),
                               \qquad n\ge300r ,
$$
$\mathcal S$ 是 $200r$ 内的最大值，$\eta$ 可按门槛选得足够小。以 $16r$ 为起点，$B_0=C_0+2$，
$$
          P_n=\max\{g_n/(C_1v_r^2), e^{-B_0(n/r-16)}\},
                       \qquad P_{16r}=1 .
$$
由对数凸性 $\mathcal S P\le e^{200B_0} P$。取 $\eta e^{200B_0}<1/2$，代入递推，先后对 $U_n$、$V_n$ 减去常数倍 $P_n$ 的正部取上确界，得 $V_n\le C H^2 P_n$。反向直接用[两只小盒的点积 (1)](../separation/wire-pole.md)，$V_n\ge c(r/n)^2 e^{-mn}$。当 $n/r$ 充分大时，$P_n$ 中第二项比所需下界小，故第一项给出二次幂；有界段由 $g_n$ 单调性补齐。固定 $\rho$ 后 $v_r\asymp v_R$，即得 (5)。门槛只需在选 $\rho$ 之前按 (2) 所给的 $C_0$ 选择。

若一条子列上 $Rm\to\mu$，(5) 及原格正转移给
$$
         c_L (1+x)^{-2}e^{-\mu x}\le G_t(x)
                 \le C x^{-2\Delta}e^{-\mu x/2}\qquad(x\ge1).
$$
上盖还可在固定的首段 $x=1$ 后用 $G_t(1)e^{-\mu(x-1)}$。故磁谱底恰为 $\mu$，由 $G_t$ 唯一决定，无需再取子列。取 $S=\lfloor\lambda R\rfloor$ 重新计算同一原温度，得 $\mathfrak m(t\lambda^y)=\lambda\mathfrak m(t)$，连续回零及 (1) 的磁质量部分随之成立。[单流实际阈值 (1)](../thermal/edge.md)只需柱界及 $Rm\to\mu$，故在每个流聚点上也有 (1)。若 $M>0$，以 $R=\lfloor\xi\rfloor$ 由两个固定剂量夹住单位质量，再按移动参数唯一性，得所列的 $\tau T_R$ 极限。$M=0$ 时对任何固定剂量同样夹逼得发散。与温差 $c\tau$ 在同一 $R$ 比较即可得正质量时的正规变化。

## 磁增压与李杨边

原格有限温差下的**磁增压**不含热真空项。用[留下间隙的平铺 (2)–(3)](../thermal/equation.md#留下间隙的平铺)，只需固定磁盒的指数矩收敛和柱界，即可先证 $\Psi_t$ 存在。具体，取格胞边长 $(m+k)R$，只在其中边长 $mR$ 的子胞加场，$\theta=(m/(m+k))^3$。若 $\Psi_R(H)$ 为该温度的齐次磁增压乘 $R^3$，$D_{m,R}(H)$ 为在实际齐次背景中仅加一份子胞场的对数配分比，则
$$
   m^{-3}D_{m,R}(H)\le\Psi_R(H)
     \le (m+k)^{-3}\left[D_{m,R}(H/\theta)+C(1+m/k)^3\right].
$$
取 $m=k=1$ 及 Wick 即得实紧集一致上界，故凸性给紧内区一致 Lipschitz 常数；左式同样给 $m^{-3}D_{m,R}$ 的一致 Lipschitz 界。对固定 $m,k$，子胞项收敛，再取 $k=\lceil m^{3/4}\rceil$ 送 $m$ 至无穷，两界同极限。按[小场读零频](../thermal/equation.md#从小场读出零频)，$\lim_{H\to0}2\Psi_t(H)/H^2=\chi_t/2$。临界齐次幂及所有正剂量的磁增压尺度律由 $S=\lfloor\lambda R\rfloor$ 换算即得。特别 $\Psi_t(H)\le C|H|^{3/(3-\Delta)}$。

由 (5)，$\mathfrak m(t)=0$ 时 $\chi_t=\infty$；正质量时由指数上盖有限。于是[沿任意移动温度](../mass/radius.md#沿任意移动温度)的证明逐步适用。其所需输入恰为刚得到的移动质量和磁增压、零质量时的无限磁化率、正质量时的[磁压强](../mass/field.md)及[端点谱权](../mass/packing.md)。特别后两项只用正的缩放质量上下界。故对 $y_h=3-\Delta$，$t>0$，
$$
 \begin{aligned}
         \Psi_t(H)&=t^{3/y}\Psi_1(Ht^{-y_h/y}),\\
         \lim_R R^3v_R\alpha_{b_R(t)}&=\mathcal A_t=t^{y_h/y}\mathcal A_1,\\
         \lim_R X_R/\chi(b_R(t))&=\chi_t^{-1}
                                 =t^{(3-2\Delta)/y}\chi_1^{-1}.
 \end{aligned}
$$
$t=0$ 时后二式的极限为零。全程没有跨胞求和未减除的临界热累积量。
