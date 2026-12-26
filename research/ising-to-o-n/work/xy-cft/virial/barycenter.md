# 真二荷终点的混合逼近两条同图臂的近端记录

**研究推导，待复核。** 三维零场最近邻自由 XY，$\beta_\chi$。取[联合纪录](slope.md)的二进母尺度 $R$。从 $x$ 发出的两枚同号标签都读至首次到达 $x+\partial Q_h$，$1\le h\ll R$，不读当次停留，不预读配偶。保存两条步列和全部已读份额。写 $Z$ 为两个正出口标签的和，$d\alpha$ 为未归一传递权，$p$ 为当前点振幅，$C^p$ 包括各外腿真实振幅。

令 $g$ 为概率窗，支持在距 $x$ 为 $[cR,CR]$ 的壳内，点值至多 $C R^{-3}$，相邻点差至多 $C R^{-4}$。以 $Q=y+y'$ 记两枚按 $g$ 独立取样的标签。母尺度上的记录测度及其总量为
$$
     d\mu_R=\operatorname{av}_{Q} C^p(Z-Q)\,d\alpha,\quad
     m=\operatorname{av}_{Q} C(2x-Q)\lesssim M_R=a_R b_R .
$$
在 $h\ll s\ll R$ 的任意一批联合纪录 $s$ 上，取距 $x$ 在 $[c's,C's]$ 壳内的概率窗 $\pi_s$，点值至多 $C's^{-3}$，相邻点差至多 $C's^{-4}$。允许 $\pi_s$ 支于此壳内任一固定小比例的盒。取真二荷终点的概率律

$$
        d\nu_s=L_s^{-1}\operatorname{av}_{z\sim\pi_s}
                        C^p(Z-2z)\,d\alpha,\qquad
        L_s=\operatorname{av}_{z\sim\pi_s} K(z-x)\asymp b_s^2 .
$$
给定任意概率权 $\lambda_s$，$\nu=\sum_s\lambda_s\nu_s$，取[同壳范数 (1)](meridian.md)的 $H_s,w_s$。置
$$
      \mathcal D=\sum_s\lambda_s^2 (H_s/w_s)^2
          +\sum_s\lambda_s\left[
                     \frac{s}{R}+\left(\frac R s\right)^3
                                            \sqrt{\frac h R}\right].
$$
对每个前缀事件 $E$，
$$
 \boxed{\begin{aligned}
       |\mu_R(E)-m\nu(E)|
          &\le C\sqrt{M_R\mu_R(E)\mathcal D}+ C M_R\mathcal D ,\\
       \mu_R(E)&\le 2m\nu(E)+C M_R\mathcal D .
 \end{aligned}}                                                       \tag{1}
$$
这允许两条臂之间任意早期相交，不用真场的分隔假设。精度受可用的 $(w_s/H_s)^2$ 之和限制。若在一段 $I$ 内取 $\lambda_s$ 正比于这个数，第一项为其总和的倒数。第二项要求壳和母尺度相距不宜过大。

## 一处小孔的平均损失

