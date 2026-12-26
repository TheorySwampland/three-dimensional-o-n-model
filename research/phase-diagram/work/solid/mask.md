# 用独立删点掩盖根闭迹以后的预测代价

研究推导，待复核。三维最近邻零场 XY。假设 $\beta_\chi<\beta_c$。从[重抽根闭迹](renewal.md)得到的稀薄删点集 $S$，在观察者只看到它与一份固定正密度的独立删点集的并时，仍然必须可以预测。即使预测某一点时不给看附近整个小盒也如此。证明同时给出实心盒内独立删点造成宏观损失的概率上界。

## 同一温度和同一组尺度

取[普通二点的严格幂](../xy/endpoint.md#结论) $1<p<3/2$，固定 $0<\delta<(p-1)/5$。在开温带内几乎每个 $\beta$，存在常数 $A\in\mathbb N$、$q,c_0,c_1>0$ 及有正上密度的指标列 $k$，令 $R=2^k$，
$$
   g=G_\beta(R e_1),\qquad
   \Lambda=Q_{AR},\qquad I=Q_{\lfloor R/16\rfloor},\qquad
   I'=Re_1+I .
$$
这里 $G_\beta$ 为全格自由点积。在实心自由盒 $\Lambda$ 内删去 $T$ 中各点和所有入射边，保留边强均为 $\beta$。记
$$
        F(T)=\frac{1}{|I||I'|}\sum_{x\in I,\,y\in I'}G^{\Lambda\setminus T}_\beta(x,y),
$$
已删点项置零。在每个点独立按概率 $q$ 删除，所得点集记为 $D$。对所选列上充分大的 $R$ 有
$$
 \boxed{\qquad
       F(\varnothing)\asymp g,\qquad
       \Pr\{F(D)\le c_0 g R^{-\delta}\}
                   \le \exp\{-c_1 R^{-\delta}/g\}.
       \qquad}                                                       \tag{1}
$$
特别，例外概率的负对数至少为 $c R^{p-\delta}$。$q$ 与 $R$ 无关。

另在原盒中从零开始作 $n=\lceil C R^\delta/g\rceil$ 步[重抽根闭迹](renewal.md#每步的平均损耗)，删点集记为 $S$。取常数 $C$ 充分大。$S$ 与 $D$ 独立，有
$$
 \boxed{\qquad
    \Pr\{F(S)\le c_0 g R^{-\delta}\}\ge 3/4,\qquad
    \sup_{v\in\Lambda}\Pr\{v\in S\}\le C' R^{3\delta} g .
   \qquad}                                                           \tag{2}
$$
以 $Y=D\cup S$ 为唯一观测。令 $m=\lfloor c_2(\log R)^{1/3}\rfloor$，取 $c_2>0$ 充分小，定义
$$
     a_v=\Pr\{v\in S\},\qquad
     Z_v=\Pr\{v\in S\mid Y\setminus(v+Q_m)\}.
$$
则
$$
 \boxed{\qquad
       \sum_{v\in\Lambda}\mathbb E Z_v^2\ge c R^{-2\delta}/g,
     \qquad
       \sum_{v\in\Lambda} a_v^2
               \le C' R^{3+6\delta}g^2=o(R^{-2\delta}/g).
       \qquad}                                                       \tag{3}
$$
尤其对相同边缘概率的独立猜测，猜中真实删点的期望数远小于只用这些外部信息逐点猜测。这里的猜测是按给出的条件概率独立补一次抛币，期望命中数恰为 (3) 第一项。并未断言能恢复 $S$ 的固定比例。

## 选择相隔固定温差的两点

对[原有的选尺度式 (4)](renewal.md#取尺度和根数)取 $\eta=\delta$。可再选一个固定 $s\in(\beta_\chi,\beta)$，使同时有
$$
     G_s(4R e_1)\ge R^{-\delta}G_\beta(4R e_1)                       \tag{4}
$$
的指标仍有正上密度。说明如下。在开温带内固定闭区间 $[a,b]$，取充分小的 $\epsilon>0$，使 $a-\epsilon>\beta_\chi$。由于普通二点单调且下界为 $c_a R^{-3/2}$，有
$$
 \int_a^b\log\frac{G_t(4R e_1)}{G_{t-\epsilon}(4R e_1)}\,dt
                       \le C_a \epsilon\log R .
$$
对每个 $t$，将对数比超过 $\delta\log R$ 的指标下密度记为 $d_\epsilon(t)$。由 Markov 与 Fatou，$\int_a^b d_\epsilon(t)\,dt\le C_a\epsilon/\delta$。故当 $\epsilon$ 沿二进数下降至零，几乎处处 $d_\epsilon(t)\downarrow0$。原有指标集有正下密度，在 $t=\beta$ 选一份 $d_\epsilon(\beta)$ 小于该下密度一半的 $\epsilon$ 后取 $s=\beta-\epsilon$ 即可。对温带作可数穷竭。

在这份列上，取 $A$ 足够大使无删点的 $s$ 盒内各窗间点积至少为 $G_s(4R e_1)/2$。这只用[触面损失和固定倍数下降](contrast.md#在起始图选点)，对 $\beta$ 同取。由 (4) 和原有的尺度比较，
$$
    F_s(\varnothing)\ge 2c_0 g R^{-\delta},\qquad
    F(\varnothing)\asymp g,\qquad
    X_{2AR}(\beta)\le C_A R^3g,\qquad
    B_{2AR}(\beta)\le C_{A,\delta} R^{3+2\delta}g^2,                  \tag{5}
$$
其中 $X,B$ 为点积和及平方和。由[每步平均损耗及命中概率 (1)](renewal.md#每步的平均损耗)，
$$
      \mathbb E F(S)\le C_A/n,\qquad
      a_v\le n B_{2AR}(\beta)/|\Lambda|.
$$
结合 (5) 并取 $C$ 充分大得到 (2)。

## 稠密背景中的单点影响

对任意确定的 $T$ 和 $v$ 有
$$
        0\le F(T)-F(T\cup\{v\})\le C_A g^2.                         \tag{6}
$$
事实上只需删除六条入射边。沿各边强积分导数，用[两腿配对上界](../../../ising-to-o-n/work/infrared/sharpness/bubble.md#闭迹损耗)把窗间点积导数的和放大到 $X_{2AR}(\beta)^2$ 即可。这里两窗不交，即使 $v$ 在窗内，孤立后也没有对角项留下。

令 $D_\rho$ 逐点独立按概率 $\rho$ 删除。对 $\rho\le2q$，若 $q>0$ 充分小，由[随机删整星 (4)](../../../ising-to-o-n/work/xy-threshold/dormant/sprinkle.md#一次随机删块的确定下界)，
$$
       \mathbb E F(D_\rho)\ge F_s(\varnothing).
$$
确实只须 $\beta(1-2q e^{12\beta})^2\ge s$，每条键至多受到两颗星的削弱。令 $\mathcal A=\{T:F(T)\le c_0 g R^{-\delta}\}$，$P_\rho$ 表示 $D_\rho$ 的律，$\pi(\rho)=P_\rho(\mathcal A)$。条件于递增事件 $\mathcal A$ 后，可按包含关系向上耦合 $D_\rho$，例如逐点揭示，给定过去以后的条件成功概率仍至少为 $\rho$。由 (5)、(6)，新增点数期望至少为 $c R^{-\delta}/g$。在 $q\le\rho\le2q$，
$$
     \frac{d}{d\rho}\log\pi(\rho)
       =\frac{\mathbb E[|D_\rho|\mid\mathcal A]-\rho|\Lambda|}
                         {\rho(1-\rho)}
       \ge \frac{c R^{-\delta}}{\rho g} .
$$
从 $q$ 积到 $2q$ 即得 (1)。

## 先读其它位置

以下论证适用于任何与 $D$ 独立、满足 (2) 第一条的 $S$。以 $P=P_q$，$Q$ 表示 $Y$ 的律。由单调性 $Q(\mathcal A)\ge3/4$，二值相对熵下界和 (1) 给出
$$
                  D_{\mathrm{KL}}(Q\Vert P)\ge c R^{-\delta}/g .
$$
任意依次读完 $Y$，允许依赖已经读到的结果选择下一点，但每点只读一次。在读到 $v$ 前，记 $r_v$ 为由当时全部信息给出的 $v\in S$ 的条件概率。这次在 $Q$ 下读到一的条件概率为 $q+(1-q)r_v$，在 $P$ 下为 $q$。二值相对熵不超过 Pearson 的平方散度，链式法则给
$$
          \sum_v\mathbb E r_v^2
               \ge \frac{q}{1-q}D_{\mathrm{KL}}(Q\Vert P)
               \ge c_q R^{-\delta}/g.                               \tag{7}
$$
每个 $r_v$ 只依赖 $Y$ 在 $v$ 以外的坐标，故左侧可以放大至 $\sum_v\mathbb E \Pr(v\in S\mid Y\setminus\{v\})^2$。同一比较适用于独立随机选择的读取规则。

还要从这个和中去掉邻近坐标。固定 $v$ 和 $B=(v+Q_m)\cap\Lambda$，先给定 $Y$ 在 $B$ 外的记录，写 $z_w=\Pr(w\in S\mid Y\setminus B)$ 及 $b=\Pr(S\cap B\ne\varnothing\mid Y\setminus B)$。若 $b\le1/2$，则在 $B\setminus\{v\}$ 上，$Y$ 的条件律相对独立背景的密度至少为 $1/2$。附带事件 $v\in S$ 的未归一化密度至多为 $q^{-|B|} z_v$，因为指定 $S$ 后只是将一些背景坐标强制成一。故在该情形
$$
   \mathbb E[\Pr(v\in S\mid Y\setminus\{v\})^2\mid Y\setminus B]
                                \le 2 q^{-|B|} z_v^2 .
$$
若 $b>1/2$，左侧至多 $z_v$。令 $M=(2m+1)^3$，$\epsilon=1/(8M^2)$。按 $z_v\ge\epsilon$ 或 $z_v<\epsilon$ 分开，上界分别取 $\epsilon^{-1}z_v^2$ 或
$$
            \epsilon\le 4\epsilon M\sum_{w\in B} z_w^2.
$$
后式用到 $\sum_{w\in B}z_w\ge b$。对 $w\in B$ 的平方取期望时，$Y\setminus B$ 只用了 $w$ 以外的信息，故由 Jensen 可以放大至只隐藏 $w$ 一点的平方期望。于是对 $v$ 求和，记
$$
            T=\sum_v\mathbb E \Pr(v\in S\mid Y\setminus\{v\})^2 ,
$$
得到
$$
       T\le(2q^{-M}+8M^2)\sum_v\mathbb E Z_v^2+4\epsilon M^2 T .
$$
末项恰可吸收。取 $c_2$ 充分小使 $q^{-M}\le R^\delta$，结合 (7) 得 (3) 第一条。第二条用 (2) 和 $g\le C R^{-p}$ 即得。

最后，取独立同律 $S'$，由混合密度的二阶矩还得到
$$
     \log\mathbb E\, q^{-|S\cap S'|}
             \ge D_{\mathrm{KL}}(Q\Vert P)\ge c R^{-\delta}/g .
$$
确实给定 $S$ 的密度为 $\mathbf1_{\{S\subset Y\}}q^{-|S|}$。这里的二阶矩允许罕见交叠产生全部贡献，(3) 用的却是实际观测下的有界条件概率。仍需在由真格点双流生成的 $S$ 上排除这样的预测增益，或者另找使两窗点积下降的布局。仅靠每个位置的稀薄性和小盒中的点数界还不能得到相反结论。
