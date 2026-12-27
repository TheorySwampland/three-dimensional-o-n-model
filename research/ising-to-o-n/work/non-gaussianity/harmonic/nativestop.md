# 带权的真实三荷响应可用于任意停法

**研究推导，待复核。** 取[实际系数的抵消](nativeclock.md#所用的矩及结论)中的三维最近邻零场球面、三四分量、偶周期磁化率端点同温周期热力学极限、W、宽二荷纪录、严格向外幂及当前有效图 $q$。沿用其 **H、M** 两个额外输入，仍令普通终窗 $f$ 与紧盒 $K_0$ 有固定第一坐标间隙。下面只再要求两根桥之间一份带权弦的一致可积性。

## 假设和结论

$V_q(W,f)=1$，$\nu=\mu_{W,f}^q$，$\Pi$ 在 $q$ 上开一根 $W\to f$ 及一根 $f\to f$ 的共表桥，不归一。$p$ 表一根弱桥的末图，$p_*$ 表两条同读以后的末图，$L,L'$ 为两份定标占时。用[实际增量和折扣](nativeclock.md#所用的矩及结论)
$$
       \gamma=\frac{\sqrt{k_s}}{\sqrt3\, b_s},\qquad
                    \chi_i=(1+h_i+b_i+a_i)^{-1}.
$$
所有 $i,j$ 限于 $sK_0$。另作以下假设。

* **S**　对第一坐标间距有正底的两座固定小盒 $X,Y\subset K_0$，
$$
        S_{XY}=\frac1{m^2\gamma^2}
              \sum_{i\in sX,\ j\in sY}
                   \chi_i\chi_j T_i T'_j V_{p_*}(i,j)
                   \quad\text{在 }\Pi\text{ 下统一可积}.           \tag{1}
$$
$T_i,T'_j$ 分别为两桥原始时间，$m=s^3 b_s$。这里只计一枚弦，不要求它与普通桥的总时间乘积有界。其一次均值有界由[两路换接](../fock/prong.md#在两路之间接弦)和[共表两次响应 (3)](nativeclock.md#两次指定配法)已经给出。

设 $\sigma$ 为任意[真实停法](shellclock.md#结论)，按该报告选 $D\subset sK_0$，未停或已结束时为空。则
$$
 \boxed{\quad
  \mathbb E_\nu\frac1m\sum_{i\in D}B_i^p(f,f)\to0
      \quad\Longrightarrow\quad
         \mathbb E_\nu\left[\frac1m\sum_{i\in D}T_i^{>\sigma}\right]^a
                               \to0\quad(1\le a<\infty).
       \quad}                                                       \tag{2}
$$
幂在期望内，$B_i^p(f,f)=\langle z_i^2\bar z_f^2\rangle_p/2$。最后一节将此式传回终窗覆盖 $K$ 时的[绝对连续性 (6)](../frame/column.md#尚未消去的量)。

## 空间等式确定带权时间的位置

只计 $sK_0$ 中的定标时间，把该钟线性映到 $[0,1]$，当前时刻记为 $u(t)$。保留
$$
 \Lambda_s=\int\delta_{(u(t),I_t/s)}\,dt,\qquad
      \mathcal T_s=\int\delta_{(u(t),I_t/s)}
             \chi_{I_t}\frac{V_p(I_t,f)}{\gamma}\,dt .
$$
零总时间时均取零。分段把 $K_0$ 略作扩大也可，仍保留同 $f$ 的间隙。记 $\mathcal R_\chi$ 为 $\mathcal T_s$ 的空间边缘。由 M 和[时间高矩](../frame/restart.md#多添普通桥)可取联合弱聚点，省略下标。终窗 $f$ 不覆盖 $K_0$ 时，普通弱桥在该区的所有只涉及实际路径的零测集结论及高矩，可用一根覆盖二者的较大光滑正窗。事实上改窗后的路径测度只乘终点权比及定标常数，这两个因子均有界，后者由[换胞 (1)](../frame/adjacent.md#结论)保证。所有极限中的支配结论均可先联取较大窗下的路径律并转移。

令 $h$ 为 $h_i$ 沿格胞的一次强极限，$p_f=G*f$，则
$$
   \boxed{\qquad
          \mathcal T(du,dx)=
                 \frac{p_f(x)}{1+3h(x)}\,\Lambda(du,dx).
         \qquad}                                                    \tag{3}
$$
先对空间边缘应用[改价抵消 (2)](nativeclock.md#所用的矩及结论)。$a_i-h_i$ 依测度趋零，$b_i-h_i$ 一次趋零，故 $\chi_i$ 依格胞测度趋于 $\chi(x)=1/(1+3h(x))$。由该文 (4)，$L$ 在格点的期望密度为 $\alpha b_i p_i$，一致可积。因此可把 $\chi_i$ 换成 $\chi$ 的任意充分精细的有界连续逼近，先按期望一次误差，再在聚点用 $\mathbb E L(dx)=\alpha h(x)p_f(x)\,dx$ 还原。这给出空间边缘 $\chi p_f L$。特别它在边界上为零，且同 $L$ 互相绝对连续；不需 $h$ 有上界。

### 把空间等式传给时间

用[小壳钟 (7)](../fock/clockmap.md#空间恢复时间)的核 $k_{r_l}$，$\sum_l\|k_{r_l}\|_1<\infty$。对 $\Lambda$ 几乎每个 $(u,x)$ 有
$$
       \frac1n\sum_{l=1}^n\int k_{r_l}(y-x)\Lambda(dv,dy)
                              \longrightarrow2\delta_u(dv)
                         \quad(n=2^j\to\infty).                     \tag{4}
$$
对 $\mathcal T$ 几乎每个 $(u,x)$，左边总量已趋二，因为空间边缘同 $L$ 等价。以下说明为何仍集中在相同时间。只需在第一坐标**两两互离**的三点上用格点价格，无须给出同高处的三荷短边估计。

取 $i,j,l$ 三处互离的第一坐标，另要求 $l$ 与 $i,j$ 两处的高度间隙至少 $\delta s$，后一个条件始终保留。以 $T_{i\to l\to j}$ 表三次原始有序切口。把
$$
    \frac{\chi_i}{b_s^3\gamma}
     \mathbb E_\nu\big[(T_{i\to l\to j}+T_{j\to l\to i})
                                            V_p(i,f)\big]
$$
按[有锚点的两种配法](shellclock.md#从位置恢复响应的时间)放大到
$$
       \frac{2\chi_i}{b_s^3\gamma}
               \langle z_i^3 z_j^2\bar z_l^2\bar z_W\bar z_f^2\rangle_q .
$$
这份平面表里的 $i,j$ 同号，没有 $ij$ 短边。由[三荷弱腿改价 (1)–(2)、(9)](nativeweak.md#只在三次的位置付额外费用)，按 $i,j,l$ 格胞一次误差换成参考式。确实 $d_3 d_2^2/(b_s^3\gamma)=\alpha^3$，而
$$
              \chi_i Z(3,2,2)\lesssim
                         1+h_j+b_j+h_l+b_l
$$
一致可积。参考中弱腿只接 $i$ 或 $j$，前者的改价乘 $\chi_i$ 至多一，后者至多 $h_j$。故在极限的三点读数中有上界 $C_\delta(1+h(y))$，$y$ 对应 $j$，常数与 $i,j$ 的高度间隙无关。

在聚点先用非负连续测试及严格开时间次序读此上界。由空间边缘等式及 $L$ 的无原子高度边缘，$\mathcal T\otimes\Lambda\otimes\Lambda$ 也不带任何两枚同高的质量，故可在极限中去掉 $i,j$ 的间隙。给定两段正距时间区间 $J,J'$，其间选一段非空开区间 $B$。在 $J$ 用 $\mathcal T$，$J'$ 用 $\Lambda$，$B$ 用 $\Lambda$ 放锚，保持锚的高度同另两点相隔 $\delta$。乘 $k_{r_l}(y-x)$ 再积分，期望上界为 $C'_\delta\|k_{r_l}\|_1$。因锚点区间具有正时间质量且高度边缘无原子，给定 $x$ 总可选有理 $\delta$ 使与 $x$ 的间隙超过 $2\delta$ 的锚有正质量。对充分小的壳它也同 $y$ 有所需间隙。因此同[两段之间放一枚锚](../fock/clockmap.md#两处近点之间没有第三份远时间)一样，
$$
          \sum_l\int_{J'} k_{r_l}(y-x)\Lambda(dv,dy)<\infty
                    \quad\text{对 }\mathcal T|_J\text{ 几乎处处}.
$$
以可数区间穷竭，得到 $\mathcal T$ 几乎处处的 (4)。用 (4) 左边的一次时间矩除以二，即由空间点和样本恢复同一个时间。两份空间测度的关系至此给出 (3)。

## 只用弦的一致可积性

令 $\tau_s$ 是到报告时已走完的盒内钟比例，未报告时置一。另保留
$$
            M_s(dv)=\int_{t>\sigma,\ I_t\in D}
                                  \delta_{u(t)}(dv)\,dt .
$$
有 $M_s(dv)\le L(K_0)\,dv$ 且支于 $[\tau_s,1]$。取 $\epsilon>0$ 固定。下面证明
$$
  \mathbb E_\nu\!
     \iint_{\tau_s<u<v,\ M_s((v,1])>\epsilon}
                             d\mathcal T_s(u,dx)d\mathcal T_s(v,dy)
                                      \longrightarrow0 .           \tag{5}
$$
先限两位置在第一坐标互离的两盒 $X,Y$。用[共表双臂的替换](nativeclock.md#一条桥的弦与两次单独响应)，两次末图磁响应的乘积可换为
$R_p(i,j)=\langle z_i z_j\bar z_f^2\rangle_p/2$。两者之差非负，故带上这份筛选的积分误差不增。

按[两刀卸段](../fock/quench.md#单桥上的消失)，从 $W$ 到第一切口 $i$，接一支至 $f$ 作新弱桥；另一支自 $f$ 倒走到第二切口 $j$，再接原末段走到 $f$ 作新普通桥。卸下的 $ij$ 段是余表的弦。$D$ 由第一切口以前的真实报告选出，仍等于新弱桥上的该读数。$\chi_i,\chi_j$ 都由初始图和固定端决定，不变。普通桥含原末段的全部实际时间，故其 $L'(D)>\epsilon$。去除其余限制，所得上界为
$$
                    \int S_{XY}\mathbf1_{\{L'(D)>\epsilon\}}\,d\Pi.
$$
先读新弱桥，$\int L'(D)\,d\Pi$ 正是 (2) 的前提左侧。因此由 S 上界趋零。用有限盒积和 M 的高度近对界撤去间隙，即得 (5)。这里先对剩余时间取门槛，没有以 $S_{XY}L'(D)$ 作上界。

在任一联合聚点，$M(dv)\le L(K_0)dv$，支于 $[\tau,1]$。对固定 $\epsilon$ 的条件 $M((v,1])>\epsilon$ 在 $[0,1]$ 的相对拓扑下是严格开条件，可先用连续下逼近。因此 (5) 给极限中相同的非负积分为零。若 $M(1)>0$，可选有理 $\epsilon>0$ 和 $v_0>\tau$ 使 $M((v_0,1])>\epsilon$。但 (3) 说明 $\mathcal T$ 的时间边缘与 $L(K_0)\,du$ 等价，故在 $\tau<u<v<v_0$ 的二次积分严格正，矛盾。于是 $M=0$，用弱桥总时间高矩即得 (2)。

## 恢复覆盖盒的终窗

现在把原终窗记为 $F$，$K\Subset\{F>0\}$，$V_q(W,F)=1$。只要求 H、M、S 对上文的分离版本成立，所需的弱端按每份分离终窗重新归一。若
$$
             \mathbb E_{\mu^q_{W,F}}\frac1m
                       \sum_{i\in D} B_i^p(F,F)\to0 ,
$$
取任意 $K_0\subset K$ 及 $0\le f\le F$ 与 $K_0$ 高度互离，且 $f$ 为固定非零光滑窗。按[换胞](../frame/adjacent.md#结论)，$V_q(W,f)$ 有正底与上界。改取 $W'=W/V_q(W,f)$，路径律只乘真实终点 $B$ 上的 $f(B)/F(B)$ 再除以此常数。$B_i^p(f,f)\le B_i^p(F,F)$ 由原始配对非负性。因而 (2) 给出报告以后 $D\cap sK_0$ 的时间，乘上这份终点权后期望趋零。原停法可仍按原来的规则与固定资料读取。

用有限个这样的分离乘积覆盖 $K$ 与终窗支撑中高度间隙大于给定 $\epsilon$ 的位置对即可。具体可将紧支光滑 $F$ 乘一组光滑剖面，各剖面在所需小盒内为一，必要时略扩大盒，仍保持间隙。零质量的子窗略去。余下位置对的时间期望趋零于先格距再 $\epsilon\downarrow0$，由[一访与真实终点的联合一次极限](../frame/restart.md#结论)，或由时间的高度边缘无原子和总量高矩。因此 (2) 的结论在覆盖窗 $F$ 上也成立。再用[真实停法以后的换端](../frame/column.md#尚未消去的量)，内区全部有序时间和真实终点有[正二荷比时的参考密度](shellclock.md#有序标记)，此处条件改为 H、M、S。