两个出口和所有其它标签都在可能受改动的域外，故从两个活动端[同时恢复](../amplitude/shadow.md#两根活动腿)给
$$
                    \int C^p(Z-A)\,d\alpha=C(2x-A)
$$

对 $A=Q,2z$ 成立。这里两枚编号正端各自必先走到内出口，故先读哪一根都可。相同恢复用于其它外标签时也可只取上界。固定半径取自由极限，内盒的路长截断可按[前缀上的两个平方](../amplitude/first.md#前缀上的两个平方)由有限格点的有源边重数矩撤去。所有真二荷标签均按两枚普通端处理。

$C^p(2z-Q)$ 至多为 $C(2z-Q)$，至少为从 $z$ 出发的同图两臂均避开 $x+Q_h$ 的原质量，因为保留这种步列后削弱只会增加权重。故任取这样的 $p$，甚至将每一对 $z,Q$ 内的损失换成对 $p$ 的上确界，
$$
    \operatorname{av}_{z,Q}\sup_p
                    [C(2z-Q)-C^p(2z-Q)]
         \lesssim M_R (R/s)^3\sqrt{h/R}.                            \tag{2}
$$
确实[一步时间切口](../drift/triangle.md#两处时间切口)将这两臂接为 $y\to y'$ 的普通桥，至多差固定标签系数。记此桥未归一测度为 $\mu_{gg}$，实际时间为 $T$，$U=x+Q_{C's}$。左端至多为
$$
         C s^{-3} \int T(U)\mathbf1_{\{\gamma\cap(x+Q_h)
                                            \ne\varnothing\}}\,d\mu_{gg}.
$$
命中质量至多 $C a_R h/R$，由[小盒命中 (1)](../../non-gaussianity/transport/box.md)。

时间二次矩至多 $C a_R(R^3 b_R)^2$，用[体窗的计算 (4)](../axis/marked.md#体窗的停后小集)中的分格，那里以 $M$ 记的上界直接用 $R^3 b_R$。确实此处只用 $U$ 内的标记与两端相隔固定比例 $R$，以 $\rho_0>3-\alpha$ 作分格时有 $B(l)\lesssim b_R(R/l)^{\rho_0}$，高次矩阶数取到 $n(3-\rho_0)>6$ 即可。两枚端点接近时仍在 $g\otimes g$ 下平均，费用 $\operatorname{av} a_{1\vee |y-y'|}\lesssim a_R$。Cauchy 得 (2)。另由窗的相邻差及[远端上界 (2)](../drift/occupation.md#本地数据)
$$
            \operatorname{av}_Q C(2z-Q)=m+O(M_R s/R) .              \tag{3}
$$

## 不同壳的真中介

取同一批中的 $s\ll t$，$w\sim\pi_t$，$z\sim\pi_s$。有
$$
      C(2x+Q-2z-2w)
             =K(x-z) C(Q-2w)+O\big(M_R b_s^2 a_t/a_s\big).
                                                                    \tag{4}
$$
用[两处窄团的交换 (2)–(3)](../pole/interval.md#四个窄团的相对误差)，$P=2x,T=2z,S=2w$。这里 $Q$ 的两腿无需接近。记 $F(A,B)=C(A-B)$。各项所需上界为

$$
 \begin{aligned}
     F(P,z+w)&\lesssim a_t b_s,\quad
     F(T,x+y)\lesssim a_R b_s,\quad F(S,x+y)\lesssim a_R b_t,\\
     F(Q,T)+F(Q,S)&\lesssim M_R,\qquad
     F(Q,z+w)\lesssim M_R\Theta_t .
 \end{aligned}
$$
前四项均是[单远端界](../drift/occupation.md#本地数据)，最后一项用 $t$ 单段[裂腿 (4)](../pole/split.md#二荷纪录处的一段)，因为 $\Theta_t/\Theta_R$ 充分小。写 $B=C(x+y-z-w)=G_{xz}G_{yw}+O(a_R a_t)$。在所引交换的记号下得
$$
 \begin{aligned}
   J_1&=F(Q,S) B/G_{yw}+O(M_R a_t),\\
   J_2&=K(x-z) B/G_{xz}+O(a_R b_s^2 a_t/a_s),\\
   J_3&\lesssim M_R b_s\Theta_t,\qquad
   J_4\lesssim a_R b_s b_t .
 \end{aligned}
$$
用到了 $\Theta_s\le\Theta_t$。代回 $|BC(P+Q-T-S)-J_1J_2|\le J_3J_4$ 即为 (4)。固定 $z$ 后，平移 $\pi_t$ 并按相邻差求和，另有
$$
               \operatorname{av}_{w} K(z-w)
                           = L_t+ O((s/t)b_t^2).
$$

## 在前缀上积分的 Gram 矩阵

在每份固定的 $p,Z,Q$ 上用[有限图内积 (1)](../pole/gram.md#有限图内积)，取
$$
        e=N_{Z-Q},\qquad
        V_s=L_s^{-1}\operatorname{av}_{z\sim\pi_s}N_{Z+Q-4z}.
$$
$N$ 表按所示散度计的定向数，内积使用这张余图的耦合。以下内积还包括 $d\alpha$ 和端窗 $Q$ 的积分。事实上只需这些 Gram 项的正半定性，故可先在有限图算，再按固定 $p,Z,Q$ 的有限个磁矩取极限。乘以 $\mathbf1_E$ 指只在所选前缀上取内积。
$$
 \begin{aligned}
  (e,\mathbf1_E e)&=\mu_R(E),\\
  (e,\mathbf1_E V_s)&=L_s^{-1}\operatorname{av}_{z,Q}
             \int_E C^p(Z-2z) C^p(2z-Q)\,d\alpha,\\
  (V_s,V_t)&=(L_s L_t)^{-1}\operatorname{av}_{z,w,Q}
             \int C^p(2z-2w) C^p(Z+Q-2z-2w)\,d\alpha .
 \end{aligned}
$$
第二行中用 (2)、(3) 及 $\int C^p(Z-2z)d\alpha=K(x-z)\lesssim L_s$，
$$
             (e,\mathbf1_E V_s)=m\nu_s(E)
                     + O\left(M_R\left[s/R+(R/s)^3\sqrt{h/R}\right]\right).
$$

第三行中第一因子上盖为 $K(z-w)$，另一因子恢复 $Z$ 为 $2x$。同壳时用[真中介范数 (1)](meridian.md)，异壳相隔足够远时用 (4)、(3)，得
$$
 \begin{aligned}
       \|V_s\|^2&\lesssim M_R (H_s/w_s)^2,\\
       (V_s,V_t)&\le m+C M_R(s/t+t/R)
                       \qquad(s\ll t).
 \end{aligned}
$$
用 Cauchy 处理相距有界的尺度，$\sum_{s<t}\lambda_s\lambda_t s/t\lesssim\sum_s\lambda_s^2$。所以 $V=\sum_s\lambda_s V_s$ 满足
$$
                        \|e-V\|^2\lesssim M_R\mathcal D .
$$
最后在 $(\mathbf1_E e,e-V)$ 上用 Cauchy，再用第二行的近似式，就给出 (1)。此处第二份图仅通过磁矩出现，无需在两张定向表之间同时给出同一套步列。
