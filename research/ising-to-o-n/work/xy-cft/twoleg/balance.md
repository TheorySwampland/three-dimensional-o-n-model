# 两团可用不同宽度的零场选阶判据

**原格推导，待复核。** 沿用[两团的留盒比较](shell.md)，取 W、H。对[普通桥命中常数](../wire/hard.md)给出一个只涉及全格磁窗及两个自由盒内核的充分条件。两端 $x,y$ 仍任意弱，可重合。这里不预设任一高荷有标度极限。

## 三项读数

取固定整数 $k_*\ge 1$，$0<\eta<1/6$。$K$ 充分大，$s\ge 2K$，设
$$
 r=\lfloor s/K\rfloor,\quad d=\lfloor sK^{-\eta}\rfloor,\quad
              d\le D\le\lfloor l'/2\rfloor .
$$
$l'$ 如[留盒比较](shell.md#联合响应)。以 $u_t$ 表 $Q_t$ 上的均匀概率，
$$
       A_t=\sum_w u_t(w) z_w/a_t,\qquad
       a_t^2=g_t=E_\infty z_0\bar z_{t e_1},\qquad Z_{j,t}=A_t^j.
$$
$z_i=e^{\mathrm i\theta_i}$，$\vartheta_s$ 为第一坐标等于 $s$ 的整面反射，只作用于位置。记
$$
 F_j=E_\infty[Z_{j,d}\vartheta_s\bar Z_{j,D}],\qquad
 m_{j,t}=M(Z_{j,t}),\qquad F_0=m_{0,t}=1 .
$$
每个 $A_t$ 的各次出现都按独立位置求和。取 $1\le k\le k_*$。考察
$$
      \rho=\frac{F_k}{m_{k,d}m_{k,D}},\qquad
      Y=\frac{F_{k-1}}{F_k},\qquad
      P=\frac{m_{k+2,d}m_{k,D}}{F_k}.                             \tag{1}
$$
因全格中相应的复荷矩严格正，上述分母非零。比如可在一个有限连通子图上按任意整数流配出所给的源，再用 Ginibre。$m_{j,t}$ 非零也由[分离盒 (1)](../screen/period.md)及自身的镜像配对可知。

## 结论

设 $c,B>0$ 固定，$\rho\ge c$，$Y\le K^B$。令 $L$ 为固定且充分大的数，容许依赖 $c$。对任意 $\epsilon>0$，有
$$
 \boxed{\quad
 \Lambda_L(s)\le 1+C_\epsilon\left[
       (s/d)^2(s/D)^3\,\frac{g_s}{a_d a_D}\, Y
       + \Lambda_L(r)\Lambda_{\le s}^{1+\epsilon}
                        K^{5-3\eta}\frac{g_d}{g_r}\,P\right] .
 \quad}                                                            \tag{2}
$$
$K$ 可随 $s$ 增长。常数和 $K$ 下限可依赖 $k_*,B,c,L,\eta,\epsilon$，不依赖 $s,K,D$。不想用 (6) 的幂时，第二项中的 $\Lambda_{\le s}^{1+\epsilon}$ 可逐图改回 $C_{G,Q_{8s}}(x+y)/H_0$ 再取上确界。$H_0=0$ 的图无须计入。

例如在任意一列 $\Lambda_L(s)=\Lambda_{\le s}=M\to\infty$ 上，若均能沿子列选到上述参数，$K\to\infty$，且
$$
                  K^{5\eta}Y=o(M),\qquad
                  M^{1+\epsilon}K^{5-3\eta}P=o(1),                \tag{3}
