# 增长磁精度下三种报告密度的尾率

**研究推导，待复核。** 用[上批态和大窗](../further/README.md)，$1<\kappa<3/2$ 的可积二荷纪录，不用 W、$b/g$ 或 $Rg$ 的正底。$n=R^3$，$(x,y,w)=(X,Y,Z)/\sqrt{ng}$，实色带 $\sqrt2$，$f_j=f_{\rm mac}(j/R)/\sqrt n$，$M=x_f$。报告 $\sqrt t V+\xi$ 用独立标准高斯噪声。以下三种报告律均记 $P_t$，相对纯噪声 $\gamma$ 的密度记 $L_t$。

* 原律下读固定倍大盒内的小写自旋表，允许读全部轴或任一部分。
* 普通桥 $\pi_i$ 在 $Y$ 边缘按 $\mathbb E[X_iM\mid Y]/\mathbb E[X_iM]$ 偏置，读 $V=y_D$。
* 一访 $\mu_i$ 按 $\mathbb E[X_iZ_iM w_f\mid Y]/\mathbb E[X_iZ_iM w_f]$ 偏置，读 $V=y_D$。

## 结论

一致于根 $i\in D$ 和 $0\le t\le T,\ T\ge1$，有固定 $c,C>0$ 使
$$
 \boxed{\quad
     \log\int L_t^{1+c/T}\,d\gamma\le C T^\kappa,\qquad
     \log\int L_t^{-p}\,d\gamma\le C_p T^{1+\kappa}\quad(p>0).
 \quad}                                                            \tag{1}
$$
对同读 $y_D$ 的任意两种报告律 $P_t,Q_t$ 和 $a\ge0$，
$$
 P_t\left(\left|\log\frac{dP_t}{dQ_t}\right|>
                C T^{1+\kappa}+C T a\right)\le C e^{-a}.             \tag{2}
$$
原实色累计精度为 $t/(ng)$。

## 薄层上的两个范数

