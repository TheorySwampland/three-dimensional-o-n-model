# 长空带上的单臂与切口密度都趋于常数

**研究推导，待复核。** 采用[三组共同平移](plain.md)的三维零场、$N=3,4$、偶周期磁化率端点同温周期热力学极限、W、宽二荷纪录、严格向外幂与真面幂次间隔报告。保持单位胞 $D$、定标与记号，取 $h_s,a_s,Q_s$ 的一份共同极限 $h,a,Q$。$h,a$ 是非负多项式，在 $D$ 上积分一。$Q$ 是两臂的联合终点密度，按实际一访 $A_D=1$ 定标，沿全空间每个紧盒取弱一次极限。写 $G$ 为 $g_s$ 定标的分离磁核。

## 所用的外尺度

先假定 $\int_{\mathbb R^3}G=\infty$，则有
$$
                  \boxed{\qquad h\equiv1 .\qquad}                  \tag{1}
$$

对以下两项再假设存在无界的固定倍率 $r$，在每一倍率上先令 $s\to\infty$，且满足下列条件。

* $\lfloor rs\rfloor$ 也是统一常数的宽二荷纪录，严格向外幂的常数也统一。可另用 $\rho'<2$。同一份入口的 $q$ 在这些尺度上保留[局部高矩](../harmonic/fieldclock.md)及[双臂定价](double.md#归一和小集)的有效性，所用常数对这些 $r$ 一致。
* 只涉及每个 $r$ 上一座边长 $r$、中心不变的扩大胞 $rD$。所有这些检验可按[实际的有限精度次序](../frame/baseline.md#如何取有效尺度极限)加入，只先读任意固定有限份。这里不声称每一列原尺度都有这些倍率。

则
$$
       \boxed{\qquad a\equiv1,\qquad
              Q(x,y)=q_0+\psi(x-y)\quad\text{几乎处处} .
              \qquad}                                               \tag{2}
$$
其中 $q_0\ge0$，$\psi$ 有界、连续、对称、$\psi(0)=0$ 且为条件负定函数。因此 $h_s$ 与 $a_s$ 在每个紧盒上**格点一致**趋于一。$q_0$ 是共心小球上的平均取极限，未把两个格点先合在一起。若用[指定一臂的一访式](../harmonic/facing.md#结论)，其中的额外项按本页单位也是常数。

## 只用单臂的两个矩

取非负光滑非零概率窗 $f$ 支在 $D$ 的内部，令 $p_f=G*f$。用单臂 $\mu^q_{U,f}$，弱端 $U$ 已调成对 $D$ 的单臂质量一。按[单臂有序二访](../frame/restart.md#结论)，对固定 $r\ge 8$，在 $r/2\le |x|_2\le 3r/4$ 的壳 $S$ 读定标时间 $L_S$，一、二次积分趋于
$$
        I_1=\alpha\int_S h(x)p_f(x)\,dx,\qquad
        I_2=2\alpha^2\iint_{S^2}
                    h(x)G(x-y)p_f(y)\,dx\,dy,\qquad\alpha=1/\sqrt2 .
$$
可用更大的固定光滑窗先盖住 $f$ 和壳，换归一时还原同一个 $U$。总质量趋于 $\int f h$。故 $I_1^2\le I_2\int f h$。

若 $h$ 的次数为 $j$，非负的最高次项在单位壳的积分严格为正。写 $H(r)=\int_{|x|\le r}G(x)\,dx$，由径向不增与局部可积性，
$$
     I_1\gtrsim r^{j+3} G(r),\qquad
     I_2\lesssim r^j H(2r)^2\lesssim r^j H(r)^2 .
$$
而在二进 $r\to\infty$ 上，$\sum r^3G(r)/H(r)=\infty$，因为 $H(2r)-H(r)\lesssim r^3G(r)$ 且 $H$ 无界。这与 $j>0$ 时的 Cauchy 界矛盾。故 $h$ 为常数，证明 (1)。

## 一枚固定小终窗上的大盒时间

以下使用所给的扩大胞。对非负测试在 $s$ 尺度上仍记 $L=T/(s^3 b_s)$。保留 $D$ 上的两枚普通窗 $F$，即
$$
       \Pi=\Pi^q_{(U,F),(P,F)},\qquad \|\Pi\|=M_s,\qquad
                            M_s\asymp1 .
$$
记 $v_r=|rD|^{-1}\mathbf1_{rD}$，$v_1=\mathbf1_D$，设 $j$ 是多项式 $a$ 的次数。则沿指定的 $r$，
$$
 \begin{aligned}
         Q(v_r,v_r)&\asymp r^j,\\
   \limsup_s\int \frac{L^1_{rD}+L^2_{rD}}{r^3G(r)}\,d\Pi
                &\lesssim_k r^{(6+j)/k}
                     \qquad(k\text{ 为任意充分大固定奇数}).
 \end{aligned}                                                       \tag{3}
$$
事实上写 $s'=\lfloor rs\rfloor$，用[分离二荷与磁核](../frame/rigid.md#分离词)，
$$
      g_{s'}/g_s\longrightarrow G(r),\qquad
      b_{s'}/b_s\longrightarrow G(r).
$$
故在 $s'$ 单位，保持 $U,P$ 不变，直连一访 $A'$ 和两臂质量 $M'$ 满足
$$
          A'\longrightarrow\frac{\int a v_r}{G(r)},\qquad
          M'\longrightarrow\frac{Q(v_r,v_r)}{G(r)} .
$$
舍入时可按 $s'$ 取整盒，因为在 $s$ 的任一固定紧区有局部一致可积性。$a$ 非负，$\int a v_r\asymp r^j$。且扩大胞上 $a$ 的最大值至多是平均的固定倍数，常数与 $r$ 无关。由[一访集中判据](double.md#结论)知 $M'\asymp A'$，常数也可统一。具体若无此下界，可取越来越大的固定倍率，再在每一倍率选足够晚的 $s$，保留归一密度上界，以及所需有限阶有效性与增长常数。沿对角列 (1) 的集中结论与归一密度有界矛盾。此处 (1) 指所引判据。

大胞单位的普通终窗为 $F'=\mathbf1_{s'(D)}/((s')^3\sqrt{g_{s'}})$，其中 $s'(D)$ 表同心扩大后的格胞。故 $F\le C r^3\sqrt{G(r)} F'$（充分晚时）。本段 $k$ 次时间只在原来 $\Pi$ 的两枚终窗处放大到 $F'$，费用只出现**两次**。
用[整盒时间高矩 (1)](../harmonic/fieldclock.md#全部实参数共用的高矩界)在零场取值，便有
$$
    \limsup_s\int\left(\frac{L^1_{rD}+L^2_{rD}}{r^3 G(r)}\right)^k d\Pi
           \lesssim_k r^6G(r)\limsup_s(A'+M')\lesssim_k r^{6+j}.
$$
时间区域也可直接取 $s'(D)$，或对舍入差额用固定 $r$ 时更高阶的[薄层界](../harmonic/layerspread.md#任意集合与任意层)去掉。由 $\Pi$ 的总量界得到 (3)。

## 固定终窗反推一访多项式

按[一枚时间附在一条臂上](../harmonic/facing.md#结论)，在每个固定紧盒内按比例扩大所有测试区域，最后仍以 $s$ 为单位。该式的 $Q,\tau$ 同乘当地双臂质量，终窗再各限制为 $F$，故有
$$
 \begin{aligned}
       \lim_s\frac12\int (L^1_{rD}+L^2_{rD})\,d\Pi
         &\ge\alpha\int_{rD} p_{v_1}(x) Q(x,v_1)\,dx\\
         &\ge c\,r^3G(r)\,Q(v_r,v_1).
 \end{aligned}                                                       \tag{4}
$$
第一步只用该式余项非负。测试区域可先取到含 $rD$ 于内部，外腿普通行的归一变化只在余项的比中出现。极限测度有密度，故可用盒指示。第二步是 $p_{v_1}\gtrsim G(r)$ 在 $rD$ 上的一致下界，因三维单位胞外接球半径 $\sqrt3/2<1$，$r$ 取充分大。

由于 $h=1$，将[负型 (1)](plain.md#保留一根外端的负型)用于 $v_r-v_1$，有
$$
          Q(v_r,v_r)+Q(v_1,v_1)\le2Q(v_r,v_1).
$$
由 (3)–(4)，$r^j\lesssim_k r^{(6+j)/k}$。取 $k$ 充分大，得 $j=0$，证明 $a=1$。

### 两枚终点一起移动

对任意非负连续紧支概率窗 $f,l$，由[三角 (2)](singular.md#四标签)及 $h=1$，
$$
         Q(f_t,l_t)\le 2 Q(f_t,v_1)+2 Q(l_t,v_1).
$$
在 $t\in(r/2)D$ 上取平均，右边由 (3)–(4) 至多 $C_k r^{6/k}$，因为平移平均后的窗由 $8v_r$ 支配。左边是关于 $t$ 的非负多项式，故只能为常数。由紧支测试与共同平移不变性，$Q(x,y)=q(x-y)$ 几乎处处，$q$ 局部可积、偶且非负。这里的小写 $q(z)$ 只在本节表示差核。

由 $Q(v_r,v_r)\lesssim1$，有 $\int_{(r/2)D}q\lesssim r^3$。对任意两枚固定紧支概率窗 $f,l$，取足够大的 $r$，两支撑都在 $(r/4)D$ 内。用上式中 $t=0$，把参照窗 $v_1$ 换成 $v_{r/4}$，每项均由该积分界上控。故 $q$ 本质有界。

最后取子列使 $Q(v_r,v_r)$ 和 $Q(v_1,v_r)$ 收敛。因差核有界且 $v_r$ 的固定平移差一次范数趋零，任意实紧支测试 $u$ 上有
$$
              Q(u,v_r)-Q(v_1,v_r)\int u\longrightarrow0 .
$$
在 $u-v_r\int u$ 上取负型，令 $c=\lim_r(2Q(v_1,v_r)-Q(v_r,v_r))$，得到 $c-q$ 是正定分布。由 Bochner–Schwartz 定理其谱是正测度，且总量有限，因为用趋于单位点质量的高斯核测试时，实际积分由核的本质上界控制，而 Fourier 侧单调增到总量。因此 $q$ 有连续代表。取 $q_0=q(0)$、$\psi=q-q_0$，由 (1) 的负型或上述谱表示得 (2)。

由[一访附加项 (1)](../harmonic/facing.md#结论)的等号情形，在本页 $s$ 的单位下，该页的 $\lambda$ 和 $\tau$ 乘回双臂质量以后分别为 $2/\alpha$ 和 $1/\alpha-q_0$。这还没有证明 $\psi$ 或后一个常数消失。
