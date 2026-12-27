# 将两刀中间整段积掉以后，前后两头的条件配分比

**研究推导，待复核。** 采用[报告图上的二点](common.md#结论)的三维最近邻三四分量、偶周期磁化率端点同温周期热力学极限、W、宽二荷纪录、向外条件与有效图 $q$。仍取任意非负弱端 $W$、普通终窗 $f$、$V_q(W,f)=1$，紧盒 $K\Subset\{f>0\}$。$\nu$ 为这条弱桥的概率，$p$ 为末图，位置写格点，时间除以 $m=s^3 b_s$。以下所有时刻的位置都在 $sK$。置 $g=g_s,\ b=b_s,\ d=b/g$。

取 $t<u$，$x=I_t,\ y=I_u$。在第一刀以前、第二刀以后的原始占时分别为 $U,V$。两者都不含中间段。对同一个 $x,y$ 置
$$
 \begin{gathered}
 H(Q)= Z_N(Q)\prod_i Q_i^{N/2-1},\qquad
                   H_{xy}(Q)=H(Q)V_Q(x,y),\\
 J=J_{xy}(U,V)=
        \frac{H_{xy}(q) H_{xy}(q-U-V)}
             {H_{xy}(q-U)H_{xy}(q-V)} .
 \end{gathered}
$$
这里 $V_Q(x,y)=\langle z_x\bar z_y\rangle_Q$。初图零半径先删去，所用分母在真路径上均为正。$J$ 只读两头和两个接点。尤其[中段与两头的配分比](../axispair/heat.md#直接和独立的读法)大，不能直接推出 $J$ 大，因为那一份还含两处接合处的相邻步。

## 用两份各带一刀的表作比较

令 $E$ 只依赖第一刀以前的全部步列、时间和接点 $x,y$，取值是 $sK$ 的子集。允许借助独立辅助随机数。取第三刀 $v>u$，$z=I_v$。用 $\star$ 限制 $x,y,z$ 的第一坐标两两相距至少 $\delta s$，$\delta>0$ 固定。则
$$
 \boxed{\quad
   \int d\nu\int_{t<u<v}^{\star}
                \frac{\mathbf1_E(z)}{J}\,dt\,du\,dv
                      \le C_{\delta,K}\sup\frac{|E|}{s^3} .
       \quad}                                                       \tag{1}
$$
右侧没有二荷比的逆幂。也可将 $\mathbf1_E(z)$ 换成随第一刀资料和 $x,y$ 给出的非负数列 $c_z$，右侧改取 $s^{-3}\sum_{sK}c_z$ 的上确界。

写 $R$ 为第一刀以前的链，$P$ 为第二刀以后到终窗的链。把[真实时间切开](../traceaxis/active.md#普通链的绝对时间)，先积掉整段 $x\to y$。对给定 $x,y$，略去 $m^{-2}$ 后两头的测度是
$$
        d\Pi^q_{W,x;\,y,f}(R,P)\ V_{q-U-V}(x,y).
$$
其中 $\Pi$ 是共表指定配法。在该式除以 $J$，用绝对时间密度中的配分比消去，恰余
$$
       \mathbf1_{\{U+V<q\}}\,
       \frac{d\mu^q_{W,x}(R)V_{q-U}(x,y)\;
             d\mu^q_{y,f}(P)V_{q-V}(x,y)}
                             {V_q(x,y)} .                           \tag{2}
$$
放开指标以后，第一份在 $W\to y$ 上读 $x$ 的一枚原始时间且留住以前的链，第二份在 $x\to f$ 上读 $y$ 的一枚原始时间且留住以后的链。两份的 $x,y$ 中段独立重抽。公式用于对全部切口时间积分，不把原桥的中段时长预先定住。

在第二份表上再读一枚后续原始时间 $z$。逐点费用为
$$
       \int T_{y\to z}\,d\mu^q_{x,f}
                          \lesssim_{\delta,K} b^2\sqrt g .
$$
确实三段 $x\to y,y\to z,z\to f$ 是
$\langle z_x\bar z_y^2 z_z^2\bar z_f\rangle_q$ 中的非负分项，直接用[分离角词](../frame/chamber.md#结论)。第一份质量为 $B_x^q(W,y)$。由[一访相对方向 (7)](../traceaxis/active.md#只需二荷探针的相对方向)，
$$
  B_x^q(W,y)
       \le 2 B_x^q(W,f)\frac{B_x^q(y,f)}{B_x^q(f,f)}
       \lesssim_{\delta,K}\sqrt g\,B_x^q(W,f).
$$
用到了同一角词界 $B_x^q(f,f)\gtrsim_K b$ 和 $B_x^q(y,f)\lesssim_{\delta,K} b\sqrt g$。分母 $V_q(x,y)\gtrsim_{\delta,K} g$，再用[任意弱腿的一访](../frame/restart.md#结论)给 $\sum_x B_x^q(W,f)\lesssim_K m$。对三枚时间付 $m^{-3}$，对 $y$ 付 $O(s^3)$，合计正是 (1)。

## 在奇异末段

和[一张报告图](common.md#结论)一样，$\sigma$ 给出 $D\subset sK$ 且 $\int d\nu\sum_{j\in D}B_j^p(f,f)=o(m)$。在测度
$$
      \mathbf1_{\{\sigma<t<u<v<w,\ I_w\in D\}}\,
                      d\nu\,dt\,du\,dv\,dw
$$
下有
$$
              \boxed{\qquad J/d\to+\infty\quad\text{依测度} .\qquad} \tag{3}
$$
因而 $d$ 有正底时，任意两刀之间即使留着整段，按 (2) 两份独立表的密度作比较仍须发散。可同时取有限多枚时间，任选两刀，只要后面还有一枚位置和最后落在 $D$ 的标记。

事实上令 $\ell_t(z)$ 为给定第一刀报告以后真实终点的格点概率。由[真实预报的上冲 (1)](../axispair/peak.md#预报在以后每一枚位置的密度)和紧盒时间高矩，有
$$
                       s^3\ell_t(I_v)/d\to\infty
$$
依上述测度。另一方面在 (1) 取 $c_z=s^3\ell_t(z)$，得
$s^3\ell_t(I_v)/J$ 在保留间隙的前三刀测度下紧。乘第四刀仍紧，先截断总时间再用固定阶高矩即可。撤去三处高度间隙用[二访的平均式](../frame/restart.md#结论)及同一截断。这证明 (3)。

## 只积真正分开的两段

对固定两刀有精确式
$$
  \log J =
   \int_{r<t}\int_{l>u}
    \partial_{Q_{I_r}}\partial_{Q_{I_l}}\log H_{xy}
                      \big(q-T(r,t)-T(u,l)\big)\ m^2\,dl\,dr .       \tag{4}
$$
$T$ 是区间的原始占时向量，这里的 $r,l$ 遍历整条路径两侧，不限于 $sK$。按两边从切口向外逐个停留增量积分混合差即可。即使两头经过同一点也取相应的二阶导数。盒外的时间也没有被压缩，每一份有限表的真实余量沿上述矩形有正下界。

故在 $d$ 有正底时，只要 (4) 右侧正部对这种四刀采样紧，即可排除奇异末段。确实先去掉 $J$ 的大值，再用 (3) 得所用四刀测度趋零，保留四枚均在 $\sigma$ 以后的 $D$ 中即得余时四次矩趋零，接[一访绝对连续性 (6)](../frame/column.md#尚未消去的量)。注意 (4) 需要对**带 $xy$ 的配分**求导，不能只用真空的二荷上界。