按[有根薄层](../../replica/visitnoise.md#先读根所在的层)取周期 $l=c_0/T$，$c_0$ 充分小，间隙比例 $0<\varepsilon\le1/4$，每点落缝概率至多 $4\varepsilon$。留缝时允许 $t\le2T$。若 $lR<16$，由 $g\gtrsim b\gtrsim R^{-\kappa}$，$\|V\|^2\le C T^\kappa$，直接对确定信号算高斯平移的正负矩再用凸性即得 (1)。以下设 $lR\ge16$。

位置除以 $R$，每点体积 $R^{-3}$。[普通配对](../../replica/noise.md#薄层的对数似然)的同层与跨镜核都以 $H(u,v)=C\max(R^{-1},|u-v|_\infty)^{-\kappa}$ 上控。层上有
$$
       \|H\|_{2\to2}\le Cl,\qquad
       \|H\|_{\rm HS}^2\le C l^{4-2\kappa}.                         \tag{3}
$$
半径 $r$ 的二进壳体积至多 $Cr^2\min(r,l)$，一次核求行和用 $\kappa<2$，平方核用 $1<\kappa<3/2$ 得行积分 $O(l^{3-2\kappa})$，再乘层体积。

在该引文的反射二阶矩或两独立副本二阶矩中，每个报告标签对应两条半边。单位置圈只能跨镜，付 $Cl(\varepsilon l)^{-\kappa}$，独立副本时没有这种圈。长度 $j\ge2$ 的圈至多 $\operatorname{tr}H^j\le C^j l^{j+2-2\kappa}$。在指定 $j$ 个标签上形成一圈的排法至多 $2^j j!$。有 $m_j$ 个此长的圈时，划分 $k$ 个标签的数目为 $k!/\prod_j (j!)^{m_j}m_j!$，展开系数为 $t^k/k!$。实色和配对常数吸入 $C^j$。纯圈之和至多
$$
 \exp\left\{C T l(\varepsilon l)^{-\kappa}
             +\sum_{j\ge2}(CT)^j l^{j+2-2\kappa}\right\}
                  \le \exp(C T^\kappa\varepsilon^{-\kappa}),         \tag{4}
$$
因 $CTl<1/2$，第二项为 $O(T^{2\kappa-2})$。

### 带根的费用

先读根层，取两份独立副本。一访每份按[三点积和](../../saturation/newton/moment.md#算一枚二荷时保留三点)抽一个特殊二腿因子，普通桥按普通配对给根留一条边。在格体积下，普通根腿核 $G(i-j)/\sqrt g$ 除以普通桥分母 $\asymp\sqrt g$ 后有一致二范数。特殊二腿核 $\mathbb E[X_i Z_i X_j Z_k]/g$，除以一访分母 $\asymp b$ 后有一致的张量二范数，由[接触窗初始界](../../elliptic/forecast/start.md#允许磁窗在盒内有正的底)。每根磁窗腿是独立积分变量，窗为 $f_{\rm mac}$，二范数有界。普通配对若有磁窗端，先把该端收缩，所得向量亦有界。

除纯圈外，余图由固定条数的链和含特殊核的圈组成。普通层内边作算子付 $Cl$。含一个特殊核的圈至少有另一条边，取该边的 Hilbert–Schmidt 范数，含两个特殊核就用它们的 Hilbert–Schmidt 范数。特殊腿用不同标签，不能自成单位置圈。故对余下 $m$ 个报告变量，积分至多 $C^{m+1}l^{(m-C_1)_+}$，$C_1$ 固定。排列标签并切成固定条数的段至多有 $C^{m+1}m!$ 种方法。乘 $t^m/m!$ 后求和仅付 $C T^{C_1}$，与 (4) 合并时选这 $m$ 个标签的二项式系数由展开阶乘抵消。于是根层密度二阶矩至多为 (4) 右端，允许增大 $C$。

向外逐层读，按[条件事件的反射 Cauchy](../../replica/visitnoise.md#逐层向外时的条件事件)将磁窗按两侧拆开。新侧计入镜像后至多四枚普通窗腿，用上段链估计仍得 (4)。若给定旧报告后所测事件在新层纯噪声下概率至多 $\eta$，舍掉镜像事件因子后，旧侧平方积分至多
$$
             C\eta\, l^{-C}
       \begin{cases}
                1 & \text{原律},\\
                g & \text{普通桥},\\
                b^2 & \text{一访}.
       \end{cases}
$$
普通桥只需对 $X_i$、镜像和最多两条普通窗腿配对，根与镜像相距至少 $cl$。一访用[分离多点](../../twoplane/envelope.md#分离多点)及[窗接触根时的积分](../../replica/score.md#端点密度的总变差)。两个根各付 $b$ 及其最近距离的 $-\kappa$ 次幂，各普通点付 $\sqrt g$ 及其最近距离的 $-\kappa/2$ 次幂。把根距离因子与普通距离因子作 Cauchy，距根小于 $cl/3$ 的两个最近点必不同，根因子的平方积分至多是 $l$ 的固定负幂。普通点的平方逐枝积分，剩余圈用 $2\kappa<3$。旧侧舍去因子只在条件实色偶词非负后进行，原律读全部实色时没有插腿。

开根、除以相应分母，得条件事件的真实概率至多 $\exp(C T^\kappa\varepsilon^{-\kappa})\sqrt\eta$。原律第一层也可按独立副本计算。令 $\ell_h$ 为第 $h$ 层给定旧报告的对数密度，在事件 $\ell_h>z$ 上取 $\eta=e^{-z}$。于是每层在真实律下都有 $\log\mathbb E e^{\ell_h/4}\le C T^\kappa\varepsilon^{-\kappa}$，这里只是无条件的矩。共至多 $CT$ 层，Hölder 给留缝报告的对数密度 $\ell_{*,t}$ 满足
$$
      \log\mathbb E_{P_t}\exp(c\ell_{*,t}/T)
                                \le C T^\kappa\varepsilon^{-\kappa}. \tag{5}
$$

## 补缝的代价

写 $\ell_t=\log L_t$。对一份固定实验令
$$
 F(t)=\sup_{Q}\frac{\mathbb E_Q\ell_t}
                          {T^{1+\kappa}+T D(Q\Vert P_t)} .
$$
对所有熵有限的改变律取上确界。信号有界，$F$ 在 $[0,2T]$ 有界，可依赖实验。记 $d=D(Q\Vert P_t)$。(5) 给 $\mathbb E_Q\ell_{*,t}\le C(Td+T^{1+\kappa}\varepsilon^{-\kappa})$。用[改变报告律补缝的 (5)、(6)](../next/seams.md#一般的补缝引理)，对缺口平均，有
$$
 \begin{aligned}
 \mathbb E_Q(\ell_t-\ell_{*,t})&\le2d+C t\varepsilon\mathbb E_Q\|M_t\|^2,\\
    \tfrac h2\mathbb E_Q\|M_t\|^2
                    &\le d+(T^{1+\kappa}+Td)F(t+h)
 \end{aligned}
$$
其中 $M_t$ 为原先验给定完整报告的预测。第二行将额外精度 $h$ 的报告与原报告正交合成，用合成后相对真实律的熵不超过 $d$。故 $t+h\le2T$ 时
$$
 F(t)\le C\varepsilon^{-\kappa}
                    + C(T\varepsilon/h)(1+F(t+h)).
$$
从 $t\le T$ 开始用 $h_j=cT/(j+1)^2$，总和小于 $T$，取 $\varepsilon_j=c' h_j/T$ 使递推系数至多 $1/2$。多项式乘几何级数可和，得 $F(t)\le C$。对数矩母函数变分公式给 (1) 首式。

在精度 $T'=2(1+p)T$ 处已有 $D(P_{T'}\Vert\gamma)\le C(T')^{1+\kappa}$，故 Jensen 给 $\int\sqrt{L_{T'}}d\gamma\ge\exp(-C(T')^{1+\kappa})$。由[反向超收缩](../../replica/visitnoise.md#补缝和降精度)从 $1/2$ 降到 $-p$ 即得次式。最后用 Hölder，取 $\alpha=c'/T$，使
$$
 \int L_P^{1+\alpha} L_Q^{-\alpha}\,d\gamma
 \le\left(\int L_P^{(1+\alpha)/(1-\alpha)}d\gamma\right)^{1-\alpha}
           \left(\int L_Q^{-1}d\gamma\right)^\alpha
 \le \exp(C T^\kappa).
$$
右尾用 Markov，左尾直接换律，即 (2)。

## 原精度路径上的矩阵和密度变差

读 $O(s)=s y_D+W(s)$，用原律后验，$E$ 为包含 $D$ 及窗支撑的固定倍大盒。写 $K(s)=\widehat{x_E x_E^\top}$，$B=\|K\|_{\rm HS}$，$R_i,\rho_i$ 分别为普通桥和一访在报告历史上相对原律的密度。则
$$
 \begin{aligned}
 \Pr\{\sup_{s\le T} B(s)>C(T^\kappa+a)\}&\le C e^{-a},\\
 \Pr\{[\log R_i]_T+[\log\rho_i]_T>C(T^{1+\kappa}+Ta)\}&\le C e^{-a}.
 \end{aligned}                                                       \tag{6}
$$
两式也在 $\pi_i$ 下成立，第二式还在 $\mu_i$ 下成立，允许改常数。

第一式先在原律给出。另加独立报告 $V'=\sqrt T x_E+\xi'$，联合报告律满足 (1)。给定第一份取 $H=K(T)/B(T)$。纯噪声下 $Z=\langle H,V' V'^\top-I\rangle$ 有一致指数尾，由高斯二次型生成函数。真实联合报告律下，用 (1) 首式和 Hölder 得
$$
              \Pr\{|Z|>z\}\le C\exp(C T^\kappa-c z/T).
$$
故 $\log\mathbb E\exp(c'|Z|/T)\le C T^\kappa$。给定第一份的真条件均值为 $TB(T)$，布朗桥无关。由 Jensen 及 $e^{c' B(s)}$ 为次鞅，极大值界即得第一式。

为换到普通桥，注意 $\|R_i(T)\|_2\le C T^\kappa$。确实 $R_i(T)\le C\sqrt{n}\|K_{i,\cdot}(T)\|$。把报告和整行一起平移 $h\in[-R,R]^3$，再把每个平移后的报告补足至同一个更大盒、行也扩至该盒。条件 Jensen 使行二范数平方的期望不减，各位置相加后用刚证的大盒 $B(T)$ 的二阶界。故 Cauchy 换律只须将原尾式的 $a$ 换为 $2a+C\log(2T)$，可吸收于 $T^\kappa$。

对 (6) 次式，可在任一所列基准律下，将另一报告律相对于它的密度记作 $D_s$。固定 $R$ 由有界信号和高斯似然，$D_s$ 严格正连续，$\log D_s=M_s-[M]_s/2$，$M$ 是从零开始的连续局部鞅。终点统计量充分，(2) 可用。若 $[M]_T>A$ 而 $\log D_T\ge-A/4$，则 $M_T\ge[M]_T/4$，由系数 $1/4$ 的指数鞅，概率至多 $e^{-A/32}$。这控制了每一对以基准律为分母的对数密度变差，其余用 $[M_1-M_2]\le2[M_1]+2[M_2]$ 即得。这里的二次变差是同一路径泛函。

**限制。** (6) 控制的是对数密度的变差。即使固定 $T$，(1) 所得正幂也不能任取，不能由此删去费用估计里的停时。
