# 在时间切口后接入可缩小的磁窗

**研究推导，待复核。** 三维最近邻球面模型，固定有限 $N\ge3$，用[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$、W 及[宽二荷纪录](../arrival/mark.md)。这里给[跨盒切口](../twoplane/cut.md)一种只带一根远腿的替代读法。把另一根腿换成切口附近的窗，**每次缩窗都用窗在切口的普通二点响应重新定标**。只要缩小倍率固定，无旧权时换窗不改变切口质量的主项，也不改变切口以前的一访。短段有固定损失，长段有对缩小倍率一致的倒数长度界。没有证明按任意多层旧势作相对筛选后仍成立。

## 终点随切口移动

记 $F(a,b)=\langle z_a\bar z_b\rangle$、$z=s^1+\mathrm i s^2$，$g_s=F(0,se_1)$，$b_s^2=\langle z_0^2\bar z_{se_1}^2\rangle$，$q_s=b_s/g_s$，$m_s=s^3 b_s$。以下 $s\to\infty$ 是内纪录，外尺度 $R$ 也是宽纪录，$R/s\to\infty$。取远腿 $w_i=w_0(i/R)$，$w_0$ 固定非负非零光滑紧支，支撑在离开零的环带上。允许把内盒及远窗一起平移，并给 $w$ 乘任意正常数。记 $h=F(0,w)$。

取非负径向光滑紧支函数 $\kappa$，支在单位球内，径向不增且在原点为一。取格点 $b$，整数 $1\le r\le s$，用
$$
    D_r=\sum_z \kappa(z/r)F(0,z),\qquad
    k_{r,b}(z)=\kappa((z-b)/r)/D_r.
$$
$D_r\asymp X_r$ 由[盒和尺度比较](../twoplane/budget.md#包络和磁化率)所用的滑动红外界即得，不要求 $r$ 是纪录。最后一层 $k_{1,b}=\delta_b/F(0,0)$。在零场原图从 $w$ 到 $b$ 开一条桥 $\gamma$，再在余图 $a=\mathbf1-T^\gamma$ 上从 $b$ 到 $k_{r,b}$ 开一条桥 $\sigma$，读[共同时间](../traceaxis/active.md#普通链的绝对时间)。对固定非负连续紧支 $\chi$，定义
$$
   \mathcal A_{s,r}(J)=\frac{1}{s^3 h q_s}
      \sum_b\chi(b/s)\int J(b,\gamma) F^a(b,k_{r,b})\,d\mu_{wb}(\gamma).
                                                                    \tag{1}
$$
允许用有界直角盒的指标作 $\chi$。$J$ 只读到切口。$L_\gamma(v)=m_s^{-1}\int v(I_t/s)\,dt$，其中 $I_t$ 是未定标格点位置。一切式子均先在充分大的有限偶周期图使用，再送热力学极限。

沿[单弱端的共同子列](../arrival/transfer.md#宽纪录上的结论)，只要 $r/s\to d\in(0,1]$，就有一个与 $d$ 无关的数 $c\in[\alpha/2,\alpha]$，使
$$
 \boxed{\begin{aligned}
     \lim\mathcal A_{s,r}(1)&=c\int\chi(x)\,dx,\\
     \lim\mathcal A_{s,r}\big(L_\gamma(v_{b/s})\big)
       &=c\alpha\int\chi(x)\int G(y-x)v_x(y)\,dy\,dx .
 \end{aligned}}                                                      \tag{2}
$$
$G$ 是内尺度按 $g_s$ 定标的普通二点极限，$v_x(y)$ 在所用 $x$ 的紧区上连续且有共同紧支。可以在 (2) 的同一列上用任意多个固定 $d$。特别不必对 $q_R/q_s$ 给固定正下界。

为证 (2)，先把从 $w$ 到各普通终点 $z$ 的桥按 $1/(s^3h)$ 计数，保留 $z/s$ 为变量，限于任意固定紧区。即用[单弱腿一访及有序二访 (1)](../arrival/transfer.md#宽纪录上的结论)，取一枚在所需各处有正底的大窗，除去端点窗因子和公共定标常数。由[外尺度的固定倍率比较](../twoplane/regular.md)及 W 下的[分离核极限](../tensor/apply.md)，$h\asymp R^3g_R$。将 $w$ 平移 $O(s)$ 时，差的绝对值由 $O(s/R)$ 乘一枚更大的光滑外窗控制，后者在内盒各点的响应至多 $C h$。所以终点极限是 Lebesgue 测度。由[一根弱腿的相对矩 (4)](../twoplane/weak.md#第二端放到固定倍数的大胞)，平移开销对固定阶内区时间矩亦为 $o(1)$。于是标记与终点一起平移不改极限。去掉大窗后把一访写成 $\lambda(dy)G(y-z)\,dz$，则 $\lambda$ 也平移不变，因为 $G$ 严格正，在固定分离紧区可先除掉该核。由 $\alpha h_{\rm end}/2\le\lambda\le\alpha h_{\rm end}$，此处 $h_{\rm end}=dx$，有 $\lambda=c\,dx$。

将 $\sigma$ 接回 $\gamma$。切口是同一条桥的一个实际时间标记，其后仍可访问切口点。因 $D_r/(s^3g_s)\to I(d):=\int\kappa(z/d)G(z)\,dz>0$，接回后标记时间按 $m_s$ 定标，终点测试就是
$$
                 l_x(z)=\kappa((z-x)/d)/I(d),\qquad
                       p_{l_x}(x)=(G*l_x)(x)=1 .
$$
确实 $s^3g_s/(s^3h m_s)=1/(s^3h q_s)$，正是 (1) 的因子。随标记移动的测试可用有限个连续乘积测试一致逼近，固定 $d$ 后费用有界，由上一段相对矩即可。标记与终点或另一标记重合的对角在极限无质量，由一访、有序二访密度及最大胞估计。于是只留原切口时得 (2) 首式，再在原切口前加一枚时间标记得次式。这里没有把 $c/\alpha$ 取成一，真实终点的零时间质量在读切口时已自动剔除。

## 一座前方盒

取 $\int\chi>0$ 和一个非负非零光滑窗 $v$，支撑在 $\{y:1<|y|_2<2,\ y_1>1/2\}$。令 $v_x(y)=v(y-x)$。固定 $0<d\le1$，$r/s\to d$，则有 $\epsilon_d>0$，使
$$
     \limsup\frac{\mathcal A_{s,r}
                   (\exp[-L_\gamma(v_{b/s})])}{\mathcal A_{s,s}(1)}
                        \le1-\epsilon_d.                            \tag{3}
$$
事实上 (2) 中的 $\int Gv$ 有一致正下界，在任何违例列上都可取 $G$ 严格正的共同子列。接回后 $\mathcal A_{s,r}(L_\gamma(v_{b/s})^2)$ 由同一弱桥的三阶矩及 $d$ 固定上控。一次矩下界和 Cauchy 给出固定比例质量上的严格正下界，即得 (3)。任意固定弱化底权 $0\le\lambda<1$ 只把 $\epsilon_d$ 改成 $(1-\lambda)\epsilon_d$。若在每个边长 $r$ 的子胞使用同一势，可先让 $d$ 足够小，取比 $v$ 支撑略宽的前方窗，对所有切口平移都有覆盖，且仍在第一坐标高出 $s/4$ 的一侧。此处可用直线高度，无须对法向计数，故只需在选定 $d$ 以后有正的损失。

## 长段允许把后窗缩到段末

再设 $s$ 为[时间增长纪录](../twoplane/budget.md#包络和磁化率)中的 $p=1+\eta$ 纪录，$0<\eta<1/2$。按[单弱桥锥势](../saturation/weak/cone.md)取 $Y_{u,e}(x)$，固定 $V>0$、开角及充分大的 $j_0$。每个固定 $k\ge j_0$ 有
$$
 \boxed{\quad
   \limsup\frac{\mathcal A_{s,r}\!\left(
       \sup_e\exp\!\left[-V\sum_{j=j_0}^k
                  \frac{X_s}{X_{2^{-j}s}}L_\gamma(Y_{2^{-j},e}(b/s))\right]\right)}
                    {\mathcal A_{s,s}(1)}
                          \le C/k .
            \quad}                                                  \tag{4}
$$
常数与 $d$ 和 $k$ 无关，允许 $d=2^{-k}$。每次固定 $k,d$ 后才取格距极限。特别不是先用大窗上界花掉 $\|l_x\|_\infty$ 再令 $k\to\infty$。

给出不损失缩窗倍率的细节。用所引页的合格壳，$1<\rho=3-p<\rho'<3$，$u=2^{-j}$，$I_u$ 现在指该页的 $\int G\varphi_u\asymp G(u)$，$\varphi_u$ 是支在所选窄锥壳内的光滑概率密度。记
$$
         Z_u=\frac{L_\gamma(\varphi_u(\cdot-b/s))}{\alpha I_u}.
$$
在 (1) 的任一共同矩极限中，记 $M=c\int\chi$。有
$$
    \mathcal A(Z_u)=M,\qquad
    \mathcal A(Z_u^2)\le C M,\qquad
    \mathcal A(Z_u Z_v)=M+O(Mv/u)\quad(v\le u/8) .                   \tag{5}
$$
第一式已证。后两式用[有序三访 (1)–(2)](../arrival/third.md#结论)，两个固定位置 $a,b'$ 在切口 $x$ 以前。主项为 $c\alpha^2G(a-b')G(b'-x)$ 和相反次序项，因为 $p_{l_x}(x)=1$。同壳时 $G(b'-x)\lesssim I_u$，而
$$
       u^{-3}\int_{|z|\le4u}G(z)\,dz\lesssim I_u
$$
由合格性即得。异壳时若先外后内，则 $G(a-b')=G(a-x)+O((v/u) I_u)$；先内后外的两份核均至多 $C I_u$，除以 $I_u I_v$ 只费 $O(v/u)$，见[合格壳比较](../saturation/weak/cone.md#固定层数中有正比例的好壳)。

三分量还要控制公共对称误差。由于 $\kappa,G$ 都径向不增，层饼分解及两球交体积在同心时最大给 $0\le p_{l_x}(z)\le1$。在三访误差的上界中将 $K$ 放在切口与外壳位置之间，于是最多为 $C c I_u^2$，同壳时任选一个位置。下界同样取排列使两个传播距离都至少 $u$ 的固定倍数。异壳时把外壳点放中间即可，同壳时把切口放中间。因此误差的绝对值至多 $C c I_u^2$，与 $d$ 无关。这里不能把 $K$ 放在同壳的两个标记之间后直接积分。代回给出 (5)。在每个固定 $d$，这些关于终点的有号测度容许读 $l_x$，因可先限于三个位置互离的紧区，再按时间对角无质量放开。

有正比例的合格壳，故其 $Z_u$ 之和在 $\mathcal A$ 下围绕壳数的二阶误差至多 $C M k$。同[原锥势](../saturation/weak/cone.md#切口较早侧的定量比较)用 Chebyshev 及有限法向覆盖即得 (4)。若要求子胞共用一势，可舍去最后固定档，稍放宽开角和径向区间，仍由窄锥壳支付 (4)。

## 旧权能放宽到什么程度

给 $0\le J\le1$ 任意依赖切口以前的整份格点历史。若 $\mathcal A_{s,s}(J)\ge\theta\mathcal A_{s,s}(1)$，$\theta>0$ 固定，则 (4) 左侧在分子分母都插入 $J$ 后至多 $C/(\theta k)$。这是正性，不对 $J$ 作任何渐近独立假设。(3) 同样只在 $\theta>1-\epsilon_d$ 时直接给严格损失。还可把 (4) 的分子改为固定剂量旧势乘当前势，仍不需要旧势的形状。当前结果未去掉分母中 $\theta$ 的代价。

若尝试在[原时间预算](../twoplane/budget.md)中逐步使用 (1)，则 (2) 处理的是原图同一个弱外端和固定倍率的缩窗。(4) 尚未给指数损失，跨过无界空档也不能由 (2) 直接换端。另一个问题是最后改为 $k_{1,b}$ 时，真实首越的后臂不再自动接到原远端，须另证首越总质量下界。
