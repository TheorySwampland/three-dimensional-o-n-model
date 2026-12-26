# 真实桥上连续两次大幅改变之间的长度

**研究推导，待复核。** 取[可见跳跃](../largefield/jump.md)的三维最近邻零场单位球面，固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度的[周期热力学极限](../../continuity/sphere.md)，假定 W。沿[宽二荷纪录](../tensor/apply.md#结论)取 $3/2<\rho<2$，$z=s^1+\mathrm i s^2$，$g_R=\langle z_0\bar z_{Re_1}\rangle$，$b_R^2=\langle z_0^2\bar z_{Re_1}^2\rangle$，$m_R=R^3 b_R$。给非负非零光滑紧支窗 $w,f$，使用磁单位 $R^{-3}/\sqrt{g_R}$。沿 $w\to f$ 的归一普通桥，$\zeta$ 是寿命，$I_t=i$ 是活动点，$q_t$ 是当前的平方半径，$V_q$ 为含实际半径的 $\sqrt2 s^1$ 二点。以下 $t$ **不除以** $m_R$，包括末次停留。置
$$
   c_t=\frac{V_{q_t}(i,f)}{q_t(i)},\qquad
   P_t=V_{q_t}(f,f),\qquad
   d_t=(P_t-P_0)_+ .
$$

## 结论

对每个固定整数 $n\ge2$，置
$$
 r=n^2-1,\qquad
 E_n=R^3\sqrt{g_R}\left(\frac{b_R}{\sqrt{g_R}}\right)^n,\qquad
 D_n=E_n^{-1/(r-1)} .
$$
所有正时间路段 $U\subseteq[0,\zeta]$ 同时有
$$
 \boxed{\begin{aligned}
    \sup_{t<\zeta} c_t^r
           +\int_0^\zeta c_t^r\,\frac{dt}{q_t(I_t)}
                       &=O_{\Pr}(E_n),\\
    \sup_U
      \left(\frac{D_n}{|U|}\right)^{1-1/r}
          \left(\int_U c_t\,dt+
                     \operatorname{Var}_U P\right)&=O_{\Pr}(1).
 \end{aligned}}                                                     \tag{1}
$$
$\operatorname{Var}_U$ 是函数在时间区间上的总变差。$U$ 可以读过全路再选。第二行还允许用在一批不交区间上，将变差相加，$|U|$ 换成总长。

特别 $n=10$ 时，由 $b_R\lesssim g_R\lesssim R^{-1}$，
$$
                  E_{10}\lesssim R^{-5/2},\qquad
       D_{10}\gtrsim R^{5/196},\qquad
               \sup_{t<\zeta} c_t=O_{\Pr}(R^{-5/198}).               \tag{2}
$$
在 $b_R$ 更小时可按 (1) 重新选 $n$。例如 $n=3$ 时 $D_3=(g_R/(R^3 b_R^3))^{1/7}$。

固定 $\delta>0$。如果 $d_t$ 到达 $\delta$，则在首次到达后直到回落到 $\delta/2$，所需真实时间至少是 $D_n$ 的依概率有底倍数。准确地说，
$$
 \lim_{\eta\downarrow0}\limsup_R\Pr\{
     \exists u<v\le\zeta:\ v-u\le\eta D_n,\ |d_v-d_u|\ge\delta/2\}=0.
                                                                    \tag{3}
$$
按[末图恢复](../unmarked/extra/weak.md#结论)，在首次到达以后不再回落的概率趋零。由于每点停留的总量至多一，(3) 同时给这一段去重访问点数的下界。对 $N\ge5$，[时间切口](../largefield/visible.md#结论)和[跳跃处的条件律](../largefield/jump.md#任意停法)又说明整个回落前连续时段只占 $o_{\Pr}(m_R)$，极限在一枚可见跳上，给定选中时的报告，跳后位置仍无原子。前一句把轨迹限制在定标紧盒后直接用时间切口，再由[六面的紧性](../onset/landing.md#临界应用)放开。三、四分量在[单腿比较](../spur/lock.md)下到达概率本身已经趋零。

## 连停留内部也计入

先在任意有限零场球面图上计算，单位初始半径，度和非负边强有界。取非负窗 $F$ 支配 $w,f$，按 $V_{\mathbf1}(F,F)=1$ 规范。若需以常数倍支配，以下估计相应乘常数。用 $\mu_{w,f}$ 表未归一桥，置
$$
   C(q,i)=\frac{V_q(i,F)}{q_i},\qquad
   F_{i,k}=\frac{1}{k!}\left\langle z_i^k\bar z_F^k\right\rangle_{\mathbf1}.
$$
取任意点集 $B$。在一次停留的内部切开，前段含已付的停留，把这段作为一条有末停留的 $F\to i$ 桥，就有
$$
 \begin{aligned}
  \int d\mu_{w,f}\int_0^\zeta \mathbf1_{\{I_t\in B\}}
                  c_t^r\frac{dt}{q_t(I_t)}
   &\le \sum_{i\in B}\int C(q_*,i)^{r+1}\,d\mu_{F,i}\\
   &\lesssim_n \sum_{i\in B} F_{i,n+1}.                             \tag{4}
 \end{aligned}
$$
其中星号表示读完 $F\to i$，第一步只将两个窗都放大至 $F$，未读段给一份 $V_{q_t}(i,F)$，见[绝对时间 (4)](../traceaxis/active.md#普通链的绝对时间)。第二步正是[归一化后臂的平方数阶矩 (1)](../continuation/budget/response.md#多个活动点上的矩)取单前臂。这里用 $r+1=n^2$，故 $n=2$ 只需一枚三荷。

同一个右端还支付
$$
          \int \sum_{\text{入步 }i\in B}
                C(q_{\rm in},i)^r\,d\mu_{F,F}                      \tag{5}
$$
及 $c_t^r$ 在 $I_t\in B$ 时的上确界。入步包括起点及每次返回，$q_{\rm in}$ 未扣本次停留。为证，固定裸入步，记当时 $q_i=v$，写 $q(u)=q-u\delta_i$。由配对的非负幂级数，
$Z(q) C(q,i)$ 关于 $q_i$ 不减，$Z$ 是方向配分。确实活动点的一根外腿至少需要再一根半腿或同点另一枚外腿，故在分子可先除去 $q_i$。只改动一颗星时方向配分的比有常数界，因而
$$
      C(q(u),i)\lesssim C(q,i)\quad(0\le u<v).
$$
在 $0\le u\le v/2$ 还可反向比较，由[双窗导数 (1)](../returnpath/drift.md#结论)取一端 $i$、另一端 $F$，得到 $q_i|\partial_{q_i}V_q(i,F)|\lesssim V_q(i,F)$，对数积分即可。零值时不需积分。于是这次裸入步对 (4) 中间项的贡献至少为常数倍
$$
      \int_0^{v/2}\frac{H_N(q(u))}{H_N(q)}\,C(q(u),i)^{r+1}\,du
                      \gtrsim_n v C(q,i)^{r+1}
                      = V_q(i,F) C(q,i)^r .
$$
省略的是共同的裸前缀权。$H_N(q)=Z(q)\prod_j q_j^{N/2-1}$，区间上比值有正底。右端正是对 (5) 的贡献，故亦控制整段上确界。这步不需对最小剩余半径作概率截断。

## 只付一份归一化响应的导数

在当前图上省去 $q$。置 $l_j=J_{ij}/2$，$h=V(i,f)$，$c=h/q_i$，$P=V(f,f)$。有
$$
          |\partial_{q_i}P|
                    \lesssim c(\sqrt P+\|f\|_\infty).                \tag{6}
$$
确实[入射列比较 (4)](../returnpath/freeze.md#一枚弱腿的四阶导数)给
$f_i+V(l,f)\lesssim c$。反向直接按[初次停留](../onset/future.md#先在当前图计费)有 $c\le f_i+V(l,f)$。因而 $c\lesssim\|f\|_\infty+\sqrt P$。同法 $V(i,l)\lesssim q_i$。用[径向导数 (7)](../schur/gram.md#零场下的有号半径导数)取两枚窗都是 $f$。其三项分别用
$$
  D_{fi}(f,f)\le hP,\qquad D_{fl}(f,f)\le V(l,f)P,\qquad
                      D_{il}(f,f)\le hV(l,f).
$$
这三式只舍去两份共同扣量的指定配对。故 $2q_i|\partial_{q_i}P|$ 至多为常数倍
$$
     hc+\sqrt{c q_i hP}+\sqrt{h q_i cP}+hc
                          \lesssim h(\sqrt P+\|f\|_\infty).
$$
这就证明了 (6)。此处用 $V(i,l)\lesssim q_i$，只用 $\sqrt{q_i}$ 会在 (1) 的第二行留下小半径损失。

## 取纪录

令 $B$ 为固定定标大小的紧盒，取 $F$ 为足够大的一座中心格盒指示，按初图二点规范。由[宽纪录磁上界](../twoplane/regular.md)，盒内全部点都有
$$
  F_{i,1}\asymp\sqrt{g_R},\qquad F_{i,2}\lesssim b_R .
$$
这里盒要覆盖 $B$ 的固定正厚邻域以及两窗。第一式用盒磁化率与 $R^3g_R$ 可比及轴值比较，第二式用[盒窗的一访 (2)](../twoplane/average.md#结论)，取同一个 $\rho$。先在每个 $R$ 过热力学极限，所用上界和下界可在足够大周期图上同时取。$F$ 支配两窗至常数，常数可依赖固定盒。

由[同号源比较](../reconnect/pin.md#钉点后的同号源)，$F_{i,k+1}/F_{i,k}$ 不增。实际上对 $\langle\exp(t z_i+\bar z_F)\rangle$ 取原点各阶导数，所得恰为 $F_{i,k}$，依次求导后仍有同向对数凹性。故
$$
 \sum_{i\in B}F_{i,n+1}
       \le\sum_{i\in B}F_{i,1}
             \left(\frac{F_{i,2}}{F_{i,1}}\right)^n
       \lesssim_{B,n} E_n.
$$
合并 (4)、(5)，并用 $V_{\mathbf1}(w,f)$ 在定标后有正下界及[六面反射](../onset/landing.md#临界应用)放开紧盒，得 (1) 首行。当前 $P$ 在全路一致紧由[单根式](../spur/single.md)即得。于是 (6) 和
$$
    \int_U c_t\,dt\le |U|^{1-1/r}
               \left(\int_0^\zeta c_t^r\frac{dt}{q_t(I_t)}\right)^{1/r}
$$
给 (1) 次行。这也证明了 (2)、(3)。

这些估计对实际路段的长短给出一个单向限制。$D_n$ 可以远小于 $m_R$，尚未排除一枚可见跳跃中的上冲。
