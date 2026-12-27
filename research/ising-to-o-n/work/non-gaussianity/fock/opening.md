# 给出旧弱桥后普通桥最初整段步列的终点预报

**研究推导，待复核。** 采用[另开桥的切口](../frame/fresh.md#真实时间的切口)的三维最近邻零场三四分量、偶周期磁化率端点同温周期热力学极限、W、$3/2<\rho<2$ 的宽二荷纪录、向外幂和有效尺度。旧图 $q$ 按该页选定，$f$ 为非负非零光滑磁窗，以下假定 $D=\{f>0\}$ 是有界开盒。弱端任取，$V_q(W,f)=1$。先读 $\nu=\mu^q_{W,f}$，在末图 $p$ 上从 $f$ 向 $f$ 另读一条普通桥。联合未归一测度为 $\Pi$，保留主桥全部资料。**不要求** $d=b_s/g_s$ 有正底。

普通桥的真实起终位置除以 $s$ 分别记 $B,C$。按原始时间除 $m=s^3 b_s$ 后，再以
$$
                  w=f/(\alpha p_f),\qquad
                  p_h=G*h,\qquad\alpha=1/\sqrt2
$$
作速率累加得到新钟 $\Theta$，$T$ 为全长。原定标时刻用 $u$，当前位置为格点 $I_u$，走到该处的表为 $Q_u$。任一有界连续 $h/f$，其中 $h$ 取光滑窗，令
$$
     M_u(h)=\mathbb E_\Pi[(h/f)(C)\mid\mathcal F_u]
          =\frac{V_{Q_u}(I_u,h)}{V_{Q_u}(I_u,f)} .
$$
$\mathcal F_u$ 还包含整个弱桥。等号在普通桥未完时使用，结束后预报取真实值。

## 整段预报的初值

有
$$
 \boxed{\quad
      \lim_{\epsilon\downarrow0}\limsup_s
         \int \sup_{\Theta(u)\le\epsilon}
              |M_u(h)-p_h(B)/p_f(B)|^2\,d\Pi=0 .
        \quad}                                                       \tag{1}
$$
取所有真实时刻，包括钟不增加时的步列。此处控制的是预报，没有仅凭它断言真实位置在初始点附近。

## 一份有序时间积分

普通桥上记 $X_t$ 为新钟时间的位置，平段任取版本。令
$$
       \eta(dx)= f(x)p_f(x)\,dx,\qquad
       Pk=p_{fk}/p_f\quad\text{在 }D\text{ 上}.
$$
$P$ 是 $L^2(\eta)$ 上自伴 Markov 算子。它严格正定，因为
$\langle k,Pk\rangle_\eta=G(fk,fk)$，$G$ 是[非零正 Yukawa 混合](../polar/jordan.md#参考段及相互奇异)，对非零 $fk$ 严格正。只需核空间为零，不要求正下界。

给固定连续有界 $a,b$，对每个整数 $j\ge0$，有
$$
      \int d\Pi\, a(B)\int_0^T \frac{t^j}{j!} b(X_t)\,dt
                         \longrightarrow\langle a,P^{j+1}b\rangle_\eta.
                                                                    \tag{2}
$$
在普通桥起窗换成 $af$，用[有序时间 (6)](../frame/fresh.md#可读出的任意阶时间)，最后一枚给 $w b$，前 $j$ 枚给 $w$。每枚标记吸收 $\alpha$ 并把右侧的 $p_f$ 消去一次。连续窗可在大盒上一致逼近，由时间高矩及[弱桥后的普通边缘](../overlap/reopen.md#有限图的弱端)略去误差。普通桥初始点的极限为 $\eta$，故 $T$ 的归一极限分布是均值一的指数律。

对 $z>0$，(2) 给出
$$
    \int d\Pi\,a(B)\int_0^T z e^{-zt}b(X_t)\,dt
               \longrightarrow\langle a,zP(I+zP)^{-1}b\rangle_\eta .
                                                                    \tag{3}
$$
确实加权时间边缘的每个聚点由未加权极限 $\eta(D)e^{-t}dt$ 的固定倍数支配，(2) 及高矩确定所有矩。因此 $0<z<1$ 时先在聚点上按幂级数求和，复右半平面内按解析性延拓。取 $z\to\infty$，右端趋于 $\langle a,b\rangle_\eta$，由谱定理及零空间为零。于是每个有界连续 $\phi$ 都满足
$$
      \lim_{\epsilon\downarrow0}\limsup_s\frac1\epsilon
          \int d\Pi\int_0^{T\wedge2\epsilon}
                       |\phi(X_t)-\phi(B)|^2\,dt=0.                 \tag{4}
$$
只须在 (3) 对平方的三项取 $z=1/\epsilon$。

## 由时间均值回到真实时刻

由[保留全部已读资料 (3)](../frame/column.md#在末图的一次时间位置)，
$$
    \int d\Pi\int_{\Theta(u)<T}
          \big|M_u(h)-p_h(I_u/s)/p_f(I_u/s)\big|^2\,d\Theta(u)
                           \longrightarrow0 .
$$
确实一次误差的符号是历史权，改平方只多固定上界。先在正集内紧盒上使用该式，能穷竭是因为余下部分的时间质量均值按 (2) 趋于相应 $\eta$ 质量。带号 $h$ 先加固定倍的 $f$ 再作差。取 $\phi=p_h/p_f$，由 (4) 及上一式，$[\epsilon,2\epsilon]$ 内预报与 $\phi(B)$ 的平方误差平均在两重极限为零。新钟已经结束的部分使用真实值，费用至多常数乘 $\Pi(T\le2\epsilon)$，也趋于零。

独立选择 $[\epsilon,2\epsilon]$ 上均匀钟值，读到首次达到，若达不到则读完整路。给定此钟值后，它在原真实读取中是停时，且几乎必严格大于 $\epsilon$。停后预报与 $\phi(B)$ 的平方差由刚才的平均给出。因 $\phi(B)$ 在初时已知，Doob 二阶极大不等式支付停下以前的全部时刻。对随机钟值平均即得 (1)。

## 允许依赖主桥的预报上界

读完主桥后确定任意非负格点窗 $a$。在同一真实读取下，未结束时的
$$
             U_u=\frac{V_{Q_u}(I_u,a)}{V_{Q_u}(I_u,f)}
$$
为非负上鞅，可在结束以后置零。即使 $a$ 在 $f$ 的支撑外仍成立，因为改用 $a$ 作终窗时，到指定停法的活路质量至多为全部质量。由[真实前缀权](../traceaxis/active.md#普通链的绝对时间)对首次上过门槛的停法比较，
$$
              \Pi\{\sup U_u>M\}\le
                       M^{-1}\int V_p(f,a)\,d\nu .                  \tag{5}
$$
特别，对主桥任意时空筛选 $0\le J_v\le1$（可看完整主桥），
$$
                a=\frac1e\int_{I_v^{\rm main}\in sK}
                                J_v\,\delta_{I_v^{\rm main}}\,dv ,
               \qquad e=b_s/\sqrt{g_s},
$$
其中 $K\Subset D$，右端为 $O_K(M^{-1})$，由[一刀三荷 (2)](pulse.md#有限图计算)。这份门槛界也不用 $d$ 的正底。
