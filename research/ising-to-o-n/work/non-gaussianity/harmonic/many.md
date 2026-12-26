# 增长数目的指定桥保留整条路径时的场误差

**研究推导，待复核。** 任意有限零场铁磁球面图，固定有限 $N\ge2$，允许逐点确定的半径。沿用[强场桥的两个鞅](../continuation/hidden/flow.md#结论)。取非负窗 $f$，单轴读数 $M=\sqrt2\,s^1_f$ 方差为一，亏损 $d=1-\langle M^4\rangle_0/3$。在实际平方半径表 $a$ 上令
$$
 P_a(x)=\langle e^{\sqrt{2x}M}\rangle_a,\quad
 C_a(x)=(\log P_a)'(x),\quad B_a(x)=-C_a'(x).
$$
各图磁腿含实际半径，下标 $0$ 表初图。记 $\Pi_k$ 为从初图开 $k$ 条有编号的指定 $f\to f$ 普通桥的未归一共同测度，$a$ 为将这些桥的实际时间全扣后的余表。置
$$
                  R_a(x)=P_a(x)/P_0(x),\qquad
                     \Pi_k^x=R_a(x)\Pi_k .
$$
因此 $\Pi_k^x$ 是另留纵向实场但禁止指定桥接场端的测度。全部桥的端点、步列及停留时间都保留。允许 $k$ 随图增长。

## 结论

对任意 $k\ge1,\ x\ge0$，
$$
 \boxed{\qquad
          \int(\sqrt{R_a(x)}-1)^2d\Pi_k
                                \le C k(x+k)d .
        \qquad}                                                     \tag{1}
$$
常数是数值常数。特别当 $\tau=\sqrt d\to0,\ x=O(1/\tau),\ k\tau\to0$，有
$$
        \|\Pi_k^x-\Pi_k\|_1\lesssim \sqrt{k\tau}\to0 .
$$
范数取绝对质量。此处两边都在**同一张图**开 $k$ 条共表桥，没有替换为 $k$ 条独立样本。误差也适用于不看余表的桥集合试验和依全部这些桥确定的任何有界筛选。

记 $p_j=\|\Pi_j\|=P_0^{(j)}(0)$。下文用
$$
    1-j(y+j)d\ \le\
         \frac{P_0^{(j)}(y)}{P_0(y)}
                  =\|\Pi_j^y\|\le1,\qquad
                       P_0^{(j+1)}(y)\le P_0^{(j)}(y).              \tag{2}
$$
由[单窗磁源的根乘积](../largefield/remainder.md#图与记号)，$P_a(y)=\prod_\nu(1+\lambda_{a\nu}y)$，$\lambda_{a\nu}\ge0$。初图上 $\sum\lambda_{0\nu}=1,\ \sum\lambda_{0\nu}^2=d$。故 $\|\Pi_j^y\|$ 是以 $\lambda_{0\nu}/(1+y\lambda_{0\nu})$ 为质量的 $j$ 次不重号抽取的总量。逐步损失至多 $jy d+\binom j2d$，再添一次抽取只能减少质量，得 (2)。因而任意两份上述测度间的平方 Hellinger 距离均至多二。只需考虑 $k(x+k)d$ 小于某个数值常数。

## 两份保留余场的桥流

对 $z\ge0$，取总时间 $T_z=z+4k$，按[有标时的桥流](../continuation/hidden/flow.md#加入独立时刻)给每条桥独立标时，于 $[0,T_z]$ 依次读取。总数和全表的律为
$$
           \frac1{P_0(T_z)}\sum_{m\ge0}\frac{T_z^m}{m!}\Pi_m .
$$
令 $\mathbb P_z^u$ 是读到时刻 $u\le2k$ 的全历史概率。给定已读历史，余表仍记为 $a$。下一条桥的强度测度是
$$
          I_z^u(d\gamma)=\frac{P_{a'}(T_z-u)}{P_a(T_z-u)}
                                    \,d\Pi_1^a(\gamma),
                     \qquad a'=a-T^\gamma .
$$
$T^\gamma$ 是该桥的时间向量。强度总量为 $C_a(T_z-u)$。用 $H^2(\mu,\nu)=\int(\sqrt{d\mu}-\sqrt{d\nu})^2$ 表不带 $1/2$ 的平方 Hellinger 距离。给定同一历史，令 $r=T_x-u,\ s=T_0-u$。若 $x>0$，由[两实场的亲和度 (1)](../plateau/affinity.md#两个实场)，
$$
 \begin{aligned}
    H^2(I_x^u,I_0^u)
       &\le C_a(r)+C_a(s)
                -2\frac{\sqrt r C_a(r)-\sqrt s C_a(s)}{\sqrt r-\sqrt s}\\
       &=\frac{\sqrt r+\sqrt s}{\sqrt r-\sqrt s}[C_a(s)-C_a(r)]\\
       &\le(\sqrt r+\sqrt s)^2\sqrt{B_a(r) B_a(s)} .
 \end{aligned}                                                       \tag{3}
$$
首式先在当前余图把 $M$ 除以标准差再乘回，方差零时两强度同为零。末步由
$$
    C_a(s)-C_a(r)=(r-s)\sum_\nu
       \frac{\lambda_{a\nu}^2}{(1+r\lambda_{a\nu})(1+s\lambda_{a\nu})}
$$
及 Cauchy。保留两个不同分母，恰可各用一份历史律中的上鞅。

对每个 $u$，全历史律的平方 Hellinger 距离导数为
$$
      \frac d{du} H^2(\mathbb P_x^u,\mathbb P_0^u)
              =\int H^2(I_x^u,I_0^u)
                        \sqrt{d\mathbb P_x^u\,d\mathbb P_0^u}.       \tag{4}
$$
确实原历史被完整保留。时长 $du$ 内不跳使每份密度乘以一减去相应总强度乘 $du$，跳一次给两强度的几何平均乘 $du$。代入两份概率间的亲和度，再用 $H^2=2-2\int\sqrt{d\mu\,d\nu}$。固定有限图总强度统一有界，强度比中配分光滑，二次以上跳的误差为 $O(du^2)$。

按[二次变差的上鞅](../continuation/hidden/flow.md#累计一次增量)，
$$
           \mathbb E_{\mathbb P_z^u} B_a(T_z-u)
             \le T_z B_0(T_z)/(T_z-u)\le2d .
$$
将 (3) 代入 (4)，按几何平均的两因子用 Cauchy，得导数至多 $C(x+k)d$。于是
$$
               H^2(\mathbb P_x^{2k},\mathbb P_0^{2k})
                                 \lesssim k(x+k)d .                  \tag{5}
$$

## 在第 $k$ 次到达的换律

令 $G_k$ 为形状 $k$、速率一的 Gamma 律限制在 $(0,2k)$ 的部分，不再归一。其质量至少 $1/2$。在 $\mathbb P_z^{2k}$ 中保留第 $k$ 次到达发生的情形，读其时刻 $u$ 及前 $k$ 条完整桥，所得测度记作 $\rho_z$。比较测度取 $\nu_z=G_k\otimes\Pi_k^z$。由[停在指定条数的密度](../largefield/remainder.md#停在第-m-条桥)的直接展开，记 $y=T_z-u=z+q$，$2k<q<4k$，有
$$
 \begin{aligned}
       d\rho_z&=\frac{u^{k-1}}{(k-1)!}
                       \frac{P_a(y)}{P_0(T_z)}\,du\,d\Pi_k,\\
       \ell=\log\frac{d\rho_z}{d\nu_z}
               &=\log\frac{P_a(y)}{P_a(z)}-q+c,\qquad
              c=4k-\log P_0(T_z)+\log P_0(z) .
 \end{aligned}
$$
特别 $0\le c\le4k T_z d$。下面写 $\varepsilon=k(z+k)d$。有
$$
                 |\|\rho_z\|-\|\nu_z\||\lesssim\varepsilon .       \tag{6}
$$
事实上 $\rho_z$ 的时刻边缘相对 $G_k$ 的密度为
$$
        e^u P_0^{(k)}(y)/P_0(T_z)=
        [P_0^{(k)}(y)/P_0(y)]\exp\!\left(\int_y^{T_z}[1-C_0(v)]dv\right)
                                    =1+O(\varepsilon)
$$
由 (2) 及 $1-C_0(v)\le vd$。$\nu_z$ 的边缘同样由 (2) 得到。这里要求的是相对同一段 Gamma 律的误差，故不必另付未到达的尾概率。

取 $E=\{q^2 B_a(y)\le1/4\}$。在有界停时 $\min(u_k,2k)$ 用前节的同一非负上鞅，因剩余时间至少 $T_z/2$，有
$$
                   \int B_a(y)d\rho_z\le2d,\qquad
                   \rho_z(E^c)\lesssim k^2d .                       \tag{7}
$$
在 $E$ 上，各数 $q\lambda_{a\nu}/(1+y\lambda_{a\nu})$ 至多 $1/2$。按 $-\log(1-v)\le v+2v^2$ 计算得
$$
                \ell\le q(C_a(y)-1)+2q^2 B_a(y)+c .
$$
尤其
$$
                       \int_E\ell\,d\rho_z\lesssim\varepsilon .      \tag{8}
$$
说明一次项为何只付二阶费用。在全部时刻边缘逐点有
$$
         \mathbb E_{\rho_z}[C_a(y)\mid u]
                   =P_0^{(k+1)}(y)/P_0^{(k)}(y)\le1
$$
由 (2)。且
$$
         \int(C_a(y)-C_0(T_z))^2\,d\rho_z\le2d ,
$$
因为 $C_a$ 及 $C_a^2-B_a$ 在带余场的历史上是鞅，对 (7) 的同一停时先用停止时的全部记录估计再限制到有 $k$ 次到达的部分即可。因此从非正的一次项积分删去 $E^c$，费用至多
$$
      4k\big(\sqrt{2d\,\rho_z(E^c)}
                   +(1-C_0(T_z))\rho_z(E^c)\big)
                           \lesssim k^2d+k T_z d .
$$
这证明 (8)。若将中心直接取一并对整项求绝对值，在 $z$ 与 $k$ 均有界时会多损失一次平方根。

由 $e^{-v/2}\ge1-v/2$，
$$
   \int\sqrt{d\rho_z\,d\nu_z}\ge
                   \rho_z(E)-\tfrac12\int_E\ell\,d\rho_z .
$$
结合 (6)–(8) 得 $H^2(\rho_z,\nu_z)\lesssim k(z+k)d$。忘掉记录或限制在同一事件只使平方 Hellinger 距离减小。因此 (5) 给 $H^2(\rho_x,\rho_0)\lesssim k(x+k)d$。对 $\nu_x,\rho_x,\rho_0,\nu_0$ 用三角不等式，去掉共同的 $G_k$ 即证 (1)。

## 各桥的时间权

回到三维最近邻球面的[极点场](hybrid.md#结论)，固定有限 $N\ge4$，在偶周期磁化率端点先取周期热力学极限，假设 W，沿可积二荷纪录取主磁窗。$x=t^2/2$，$t^2\tau$ 在固定正紧区间，$\tau=\sqrt d$。对每条桥 $i$，记 $S_i$ 为同一内支非负钟的时间，钟率由 $R^{-3}/b_R$ 上控。则任意固定整数 $m,p\ge1$，
$$
 \boxed{\qquad
       \int\left(1+\sum_{i=1}^{m}S_i^p\right)|R_a(x)-1|\,d\Pi_k
                \lesssim_{m,p}\sqrt{k\tau},
                     \qquad m\le k,\quad k\tau\le c .
      \qquad}                                                       \tag{9}
$$
此处可取任何固定 $c<\infty$，常数也可依赖它。允许从 $k$ 个编号中预选任意 $m$ 个。事实上对整批 $k$ 条桥，平均时间矩 $k^{-1}\sum_{i=1}^k S_i^p$ 也有同一结论。

只需证 $\int S_1^{2p}d\Pi_k^z\lesssim_{p,c}1$ 对 $z=0,x$。先说明对 $k=1$，这个上界在 $0\le z\le c_*/\tau$ 的整个区间成立，其中 $c_*$ 为任意固定数。实场强度 $t'=\sqrt{2z}$ 有界时，用[局部带场界 (5)](local.md#大窗和局部尺度)的零额外腿版本及最近邻积分即可上控任意固定阶横向张量矩。单桥的 $2p$ 次时间矩由[带场的交替切口 (8)](../continuation/space/pole.md#普通平方和控制整桥的指数尾)上控于横向的 $\langle|Q_\perp|^{2p}|\zeta_f|^2\rangle_{t'}$，用 Cauchy 和横向磁矩上界即可。

在 $t'\to\infty$ 而 $(t')^2\tau$ 只设上界时，[单桥时间矩 (11)](hybrid.md#单桥的全部固定阶矩)的证明仍给有界性。为避免额外的剂量下界，说明推导中的改动。

* [局部能量及二荷总量 (1)–(3)](energy.md#结论)从一开始只要求剂量上界。因而[随机染色 (2) 及双访误差 (5)](paint.md#对桥颜色概率求一次系数)仍成立，使用 $t'\tau\lesssim1/t'$。
* [交错插值](point.md#一份可在极点尺度展开的量)在改变量时把 $\tau$ 换为 $\widehat\tau=C/(t')^2\ge\tau$，则每个根参数仍至多 $\widehat\tau/2$，最终的实参数为固定的 $C$。另外 $t'\lesssim R^{9/4}$，磁核二范数的小幂误差 $\tau^{\zeta/16}$ 至多是常数乘 $(t')^{-\zeta/8}$。因此[分离增量](paint.md#分离点的变换)和[全距离界](near.md#拉回点对的尺度)都可照用。
* [真实辅助腿的证明](hybrid.md#全表的负源)只用这些点界及原场的同号交错，故给横向的固定阶矩界。再比较随机染色的一次系数，就得到所需单桥时间矩界。这个推导没有用到 $t'\asymp\tau^{-1/2}$ 时才作的余图极限识别。

现令 $l=k-1\ge1$，$u=z+l$，$a$ 暂指仅扣去第一条桥的余表。其余 $l$ 条的积分给第一桥相对于 $\Pi_1^u$ 的密度
$$
        \frac{P_a^{(l)}(z)}{P_a(u)}\frac{P_0(u)}{P_0(z)}
              \le C\sqrt l\,\Pr(N_a=l),                            \tag{10}
$$
其中 $N_a$ 的概率母函数为 $P_a(z+l w)/P_a(u)$。上界用 $P_0(u)/P_0(z)\le e^l$ 和 Stirling 公式。$N_a$ 是独立 Bernoulli 变量之和，成功概率为 $l\lambda_{a\nu}/(1+u\lambda_{a\nu})$，故
$$
             \mathbb E N_a=l C_a(u),\qquad
             \operatorname{Var} N_a=l C_a(u)-l^2B_a(u).
$$
若 $l B_a(u)\le1/4$，则 (10) 有统一常数上界。均值小于 $l/2$ 时由 Chernoff 界，余下情形方差至少 $l/4$，用特征函数模至多 $\exp[-2(\operatorname{Var}N_a)\sin^2(\theta/2)]$ 再积分即可。

在坏集上使用
$$
               \int B_a(u)\,d\Pi_1^u\le C d\qquad(u\ge1).           \tag{11}
$$
事实上[反向实场 (1)](../plateau/current.md#带场的二次型界)取 $g=f$，得到
$\int(C_a(u)-C_0(u))^2d\Pi_1^u\le B_0(u)/u$。另一方面，
$$
 \begin{aligned}
       \int 1\,d\Pi_1^u&=C_0(u),&
       \int C_a(u)\,d\Pi_1^u&=P_0''(u)/P_0(u),\\
       \int(C_a(u)^2-B_a(u))\,d\Pi_1^u&=P_0'''(u)/P_0(u).
 \end{aligned}
$$
代入得 $\int B_a(u)d\Pi_1^u\le B_0(u)/u+C_0(u) B_0(u)+B_0'(u)$，末项非正。故坏集的 $\Pi_1^u$ 质量至多 $Cl d$。用 (10) 的粗界和 Cauchy，$S_1^{2p}$ 在此处所付至多
$$
      C\sqrt l\,(l d)^{1/2}
                       \left(\int S_1^{4p}\,d\Pi_1^u\right)^{1/2}
                                \lesssim_{p,c} l\tau\lesssim_c 1 .
$$
结合好集，得到所需的 $2p$ 次矩。最后对 $\sqrt{R_a(x)}-1$ 用 (1)，对带权的 $\sqrt{R_a(x)}+1$ 用此矩界，即得 (9)。任意固定条桥时间的固定次数乘积也可用总次数幂和上控。
