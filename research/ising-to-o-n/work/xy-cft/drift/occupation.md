# 任意一批非高斯纪录上的单臂占据下尾

**研究推导，待复核。** 三维最近邻零场自由 XY，取 $\beta_\chi$。[联合纪录集](../virial/slope.md)记为 $\mathcal E$，固定其 $\alpha>0$ 与 $3-\alpha<\rho<3$。写
$$
    X_s=\sum_{Q_s}G,\qquad a_s=X_s/s^3,\qquad
        b_s=\sqrt{K(se_1)},\qquad \Gamma_s=s^3 b_s .
$$
$G$ 为复二点，$K$ 为二荷二点。取[实际时间普通桥](triangle.md) $\mu_{xy}$，$D=|x-y|_\infty$，记 $T(B)$ 为在 $B$ 中的总时间，写
$$
               I_s=(x+Q_s)\setminus(x+Q_{\lfloor s/2\rfloor}).
$$
存在固定 $\lambda,c,C>0$，对任意一批 $\mathcal S\subset\{2^j:j\in\mathcal E,\ 2^j\le D/10\}$，有
$$
  \boxed{\quad
        \int \exp\left(-\lambda\sum_{s\in\mathcal S}
                       \frac{T(I_s)}{\Gamma_s}\right)d\mu_{xy}
                       \le C a_D e^{-c|\mathcal S|}.
       \quad}                                                     \tag{1}
$$
特别，在 $G(x-y)\asymp a_D$ 的尺度上，依总质量归一后可去掉 $a_D$。不假设全格距收敛或 $Y_D$ 增长率。这里只读一条普通臂由指定端点起的整程时间。

沿用[指定根的适应删路](../arm/fixed.md)，把等比尺度换成按纪录张数计的间距。两项改动分别是不用二点平方和的好行估计，以及只用两枚分离小窗检查二荷损失。

## 本地数据