$$
就有 $\sup_s\Lambda_L(s)<\infty$。这里 $L$ 须一次取定，(1) 中的 $c$ 也须预先给定。确实无界时由各半径有限有这样的纪录列。将 (2) 除以 $M$，用 $g_s\lesssim a_d a_D,\ g_d\lesssim g_r$，与 (3) 矛盾。若能对某个 $A$、$A'>0$ 和所有区间内的 $K$ 做到
$$
        Y\lesssim K^{A+A'},\quad P\lesssim K^{-2A},
                \qquad A-A'>5+2\eta,                                   \tag{4}
$$
则可在纪录列上取 $K=\lceil M^\xi\rceil$，其中
$$
          \frac{1+\epsilon}{2A-5+3\eta}<\xi<
                                  \frac1{A+A'+5\eta}.
$$
先取 $\epsilon$ 小保证有这样的 $\xi$。由[对数幂上界](../fractal/series.md#小盒接触及两阶接线)，只需处理 $K$ 不超过 $\log(2+s)$ 的某一固定次幂。尚未证明 (3) 的选取。这一判据的用处在于，若第二团比第一团宽，增加两枚正腿只在第一团损失，减少一对却在两团各去一枚。两档的反射配对 $\rho$ 是必须保留的条件。

## 亏损合计

在原图上用[单份桥插入](../marked/packet.md)的 $H_0=\Gamma_s^{-1}\int T_{Q_{10s}}d\mu_{xy}$。取格网 $d\mathbb Z^3$ 上所有中心 $c_i$，使 $Q_{\lfloor 3d/4\rfloor}(c_i)$ 碰到 $Q_{3s}\setminus Q_{2s}$。在每座小区中以 $r$ 网格、半径 $r$ 的盒 $J$ 覆盖，取碰到小区的盒即可。$K$ 足够大时，这些 $10J$ 均在 $Q_d(c_i)$。每一小区共用一对概率窗
$$
                  U_i=u_d(\cdot-c_i),\qquad
                  V_i=u_D(\cdot-c_i-2s e_1).
$$
两座磁团满足[留盒比较](shell.md#联合响应)的几何。小区数至多 $C K^{3\eta}$，所有 $10J$ 有界重叠。

用 $F_{j,i}^G$ 表平移后的归一磁矩在当前图上的值。由 $\rho\ge c$、[留盒 (5)](shell.md#单镜面上的量)及 Ginibre，
$$
               F_{k,i}^G\ge F_k/2,\qquad F_{k-1,i}^G\le F_{k-1}.
$$
设 $\widehat F_{k,i}$ 是读完 $\mu_{xy}$ 整桥以后的磁矩，$\mathcal A_i=\{\widehat F_{k,i}\ge F_{k,i}^G/2\}$。由[全表亏损 (1)](../row/loss.md#保留同号两枚远腿)，
$$
          \mu_{xy}(\mathcal A_i^c)\le
              C\,\frac{Y}{a_d a_D} C_G(x+y-U_i-V_i).
$$
写 $f$ 为 $Q_{10s}$ 上均匀概率。因 $\sum_i U_i(z)\le C d^{-3}$，$\max_i V_i(w)\le C D^{-3}$，这里逐点求和仅给 $(s/d)^3(s/D)^3 f\otimes f$。还可以不对小区取并。每条真路只保留以下一组小盒。对间距 $10r$ 的各个整数半径，在 $2s$ 与 $3s$ 之间首次进到该半径时，选一座该入口所在的小区及其中一座包含它的小盒 $J$。一座小区至多中选 $Cd/r$ 次。故坏小区占据至少固定比例的选中小盒时，质量至多
$$
   C\frac ds\sum_i\mu_{xy}(\mathcal A_i^c)
    \lesssim (s/d)^2(s/D)^3 \frac{g_s}{a_da_D}Y H_0 .             \tag{5}
$$
末步用[双窗合并 (1)](../wire/pair.md#结论)。

## 附加路避开多数已选小盒

固定整条真路后，以 $\mathcal J_i$ 表该小区中按上述规则选出的小盒。在 (5) 的例外以外，保留满足 $\mathcal A_i$ 且 $|\mathcal J_i|\ge K^{1/2}$ 的小区。后一个条件至多另舍去 $C K^{3\eta+1/2}=o(K)$ 座选中盒。每个保留小区在真路扣时后的实际 $k$ 路展开中，限制到附加路碰到过半数 $L_0 J$ 的质量至多 $F_k/8$。这里 $L_0$ 在 $K$ 以前取定，足供[原格命中常数](../wire/hard.md)及[双窗反向 (1)](../wire/loss.md#结论)使用。以下说明此限制的费用。

先取任意 $u\in Q_d(c_i),v\in Q_D(c_i+2s e_1)$。每条 $u\to v$ 附加桥所碰的 $L_0J$ 数记作 $N$。在任意削弱的余图上有
$$
                   \int N^n\,d\mu_{uv}\le C_n g_r(1+\log K)^n         \tag{6}
$$
对每个固定正整数 $n$ 成立。照[分层选择 (4)–(6)](../marked/layers.md#沿一枚真路选盒)，各层只取一座小盒，故任一半径 $t$ 盒中所选中心数至多 $C(1+t/r)$。距 $u$ 为 $O_{L_0}(r)$ 的只有固定个，二点总量至多 $C g_s$。其余按距 $u$ 为 $t$ 到 $2t$ 分组，$t$ 倍增，至 $O(d)$ 为止。在同一组对 $n$ 元组用[多盒访问 (1)](../report/route.md#多次访问估计)，这次两个普通端各给一份 $a_t$。确实 $u,v$ 到全部目标距离均至少 $t$ 的固定倍。生成树的叶子行和由 $2\gamma>1$ 一致有界，根的 $O(t/r)$ 种选择被 $(r/t)^{2\gamma}$ 吸收。于是每组的 $n$ 次矩至多 $C_n g_t$。对组用 $L^n$ 三角即得 (6)。

若有过半数目标未保留，可指定其中一条附加路碰到至少 $K^{1/2}/(2k)$ 座。先抽它，其余 $k-1$ 条按全格放大。以原来的归一化计算，这部分质量除以 $F_k$ 至多
$$
       C_n K^{-n/2}(1+\log K)^n\frac{g_r}{a_d a_D}Y .
$$
由正规变化 $g_r/(a_da_D)\le C K^2$。取 $n>2(B+3)$，再取 $K$ 足够大，便有上文所需的 $1/8$。这一证明不要求逐个 $L_0 J$ 被所有附加路同时避开。

## 反读附加路

每一真路上对保留小区有 $\widehat F_{k,i}\ge F_k/4$。由 (6)，在该展开中至少 $F_k/8$ 的质量使过半或恰一半的小盒未被碰到。对各小盒的回避质量求和，交换真路和各条附加路的读取次序。按[逐盒换序](../marked/layers.md#每座盒分别改换次序)和[零场实际配对 (5)](../marked/packet.md#改换先后次序)，放宽真路上的入选要求后，除去 (5) 例外的命中质量至多
$$
  \frac{C}{K F_k}\sum_i \sum_{J\text{ 属于 }i}
              \int_{\text{全部避 }L_0J}
                      \mu^p_{xy}\{\text{碰 }J\}\,d\nu_i .
$$
$\nu_i$ 是原图上两团之间全部实际附加路的测度，含 $a_d^{-k}a_D^{-k}$，$p$ 为扣去它们以后留下的振幅。令 $f_J$ 为 $10J$ 的均匀概率。在余图用 $\Lambda_L(r)$，再用双窗反向，最后放开附加路的回避及配偶限制。上式至多
$$
       \frac{C\Lambda_L(r)}{K F_k g_r}
        \sum_i\sum_{J\text{ 属于 }i}
         \frac{C_G(kU_i+2f_J-kV_i-x-y)}
                            {(a_d a_D)^k}.                         \tag{7}
$$
这里 $2f_J$ 指两枚独立标签。每区有 $\sum_{J\text{ 属于 }i} f_J\otimes f_J\le C(d/r)^6 U_i\otimes U_i$，因 $10J$ 重数有界。由磁矩非负性先换掉两枚标签，再按[两团及联合响应 (1)、(6)](shell.md)收取各项。于是 (7) 至多
$$
     C_\epsilon\frac{\Lambda_L(r)\Lambda_{\le s}^{1+\epsilon}}{K}
        K^{3\eta}(d/r)^6\frac{g_d}{g_r}\,P\, H_0 .
$$
由 $d/r\lesssim K^{1-\eta}$ 得 (2)。两弱端未被拆开，$P$ 只用了 $k+2$ 与 $k$ 阶的自由盒预测，适用于任意固定完整比例下满足 (1) 中下界的磁团。

特别地，若 $d=D$，且连续数阶 $m_{j,d}$ 各与 $t_s(Z_{j,d})$ 可比，则 $Y\asymp(m_{k-1,d}/m_{k,d})^2$，$P\asymp m_{k+2,d}/m_{k,d}$。只用一次最大值选阶，两项的幂可能恰好抵消。上述推导未将同宽两团的 Cauchy 界当成两次独立增益。
