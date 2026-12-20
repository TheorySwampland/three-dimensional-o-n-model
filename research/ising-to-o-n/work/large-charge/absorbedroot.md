# 浅层吸收后的单端极限与局部源比

**研究稿，待复核。** 三维最近邻零场铁磁 XY，取自由磁化率阈值 $\beta_\chi$。不作四点 Wick 反设。写 $z_x=e^{\mathrm i\theta_x}$，$G(x)=\langle s_0\cdot s_x\rangle$，$g(r)=G(re_1)$，$X_R=\sum_{|x|\le R}G(x)$，$A_R=X_R/R^3$，距离用最大范数。自由有限图上的耦合记为 $J$，无限格上同一记号表示临界最近邻耦合。每次固定全部几何参数，先取自由盒穷竭，再送尺度至无穷。

## 结论

取 $u=0$，镜面为 $x_1=s=\lfloor R/4\rfloor$，内侧 $x_1<s$。用[单份真空折叠 (2)](../sector/fold.md)两次独立得到点参数 $t^1,t^2$，在面上及另一侧为零。置 $T_x=t^1_x t^2_x$，$J_T=\sqrt T J\sqrt T$，写 $G_T=G_{J_T}$。令 $\pi^T_{x,u}$ 为这个图上物理源 $x-u$ 的一份有向流的概率律，将 $x$ 平移回原点，坐标方向不变，流的出减入等于给定源。遇到 $G_T(x,u)=0$ 的项一律乘零。折叠图先在包含所用普通图的足够大反射对称自由盒中抽取。以下允许同时穷竭，箭头均指误差绝对值的自由盒上极限趋零。

设 $d\to\infty$，$d\le R/80$，
$$
 D=\{x:d/2\le s-x_1\le3d,\ \max(|x_2|,|x_3|)\le R\},\qquad
 B=g(\lfloor R/32\rfloor)d/R,\qquad
 \mathcal L(\Phi)=\frac1{|D|B}\sum_{x\in D}\mathbb E\Phi(x,T).
$$
令 $q$ 为未削弱的物理源 $0-v$ 在 $|v|\to\infty$ 的[单端极限](densityfree.md)。对任意固定有限组边的局部有向重数读数 $|f|\le1$，有
$$
 \boxed{\quad
     \mathcal L\big(G_T(x,u)(\pi^T_{x,u}f-q f)\big)\longrightarrow0 .
 \quad}                                                          \tag{1}
$$
收敛对这些 $f$ 一致，允许在计数上再施同一概率核。结论不要求各点的吸收质量有正下界。

令 $p\in[0,1]^{\mathbb Z^3}$ 在某个固定有限盒外为一，$pJp$ 表示边强乘两端因子。$p$ 用在 $J_T$ 上时将其原点平移至 $x$。有
$$
 \boxed{\quad
 H(p)=\lim_{|v|\to\infty}\frac{G_{pJp}(0,v)}{G(v)},\qquad
 \mathcal L\big(G_{pJ_Tp}(x,u)-H(p)G_T(x,u)\big)\longrightarrow0 .
 \quad}                                                          \tag{2}
$$
第一式的无限格分子分母都是未加吸收场的自由态二点。两极限对固定盒中全部 $p$ 一致。

更一般地，$C_J(P)$ 表示归一的整数荷 Fourier 矩，点名也记作一个正荷。令 $P$ 为固定的有限支撑净荷一的整数表，$\tau_x P$ 为平移 $x$ 后的荷表。则
$$
 \boxed{\begin{aligned}
 H_P(p)&=\lim_{|v|\to\infty} C_{pJp}(P-v)/G(v),\\
 \mathcal L\big(C_{pJ_Tp}(\tau_xP-u)-H_P(p)G_T(x,u)\big)&\longrightarrow0 .
 \end{aligned}}                                                  \tag{3}
$$
例如 $P=2\delta_0-\delta_t$，$t$ 是任意固定非零位移，$p=1$，令 $h_\infty(t)=\lim_{|v|\to\infty} C_J(2\cdot0-t-v)/(G(t)G(v))$，则
$$
 \mathcal L\big(\langle z_x^2\bar z_u\bar z_{x+t}\rangle_{J_T}\big)
       = h_\infty(t)G(t)\mathcal L(G_T(x,u))+o(1).
$$
全部常数只依赖模型、固定测试盒与所选荷表。以上每一式也允许把 $D$ 换成距原层有界的固定平移，或将深度区间改成 $[d,2d)$，横向两个区间改成 $[-s,s]$。证明只用这些区域的固定平移相对边界误差趋零。

## 层平均的平移

对 $x\in D$ 及其任何固定宽度的邻域，有
$$
                   \mathbb E G_T(x,u)\lesssim B                     \tag{4}
$$
在自由盒上极限成立，同样适用于只保留一份吸收参数。事实上，按普通开迹的首步和末步切开，去掉余段的额外削弱，得
$$
 G_T(x,u)\le C\sum_{z\sim x,w\sim u}\sqrt{T_z T_w}\,G_T(z,w).