记
$$
      B_s=\max_{2^j\le s}(2^j/s)^\rho b_{2^j},\qquad
      \Lambda_s=2^{\gamma\,\#\{j\in\mathcal E:2^j\le s\}}
$$
其中 $\gamma>0$ 取自[四腿尺度比 (1)–(2)](../virial/signal.md)。在每个纪录 $s$ 上，$B_s\asymp b_s$，$X_l/X_s\lesssim(l/s)^{1+\alpha}$，$l\le s$，固定倍率上 $G\asymp a_s$，$\sqrt K\asymp b_s$。在 $s$ 及更大纪录 $S$ 之间，
$$
      \Gamma_s/\Gamma_S\lesssim(s/S)^{3-\rho}.
$$
对任意位置 $u,v,i$，令 $l,L$ 为 $1+|i-u|_\infty,1+|i-v|_\infty$ 中的较小、较大者。用[单远端 (1)](../../embedding/association/residence-power.md#结论)，
$$
            H_{uv}(i)=C(2i-u-v)\lesssim a_L B_l.                   \tag{2}
$$
有端点重合时直接用二点上界或 $K\le G\sqrt K$。

以下在有限自由盒中允许任意平方振幅 $0\le q\le1$，各条边及外腿均乘对应半径 $\sqrt q$，读数记为 $C_q,G_q,H^q$。在 $Q=x+Q_s$ 取均匀概率 $f$，又取 $f^\pm$ 为 $x\pm\lfloor s/4\rfloor e_1+Q_{\lfloor s/32\rfloor}$ 的均匀概率。对 $i\in Q$ 及 $S\ge s$，$s,S$ 都在纪录集，取 $\nu_0>0$ 充分小，
$$
 \begin{aligned}
       \int T(x+Q_S)\,d\mu^q_{if}
            &\lesssim a_s\Gamma_S(s/S)^{\nu_0},\\
       \int T(I_s)^2\,d\mu^q_{f^+ f^-}
            &\lesssim a_s\Gamma_s^2.                              \tag{3}
 \end{aligned}
$$
第一式也允许 $f$ 换成 $f^\pm$，或换成 $Q$ 中距 $i$ 至少 $cs$ 的单点。

首式用 $\int T_w\,d\mu_{iu}^q=H^q_{iu}(w)/2\le H_{iu}(w)/2$。在 $x+Q_{4s}$ 以 (2) 求和，至多 $C a_s\Gamma_s$。确实平均一端时可分两项分别用
$\sum_{l\le 8s}l^3 B_l\lesssim\Gamma_s$ 及
$\sum_{l\le8s}l^3 a_l\lesssim X_s$，均按二进档；两端分离时较长距离始终至少为 $cs/2$。
更远的 $l$ 档至多付 $C l^3 a_l B_l\lesssim a_s\Gamma_S(s/l)(l/S)^{3-\rho}$，按[滑动红外](../../infrared/scale.md)及纪录比较，故求和可取 $\nu_0<\min(1,3-\rho)$。

第二式把 $I_s$ 盖成固定多个直径小于 $s/100$ 的盒。对于两枚分离小窗中的任意端点，盒距两端都至少 $s/8$。用[两有限端的高阶驻留 (2)–(3)](../../embedding/association/harmonic-bridge.md#多枚二荷的有限端费用)中奇数 $m$ 阶时间上界，$m(3-\rho)>3$。该证明先用余真空的非负矩将未归一的时间矩放大到有限个实二荷矩的和，故可先增边到全格，用同一分格法，得到 $C a_s\Gamma_s^m$。再用总质量 $\lesssim a_s$ 插值即得 (3)。

## 仅要求好行

在同一盒 $Q$，令 $A_i=G_q(i,y)$，下标为窗时按窗平均。记
$$
 \begin{aligned}
    d_i &= (G-G_q)(i,f)/a_s,\qquad
            B(q)=\sum_{i\in Q} f_i A_i d_i,\\
    E(q)&=d_x+\sum_i f_i d_i+
      \frac1{a_s\Gamma_s}\sum_{i\in I_s}
             [H_{f^+ f^-}(i)-H^q_{f^+ f^-}(i)],\\
    J(q)&=\{i\in I_s:G_q(i,x)\ge c_0 a_s\},
 \end{aligned}
$$
其中 $c_0>0$ 小于此处全格二点下界常数的一半。

若 $E(q)\le\delta$ 且 $B(q)\le\delta A_f$，$\delta>0$ 足够小，则对所有 $d_i\le\delta_1$ 的好行有 $A_i\ge c A_f$，先取 $\delta_1>0$ 充分小，再取 $\delta\ll\delta_1$。只须考虑 $A_f>0$。固定一枚好行 $i$，在好行中取
$$
        W_i=\{j: d_j\le\delta_1,\quad |i-j|_\infty\ge c_2s,
                           \quad G_q(i,j)\ge c_2 a_s\}.
$$
取 $c_2$ 小，由 $d_i$ 及总损失知 $|W_i|\ge 9|Q|/10$。在[双副本访问](../../embedding/transfer.md#二点势的极大值估计)中，令 $j$ 在 $W_i$ 时访问权为一，记访问总数为 $U$。使用总质量 $A_i$，单访积分为 $G_q(i,j)A_j/q_j$。这里 $q_j\gtrsim1$，因为 $G_q(j,f)\le\sqrt{q_j}G(j,f)$。故
$$
       \int U\gtrsim a_s\sum_{j\in W_i}A_j,\qquad
       \int U^2\lesssim a_s X_s\sum_{j\in W_i}A_j.
$$
第二式用同文双访上界，将 $G_q(i,j)$ 用分离性上界 $C a_s$，中间二点用行和。Cauchy 得 $A_i\gtrsim |Q|^{-1}\sum_{W_i} A_j$。再对各个 $j\in W_i$ 重用一次，任意好行 $l$ 满足 $l\in W_j$ 的 $j\in W_i$ 至少有 $4|Q|/5$ 个。
坏行的 $A$ 平均至多 $(\delta/\delta_1) A_f$，故结论成立。此处不需 $G$ 的局部平方和界。

对 $z=x,f$ 置
$$
              V_z=\frac1{2\Gamma_s}\sum_{i\in J(q)} H^q_{zy}(i).
$$
当 $E(q)\le\delta$ 时，对任意预定的 $\epsilon>0$ 有
$$
       V_x\ge c(A_f-\epsilon A_x)-C B(q),\qquad
       V_f\le C(A_f+V_x).                                         \tag{4}
$$
这是[指定根环带的换腿 (2)](../arm/fixed.md#在环带里移到指定根)的同一结论。下面给出本条件下的推导。

第一式只需考虑 $B(q)\le\delta A_f,\ \epsilon A_x\le A_f$。有至少 $c s^3$ 个 $i\in J(q)$ 是好行，且 $H_{f^+ f^-}(i)-H^q_{f^+ f^-}(i)\le\delta_1 a_s b_s$，由 $E(q)$ 定义。选 $u,v$ 分别在两小窗，因[合格壳的分离三点下界 (1)](../../embedding/association/harmonic-bridge.md#结论)，有固定正比例的点对同时满足
$$
       G_q(i,u),G_q(i,v),G_q(x,u),G_q(x,v)\gtrsim a_s,
          \qquad A_u,A_v\lesssim A_f,\qquad
                     H^q_{uv}(i)\gtrsim a_s b_s .
$$
各二点条件只用 $i,x$ 两好行，两个 $A$ 条件用 Markov。
由 $H^q_{uv}(i)A_i\le H^q_{yu}(i)G_q(i,v)+H^q_{yv}(i)G_q(i,u)$，至少有 $c s^3$ 个候选 $u$ 满足上述与 $u$ 有关的条件及 $H^q_{yu}(i)\gtrsim b_s A_i$。

对其中一枚 $u$，取离它至少 $c_3s$ 的候选集 $U$，$c_3$ 足够小使 $|U|\gtrsim s^3$。在[背景开迹换根](../arm/fixed.md#在环带里移到指定根)取 $P=2i-y-u$，用不含外腿振幅的矩写 $D_{ab}=\widehat C_q(P-a+b)/\widehat C_q(P)$。对 $w,t\in U$ 有
$$
        D_{xw}\asymp_\epsilon a_s,\qquad
        D_{wt}\lesssim G(w-t)+a_s .
$$
确实该处的差向交换上界只用普通二点行、$A_x,A_u,A_w\lesssim_\epsilon A_i$、分离三点上界 $H_{ua}(i)\lesssim a_s b_s$ 以及 $\widehat C_q(P)\gtrsim b_s A_i/\sqrt{q_y}$，分别由好行、(2) 及上述候选条件给出。涉及 $x,i,u,w,t$ 的振幅均有正下界。反向 $D_{wx}$ 有相同上界，用 $D_{xw}D_{wx}\ge\widehat G_q(x,w)^2$ 取回下界。

在背景 $-P$ 上从 $x$ 到 $u$，由双访及 Cauchy，
$$
      \left(\sum_{w\in U}D_{xw}D_{wu}\right)^2
          \lesssim D_{xu}\sum_{w,t\in U}D_{xw}D_{wt}D_{tu}
          \lesssim_\epsilon D_{xu} a_s^2 |U|
                         \sum_{t\in U} D_{tu}.
$$
故 $D_{xu}\gtrsim_\epsilon |U|^{-1}\sum_{w\in U}D_{wu}$。还原标签得到 $H^q_{xy}(i)\gtrsim_\epsilon b_s A_i$，对这些 $i$ 求和即得 (4) 首式。第二式按同号三角
$$
   H^q_{fy}(i)G_q(i,x)\le H^q_{xy}(i)G_q(i,f)+H^q_{xf}(i) A_i .
$$
在 $J(q)$ 上用 $G_q(i,x)\gtrsim a_s,\ G_q(i,f)\lesssim a_s$ 及 $H^q_{xf}(i)\lesssim a_s b_s$，最后一项由 (2) 对 $f$ 平均。求和得证。

## 在纪录之间取中间点

按 $\mathcal E$ 中的次序，每隔至少 $L$ 枚纪录取一级，$L$ 为充分大的固定整数。选中半径从大至小为 $R_1,\ldots,R_k$，均充分大，且从 $D$ 至 $R_1$ 之间也有至少 $L$ 枚纪录。给定 $\mathcal S$，删去常数个极端半径再按顺序贪心选取，可得 $k\ge|\mathcal S|/L-C$。令 $f_j$ 为第 $j$ 级的整盒概率窗，$E_j,B_j$ 为上述 $E,B$，其中 $B_j$ 仅表示坏行费用。

对 $j<m$，记 $r=R_m,\ R=R_j$，在 $\mathcal E$ 次序中点取半径 $l$，$w=x+le_1$。则
$$
              r/l,\ l/R,\ \Lambda_r/\Lambda_l
                              \lesssim e^{-cL(m-j)} .
$$
置 $e_{jm}(q)=[(G-G_q)(w,x)+(G-G_q)(w,f_m)]/a_l$。各级运行同一小时间 $\lambda>0$ 的[适应删路](../arm/active.md#任意终止阈值)。在第 $j$ 级，仅在 $E_j(q)\le\delta$ 且所有 $m>j$ 的 $e_{jm}(q)\le e^{-\tau L(m-j)}$ 时启用 $J(q)$ 上的速率 $1/\Gamma_R$，$\tau>0$ 足够小。每次更新后重新判断。设生成元为 $\mathcal L$，则启用时 $V_z=-\mathcal L A_z$，未启用时取 $V_z=0$。

对 $m>j$，有
$$
             |V_x-V_{f_m}|\le C e^{-\tau L(m-j)}
                                     (V_x+A_{f_j}).                \tag{5}
$$
对 $u\in J(q), i\in x+Q_r$，[四端行列式](../arm/root.md#两个有限图不等式)与[四腿尺度比 (2)](../virial/signal.md)给
$$
 |G_q(u,x)G_q(w,i)-G_q(u,i)G_q(w,x)|
       \le C(u+w-x-i)\lesssim a_R a_l \Lambda_r/\Lambda_l .
$$
对 $i$ 平均，启用时 $G_q(w,x)\gtrsim a_l$，且
$$
    |G_q(w,x)-G_q(w,f_m)|\lesssim a_l\big(r/l+e_{jm}(q)\big)
$$
由[分离点差分](../../ward/flux/chart.md#结论)。故
$|G_q(u,x)-G_q(u,f_m)|\lesssim a_R e^{-\tau L(m-j)}$。又
$$
 \left|H^q_{xy}(u)G_q(u,f_m)-H^q_{f_m y}(u)G_q(u,x)\right|
       \le A_u H^q_{xf_m}(u)
       \lesssim A_u a_R b_R \Lambda_r/\Lambda_R .
$$
末步仍用同一四腿估计，保留 $u$ 同点的真实荷比。以 $G_q(u,x)\gtrsim a_R$ 除回求和即给 (5)。

## 递推

设
$$
     U_j=A_{f_j}\left(\delta^{-1} E_j+
                   \sum_{m>j} e^{\tau L(m-j)}e_{jm}\right)+B_j .
$$
从任意 $q$ 出发，在第 $a\le j$ 级运行 $0\le t\le1$ 后有
$$
      \mathbb E_q U_j(q(t))\le U_j(q)+
                    C\sqrt{t}\,e^{-\nu L(j-a)} A_{f_j}(q)          \tag{6}
$$
对某个 $\nu>0$ 成立。确实，$A_i$ 沿每条记录只减。对其余各项的平均增量用[有界速率的确定剂量上界](../arm/fixed.md#检查条件的平均费用)，即任一非负路径读数的期望质量下降不超过按
$1-\exp[-t\,T(x+Q_{R_a})/\Gamma_{R_a}]$ 收费。
由 (3) 第一式，$d_i$ 的平均增量至多 $C t(R_j/R_a)^{\nu_0}$，$e_{jm}$ 的至多 $C t(l/R_a)^{\nu_0}$；后者选 $\tau$ 足够小即可带权求和。在 $E_j$ 的环带项用 Cauchy，$T(I_{R_j})$ 的二阶矩用 (3) 第二式，另一因子的平方用 (3) 第一式及 $1-e^{-u}\le u$。这就证明了 (6)。

令 $q_j$ 为进入第 $j$ 级的图，$S_j=\mathbb E A_x(q_j)$，$P_{a j}=\mathbb E A_{f_j}(q_a)$，$a\le j$，$D_j'=S_j-S_{j+1}$。取 $A=C a_D$，$C$ 足够大。由分离点差分，放大有限自由盒后
$$
        S_1\le A,\qquad |P_{1j}-S_1|+U_j(q_1)\le A e^{-\tau Lj}.
$$
若有必要可先缩小 $\tau$。对 $U_j(q_1)$ 只须用固定有限表的自由穷竭。由 (5) 及 (6)，
$$
 \begin{aligned}
 |P_{a j}-S_a|&\le A e^{-\tau Lj}+
           C\sum_{i<a} e^{-\tau L(j-i)}(D_i'+\lambda P_{ii}),\\
 \sup_{t\le\lambda}\mathbb E U_j(q_j(t))
        &\le A e^{-\tau Lj}+
                 C\sqrt\lambda\sum_{a\le j} e^{-\nu L(j-a)}P_{aj}.
 \end{aligned}                                                     \tag{7}
$$
不启用时 $U_j\ge A_{f_j}$。故 (4) 取 $\epsilon=1/8$，在所有状态下均可用 $V_x\ge c(A_{f_j}-A_x/8)-C U_j$。第二式给
$\mathbb E A_{f_j}(q_j(t))\ge(1-C\lambda)P_{jj}-C D_j'$。积分，
$$
   (1+C\lambda)D_j'\ge
       c\lambda[(1-C\lambda)P_{jj}-S_j/8]
           -C\lambda\sup_{t\le\lambda}\mathbb E U_j(q_j(t)).
$$
按[各级质量的相对递推](../arm/fixed.md#各级质量的相对递推)，取 $\theta=1-c_1\lambda$，$c_1>0$ 充分小，则有
$$
      S_j\le A\theta^{j-1},\qquad P_{a j}\le 2A\theta^{a-1}
                                                 \quad(a\le j).
$$
具体地，若已知至 $S_j$ 及所有更早的 $P_{ii}$ 界，(7) 首行给出本列全部 $P_{a j}$ 的误差至多 $C e^{-\tau L} A\theta^{a-1}$。再代入第二行及上面的 $D_j'$ 下界，得
$$
      S_{j+1}\le (1-c_2\lambda)S_j+
          C\lambda(e^{-\tau L}+\sqrt\lambda)A\theta^{j-1}.
$$
先取 $c_1<c_2/2$ 再取 $\lambda$ 小及 $L$ 大即可闭合。由有界速率比较，确定剂量在所有 $I_{R_j}$ 上给出的指数加权路径质量不超过 $S_{k+1}$。补回未选的纪录只减小左侧。固定路径取自由极限，再用 Fatou 即得 (1)。

## 稀疏区间的同时下界

取 $n=\lfloor\log_2 D\rfloor$，$\mathcal T$ 为不超过 $D/10$ 的上述纪录的有序表。在 $G(x-y)\gtrsim a_D$ 的尺度上，任给 $\delta>0$，有 $c_3,c_4,\eta>0$，使除 $O(e^{-c_3 n})$ 的归一质量外，任意至多 $\eta n$ 个区间的并 $\mathcal S\subseteq\mathcal T$，只要 $|\mathcal S|\ge\delta n$，就有
$$
        \#\{s\in\mathcal S:T(I_s)\ge c_4\Gamma_s\}\ \ge\
                                                  c_4|\mathcal S| .
$$
事实上对固定 $\mathcal S$，若上述点数太少，去掉不超过 $c_4|\mathcal S|$ 个位置，其余都可在 (1) 使用指数 Markov。取 $c_4$ 充分小，去掉位置的选择数及 Markov 费用合计至多 $e^{c|\mathcal S|/2}$。区间并由至多 $2\eta n$ 个端点指定，熵上界在 $\eta$ 足够小时不超过 $c\delta n/4$。作并界即得。因每点时间至多一，此处也可换成访问的不同格点数。

这个下界尚未对指定两次相遇之间的部分时间或在一枚内点切成同图两臂的条件律成立。
