# 高分量首达只需控制混合径向导数的一个尾矩

**研究推导，待复核。** 取固定有限整数 $N\ge5$。[四壳稿](../planes/amplitude.md#严格指数所剩的假设)使用异点导数与二荷的逐表比较。下面给出较弱的充分条件。正部只需在异窗两臂的同表律下估计，负部在同窗两条不交臂上估计，且后者一律可以删掉距离小于 $R^{3/20}$ 的点对。尾矩假设本身尚未证得，结论涉及盒和增长，尚未证明非高斯性。

## 记号与结果

沿用[模型和判据](../response/README.md#模型和判据)、[首达两窗及极限次序](../response/bridge.md#假设和桥的质量)。三维零场最近邻铁磁单位球面，取偶周期磁化率阈值 $\beta_*$ 的指定周期极限态，不用自发磁化起点。记 $z=s^1+\mathrm i s^2$，$G(i,j)=\langle z_i\bar z_j\rangle$，$X_R=\sum_{|i|\le R}G(0,i)$，$a^2=X_R/R^3$，$x=\limsup\log X_R/\log R$，距离用最大模。取无穷多次宽二荷纪录，在 $\pm R e_1$ 附近各取小概率窗除以 $a$，负侧为 $w$，正侧为 $f$。在充分大偶周期图上先固定 $R$，取热力学上、下极限，最后才让 $R$ 增大。

固定 $0<\delta\le 1/5$，欲排除 $x\le1+\delta^2/150$。在此反设下，取 $\varepsilon$ 略大于 $\delta^2/150$，置
$$
 \lambda=2-\varepsilon,\qquad A=R^{1+\varepsilon},\qquad
 \tau=\delta/5 .
$$
在所用固定倍数盒上 $G(i,j)\lesssim(1+|i-j|)^{-\lambda}$，$G(w,i),G(f,i)\lesssim a$，$R^3a^2\lesssim A$。用 $(u,v)=(w,f)$ 或 $(w,w)$，记 $\Pi^{uv}_{ij}$ 为[同表两臂](../response/all.md#两臂以后的二荷矩)从 $u,v$ 到 $i,j$ 的未归一测度。两臂均含末停留，扣除两臂实际占时后余下的平方半径为 $q$。记
$$
 \begin{split}
 r=q_iq_j,\quad g=G_q(i,j),\quad U=K_{2,q}(i,j)/r^2,\qquad
 V=\partial_{q_i}\partial_{q_j}\log H(q),\\
 H(q)=Z(q)\prod_h q_h^{N/2-1},\qquad
 [F]_{uv,L}=\frac1{A L^3}
   \sum_{\substack{i,j\in Q_{C_1R}\\L\le|i-j|<2L}}\int F\,d\Pi^{uv}_{ij}.
 \end{split}
$$
$G_q,K_{2,q}$ 分别是含实际半径的一荷、二荷二点，$Z$ 为方向配分，$C_1$ 为首达稿固定留盒常数，$L\ge1$ 二进。$V_\pm=(\pm V)_+$。令 $\mathcal B$ 表两臂留盒、顶点集不交且 $B(t,s)\le1$，其中 $B(t,s)$ 按[两路首个公共点以前](../response/bridge.md#两条路在首次公共点以前)在两个末时刻的左下矩形内按当时余表积分 $V_-$。

**尾矩判据。** 若沿上述无穷多个 $R$、所有 $L$，对某个固定常数 $C_0>0$ 及上述略大的 $\varepsilon$ 有
$$
 \begin{gathered}
 \theta=\tfrac34(1+\delta),\qquad
 T=C_0\max\{L^{-2-\delta},U^\theta\},\\
 \boxed{\quad
 [V_+^{4/3}\mathbf1_{\{V_+>T\}}]_{wf,L}
 +\mathbf1_{\{L\ge R^{3/20}\}}
 [(r V_-)^{4/3}\mathbf1_{\{V_->T\}}\mathbf1_{\mathcal B}]_{ww,L}
       \lesssim L^{-4-\delta},
 \quad}                                                         \tag{1}
 \end{gathered}
$$
则反设不成立，即 $x>1+\delta^2/150$。这里方括号取热力学上极限。特别，若逐表有 $|V|\lesssim U^\alpha$，任一 $\alpha>3/4$ 就足以推出 $x>1$。确实取 $\delta$ 使 $\theta\le\alpha$，在 $U\le1$ 时使用该界，$U>1$ 时用下文的常数界。

## 无条件的近端控制

在所有正余表上，对异点有
$$
             |V|\lesssim1,\qquad r|V|\lesssim g/\sqrt r .          \tag{2}
$$
第一式先移除两点的关联边，留下两点独立均匀方向，把所有移除的边作用指数展开后对两点积分。关于 $\sqrt{q_i},\sqrt{q_j}$ 分别是偶级数，在复模长至多二处绝对和有统一界，故关于 $q_i,q_j$ 的一阶及混合导数在单位区间有统一界。原比值在实区间有正下界，因为只涉及有界多个有界作用项。径向幂不贡献异点导数。

写 $\sigma_h$ 为单位方向，在边强 $\beta_*\sqrt{q_iq_u}$ 的方向图上记 $\Gamma(i,b)=\langle\sigma_i^1\sigma_b^1\rangle$。邻点有
$$
          \Gamma(i,b)\gtrsim\sqrt{q_i q_u}\,\Gamma(u,b).
$$
实为[移动单个实标签](../../twoplane/current.md#移动单个实标签)保留边强的形式。给定分量绝对值 $a_h=|\sigma_h^1|$ 等，第一轴符号为零场铁磁 Ising。用 Griffiths 乘积下界及单边下界，把 $u$ 移到 $i$ 至少留下因子 $c\sqrt{q_i q_u}a_i^2$。按[径向导数中的实色展开](../../slow/variation.md#径向导数)，在旧标签权下给定边数，$a_i^2$ 的平均至少为 $1/(N+d_i)$，$d_i$ 为包括标签的总次数。给定绝对值和各边各色奇偶，边数为有界参数的条件 Poisson，故 $d_i$ 有统一一阶矩。由 Jensen 即得该移动界。

若 $i,j$ 不相邻，$rV$ 是各 $u\sim i,v\sim j$ 上
$$
 \tfrac14\beta_*^2\sqrt{q_iq_u q_jq_v}
        \operatorname{Cov}(\sigma_i\cdot\sigma_u,\sigma_j\cdot\sigma_v)
$$
之和。由[能量协方差 (2)](../../../os/vector/energy.md#两轴与能量)，协方差的模至多为两边间四个方向二点之和乘常数，端点有重合时用对角二点与有界性即可。把每个二点的两端移至 $i,j$，前面的根号恰够支付，故得 $C\Gamma(i,j)=C g/(2\sqrt r)$ 的上界。若 $i,j$ 相邻，单次移动给 $\Gamma(i,j)\gtrsim\sqrt r$，再用常数界。这证完 (2)。

## 由二荷矩删去门槛以内的部分

方括号测度质量有统一上界。由[两臂以后的二荷矩证明](../response/all.md#两臂以后的二荷矩)中 $(m,t)=(1,0),(2,2)$ 的比较和[四壳稿的逆幂矩](../planes/amplitude.md#全部游程档)，两种窗都满足
$$
 [g]\lesssim L^{-\lambda},\qquad
 [U]\lesssim L^{-2\lambda},\qquad
 [U^{5/2}]\lesssim L^{-3\lambda}.
$$
这是逐对界乘 $O(R^3L^3)$ 再除以 $A L^3$。于是
$$
        [U^{4\theta/3}]=[U^{1+\delta}]
              \lesssim L^{-\lambda(2+2\delta/3)}
              \lesssim L^{-4-\delta}.
$$
分别令
$$
 Z_+=V_+\mathbf1_{\{V_+>C_0L^{-2-\delta}\}},\qquad
 Z_-=r V_-\mathbf1_{\{V_->C_0L^{-2-\delta}\}}\mathbf1_{\mathcal B}.
$$
在 $V_\pm\le T$ 时以上插值适用，在 $V_\pm>T$ 时用 (1)。再由 (2)，
$$
 [Z_+^p]_{wf,L}\lesssim L^{-4-\delta},\quad p=(4+\delta)/3,\qquad
 [Z_-^{4/3}]_{ww,L}\lesssim L^{-4-\delta}
                   \quad(L\ge R^{3/20}).                          \tag{3}
$$
第一式对全部 $L$ 成立。

## 正部与首达下界

按[留段首达](../response/bridge.md#留出一段路后的四阶矩)，记 $S_R$ 为留盒末步首达桥质量的平方对目标点求和，$L_m$ 为前后两外段同表密度与独立密度之比的对数，中间留出首次走到离首达点距离 $m$ 的路。按[两外段积分](../../stair/outer.md#先扣两外段)同点贡献非正。对两处异点标记之间离 $i$ 最远距离在 $[D,2D)$ 的游程，令 $R_q$ 为从 $i$ 到 $j$ 走到距离至少 $D$ 的余图普通桥质量。由[四壳稿 (1)](../planes/amplitude.md#同表两臂下远游的四阶矩)及其后的一阶矩，
$$
      [R_q]_{wf,L}\lesssim D^{-2+2\varepsilon},\qquad
      [R_q^4]_{wf,L}\lesssim D^{-4+6\varepsilon}
                          \qquad (L\le D).
$$
在 $D<32L$ 时改用 $R_q\le g$ 和 $g^4\le r K_{2,q}\le U$。于是
$$
 \begin{aligned}
 D L^3 [R_q(V_+-Z_+)]_{wf,L}
        &\lesssim D^{-1+2\varepsilon}L^{1-\delta},\\
 D L^3 [R_q Z_+]_{wf,L}
        &\lesssim D^{-1+4/(3p)+2\varepsilon} L^{3-(4+\delta)/p}
          =D^{-\delta/(4+\delta)+2\varepsilon}.
 \end{aligned}
$$
第二行用 (3) 及 Hölder，$p'=p/(p-1)\le4$，在一阶与四阶之间插值得 $[R_q^{p'}]^{1/p'}\lesssim D^{-2+4/(3p)+2\varepsilon}$。两行对 $L\le D$ 二进求和至多 $C D^{-\tau}$，因为 $\delta/(4+\delta)-2\varepsilon>\tau$。

按[对高度求和](../excursion.md#对高度求和)，游程至少横跨 $m/2$，所用高度数至多 $C D$，按高度平均后还余 $A/R=R^\varepsilon$。故 $L_m>1$ 的质量按高度平均至多 $C R^\varepsilon m^{-\tau}$。取 $m=\lceil C_2 R^{\varepsilon/\tau}\rceil$，$C_2$ 充分大，留盒首达正质量成立。由[任意分量的首达四阶矩](../response/all.md#首达下界中的另一个四阶矩)和首达稿 (3) 后的 Hölder 得
$$
        S_R\gtrsim R^{1-(5/3+(8+4\varepsilon)/(3\tau))\varepsilon}.
                                                                    \tag{4}
$$

## 负部与首达上界

沿用[先求和终点](../response/bridge.md#先求和终点再保留最高层)的分解。两条同终点的独立首达路，在首次公共点前的整个矩形负部积分 $B_*\le1$ 时，按原稿取 $K=R^{1/5}$，代价至多
$$
       C A K^{3-2\lambda}+C_\zeta R^{\varepsilon+\zeta}K^4 .
$$
下文 $\lesssim_*$ 表允许损失任意小幂 $C_\zeta R^\zeta$。若 $B_*>1$，在 $B(t,s)\le1$ 处积分负部已能收足一。两前缀在 $i,j$ 处切开，对 $1+|i-y|,1+|j-y|$ 分二进档 $d\le D$，反向情形同理，$L\le4D$。$\mathcal E$ 表对该 $L$ 档 $i,j$ 求和的独立 $\mu_{wi}\otimes\mu_{wj}$ 积分，$p_i,p'_j$ 分别为两条路各自余表在末点的平方半径。用候选终点集 $E$ 及
$$
 M=\sum_{y\in E}\frac{G_p(i,y)}{p_i}\frac{G_{p'}(j,y)}{p'_j},
 \qquad W=rV_- \mathbf1_{\mathcal B}\mathbf1_{\{\exists y\in E:
        \text{两前缀最高层均不超过 }y_1\}} .
$$
$W$ 在不满足条件处直接置零。每档要界 $\mathcal E(WM)$。由[同终点两桥矩 (3)](../response/all.md#同一个终点集合)，
$$
         \mathcal EM\lesssim A L^3 D^{-1+2\varepsilon},\qquad
         \mathcal EM^4\lesssim A L^3 D^{6\varepsilon}.              \tag{5}
$$
在 $\mathcal B$ 上独立前缀换到同表至多花 $e$。

**小间距。** $L<R^{3/20}$。若 $D\ge R^{1/2}$，仅用 $W\lesssim1$ 及 (5) 第一式即得 $C R^{19/20+2\varepsilon}$。若 $D<R^{1/2}$，由 (2) 及[最高层估计 (7)](../response/bridge.md#先求和终点再保留最高层)的证明，取 $P_0=16R^{1/2}$，有
$$
 \mathcal E W
  \lesssim_* P_0 R^\varepsilon L^{1+\varepsilon}
           + A L^3 P_0^{2-2\lambda}
  \lesssim_* R^{1/2+\varepsilon} L^{1+\varepsilon}.
$$
这里对 $W$ 本身使用 $g/\sqrt r$。换同表后插入 $g$，在中段留在 $P_0$ 盒时，第一枚标记在全路最高层下 $O(P_0)$ 层内，第二枚在第一枚的 $2L$ 盒内。前缀不交使两处逆平方根各可按一侧积分，代价至多两倍，故原稿 (5) 给第一项。中段出盒时在离 $i$ 距离 $\asymp P_0$ 的壳删一步，至多 $C P_0^3$ 种，除以至少 $c P_0$ 步的重数，每对标记和壳边的含逆幂积分由原稿删步论证至多 $C a^2 P_0^{-2\lambda}$，得第二项。于是
$$
   \mathcal E(WM)\lesssim(\mathcal E W)^{3/4}(\mathcal E M^4)^{1/4}
      \lesssim_* R^{5/8+5\varepsilon/2} L^{3/2+3\varepsilon/4}
      \lesssim_* R^{17/20+3\varepsilon}.
$$

**大间距。** $L\ge R^{3/20}$。在 $V_-\le C_0 L^{-2-\delta}$ 时由 (5) 直接得
$$
          C A L^{1-\delta} D^{-1+2\varepsilon}
             \lesssim R^{1+3\varepsilon-3\delta/20}.
$$
剩余部分由 Hölder、换同表及 (3) 至多
$$
    C(A L^3[Z_-^{4/3}]_{ww,L})^{3/4}(\mathcal EM^4)^{1/4}
           \lesssim A D^{3\varepsilon/2} L^{-3\delta/4}
           \lesssim R^{1+5\varepsilon/2-9\delta/80}.
$$
求和三种二进档只损失对数，故
$$
                 S_R\lesssim_* R^{1+3\varepsilon-9\delta/80}.
$$
这与 (4) 矛盾，因为在 $\varepsilon=\delta^2/150$ 时
$$
 \left(\tfrac{14}3+\tfrac{8+4\varepsilon}{3\tau}\right)
           \varepsilon < \tfrac{9\delta}{80},
$$
且稍增 $\varepsilon$ 仍成立。至此证完尾矩判据。

特别地，若 $x=1$，则任取上述固定 $\delta,C_0$ 和足够接近 $\delta^2/150$ 的稍大 $\varepsilon$，(1) 左边乘 $L^{4+\delta}$ 的上确界不能沿宽纪录保持有界。由 (2) 和方括号的质量界，导致此事的 $L$ 必须无界。现有的单次方向二点比较 (2) 尚不能排除这种远距离费用。