$$
这里两端相距大于二，亦可从两端依次应用[普通切路 (7)](../sector/fold.md)。放大到单份吸收并取平均，折叠差给 $G(z-w)-G(z-\vartheta w)$，$\vartheta$ 表镜面反射。两项的轴向距离都在 $[cR,CR]$ 且相差 $O(d)$，各轴距均大于 $R/8$，由[浅层差分](foldcharge.md#浅层用差分)及轴值凸性，每一格的同横向位置二点差绝对值至多 $C g(\lfloor R/32\rfloor)/R$。这证明 (4)。

沿任何子列可再抽取使 $\mathcal L(G_T(x,u))\to b\in[0,C]$。对每个固定向量 $z$，变量平移和 (4) 给
$$
                  \mathcal L(G_T(x+z,u))\longrightarrow b.          \tag{5}
$$
确实，两个求和区域的对称差占比为 $O_z(1/d)$，场及远端始终留在原位。这里和下面的抽取可按对角方式实施。若某个结论不成立，则先选择 $R,d$ 和越来越大的自由盒实现偏差，同时使每组固定有限位置所需的自由极限上界均只差趋零的误差，随后取上述子列即可。

在质量 $G_T(x+z,u)$ 之下，根附近每个固定盒不保留原耦合的质量为 $o(1)$。具体地，若某份 $t^i$ 在固定盒中有任一点不为一，其概率至多 $C_{\rm box} g(\lfloor d/2\rfloor)=o(1)$，由[触面单访 (5)](../sector/residue/fold-moment.md)和并集界。将 $G_T$ 放大到只含另一份场，独立性和 (4) 给出所说损失。因而对每个固定 $v,w$，
$$
 \mathcal L\left(
   G_T(x+z,u)\left|G_T(x+v,x+w)-G(v-w)\right|\right)\longrightarrow0 .
                                                                    \tag{6}
$$
在保留事件上用固定盒的自由二点从下夹，全格二点从上夹，再扩大固定盒即可。类似地，归一的短源 $x+v$ 到 $x+w$ 局部流律可换为全格自由律。为核对后一句，对固定边的联合下降阶乘矩指定有向副本，将这些边阶乘约去，得到常数乘移荷矩除以二点。分子是有限局部荷矩，仍由 Ginibre 夹逼，分母的下界为正常数。[有源度数指数矩 (3)](shellpower.md)保证矩决定分布及一致紧性，故离散计数的局部全变差误差趋零。此比较也适用于短源为真空的情形。

## 辅助真空识别局部律

在每份 $J_T$ 的原流旁加同图独立真空，同向重配成辅助开迹。对其访问 $x+z$ 的指标记 $I_z$，原物理流仍保留。用 $\mathcal M$ 表示联合实验乘 $G_T(x,u)$ 后作 $\mathcal L$ 平均的有限测度。取二进半径 $l$ 使 $g(6l)\ge\kappa A_l$，固定小 $\kappa>0$ 可得无穷多个这样的半径，见[反射纪录 (4)](../os/reflection.md)。写 $V_l=\{z:l\le |z|<2l\}$，
$$
                N_l=\frac{\sum_{z\in V_l}I_z}{\sum_{z\in V_l}G(z)}.
$$
每次只用固定有限多个 $l$，先送 $d\to\infty$。按[重配单访与二访 (2)](endpointkernel.md)及 (5)–(6)，
$$
 \begin{aligned}
   \mathcal M I_z&\to b G(z),\\
   \limsup\mathcal M(I_z I_w)
        &\le b\,G(z-w)\big(\sqrt{G(z)}+\sqrt{G(w)}\big)^2 .
 \end{aligned}                                                     \tag{7}
$$
确实第一式的平均对象是 $G_T(x,x+z)G_T(x+z,u)$。第二式用该图的几何平均项，将三种短腿直接放大到全格，对两个长腿的几何平均使用 Cauchy–Schwarz 和 (5)。所以 $\mathcal M N_l\to b$，$\limsup\mathcal M N_l^2\le C b$。对 $L\ge 8l$ 的另一合格半径，有
$$
                 \limsup\mathcal M(N_l N_L)
                        \le b(1+C\sqrt{l/L}).
$$
因为 $G(w)/G(z)\le C l/L$ 对 $z\in V_l,w\in V_L$ 成立，且在 $V_L$ 上对 $G(z-w)$ 求和，相对 $\sum_{V_L}G(w)$ 的上方误差至多 $C l/L$，只多两条厚 $O(l)$ 的边带。故任取 $k$ 个不同合格半径，
$$
       \limsup\mathcal M\left(\frac1k\sum_l N_l-1\right)^2\le C b/k .
                                                                    \tag{8}
$$

对固定局部读数 $f$，支撑在半径 $H$ 以内。给定访问 $x+z$，按[中间换向 (2)–(3)](endbox.md)拆成两份独立物理源 $x-(x+z)$ 和 $u-(x+z)$。在根附近以第一份输出读数代替原读数。下面验证这一步在当前非齐次图上的误差，避免把齐次图的条件概率界直接代入。若 $z\in V_l,\ l>32(H+1)$，按所引证明，例外由距 $x$ 为 $H+1$ 和 $\lfloor l/4\rfloor$ 的两个切口 $i,j$ 控制。写 $C_T$ 为 $J_T$ 图上的归一荷矩。乘回单访质量后每对切口只需支付
$$
          C C_T(x-(x+z)+i-j)\ C_T(u-(x+z)+i-j).
$$
这是编号反向的有限图上界，源度数常数由有源指数矩给出。第一因子用复 Wick 上界至多 $C A_l^2$。第二因子至多
$$
         C A_l\big(G_T(u,x+z)+G_T(u,j)\big).
$$
对每个固定切口位移用 (5)。按切口求和，对 $z$ 加总并除以 $\sum_{V_l}G\gtrsim l^3 A_l$，总误差上极限至多 $C_H b l^2 A_l^2$。

主项用 (6) 后的短源局部比较与 (5)，故
$$
 \limsup\left|
    \mathcal M(fN_l)
      - b\,\frac{\sum_{z\in V_l}G(z)\pi_{0,z} f}{\sum_{z\in V_l}G(z)}
           \right|
       \le C_H b l^2 A_l^2,                                         \tag{9}
$$
其中 $\pi_{0,z}$ 是未削弱的全格短源流律。由[红外振幅为零 (1)](residuezero.md)，有  $l^2 A_l^2\to0$。又 $\pi_{0,z} f\to q f$ 对任意端向成立。对 (9) 中任意 $k$ 个充分大合格半径取平均，用 (8) 和 Cauchy–Schwarz 去掉偏置。先让最小半径、再让 $k$ 趋于无穷，得 $\mathcal M f\to b q f$，证明 (1)。固定边组的全变差版本由有源度数一致紧性得到。

## 有限局部削弱与源的改变

在原点附近固定一张有限非负整数有向重数表 $L$，出减入为 $\delta_0-P$，这里 $\delta_0$ 表示原点的一枚正荷。取有限边集含表中所有边及 $p$ 允许改变的各点的全部关联边，保留两种有向边。对有向重数 $m$ 定义
$$
 W_p(m)=\prod_{e=(a,b)}
      (m_e)_{L_e}(\beta_\chi/2)^{-L_e}
               (p_a p_b)^{m_e-L_e},\qquad
 V_p(m)=\prod_{e=(a,b)}(p_a p_b)^{m_e}.
$$
$(m)_l$ 是下降阶乘，有任一 $m_e<L_e$ 则 $W_p$ 取零，约定 $0^0=1$。乘积只涉及上述边集。若 $T$ 在平移后这些边的两端都为一，直接约去阶乘即得
$$
     C_{pJ_Tp}(\tau_x P-u)
           =G_T(x,u)\frac{\pi^T_{x,u}W_p}{\pi^T_{\rm vac} V_p} .      \tag{10}
$$
这里真空也平移 $x$ 到原点。确实，扣掉表 $L$ 使原有向流散度从 $x-u$ 变为 $\tau_xP-u$，剩余副本带 $p$ 的边因子。分母是削弱后的真空配分除以原真空配分，由在角积分中改动固定条耦合可知其有一致正下界。若 $G_T(x,u)=0$，在本事件上补回 $L$ 仍合法，故两边同为零。

在全格未吸收图上取根 $0$ 与远端 $v$，相同的阶乘恒等式给出
$$
               H_P(p)=\frac{q W_p}{\pi_{\rm vac} V_p},              \tag{11}
$$
$\pi_{\rm vac}$ 表全格真空流律。事实上 $V_p\le1$，$W_p$ 一致由固定多项式控制。用有源指数矩先将它截成固定有限表上的读数，误差对 $p$ 一致，再用局部全变差极限。这证明 (3) 第一式的存在及一致性，包括有零点的参数。取 $P=\delta_0$ 为原点正荷时 $L$ 可取空表。

回到层平均。对 (10) 在固定边集不保留的例外上，左侧由 Ginibre 和[复 Wick 上界](../sector/matching.md)至多为
$$
              C_P\sum_{a\in\operatorname{supp}P}G_T(x+a,u),
$$
因为每个配对中 $u$ 必须配给局部正荷。按 (6) 前的独立性估计，例外上的 $\mathcal L$ 质量为 $o(1)$。右侧同样可舍掉例外，截断 $W_p$ 后直接使用 (4)，未截断时再用有源指数矩。在保留事件上，分母由 (6) 后的局部真空比较换成 $\pi_{\rm vac}V_p$，误差在 $G_T(x,u)$ 加权平均下为 $o(1)$。分子也先截断，然后用 (1) 和 (11)。全程截断代价与 $p$ 无关，故证明 (3) 第二式，(2) 为其特例。

临界性用于局部吸收异常概率消失、二点尺度比较、合格壳存在和红外振幅消失。本页只在固定半径内改变荷与边权，先取 $d\to\infty$ 才能放大这个半径。它没有给出单点吸收质量的下界，也没有证明所求的全尺度平方泡图比较。
