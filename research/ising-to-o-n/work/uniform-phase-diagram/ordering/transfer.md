# 横向标记路的两个终点可换成无限路径的内点

三维最近邻单位球面铁磁，固定 $N\ge2$ 及有序点。沿用[单端射线](ray.md)的 $Q_n,I_n,w,\alpha=m/(2d)$ 和[无限路径](infinite.md)的 $h=R^{-2},D=\rho/(2d),\Pi$。若 $\gamma$ 是从零出发的 $n$ 步格路，$W(\gamma)$ 表示每步时长 $h$、位置除以 $R$ 的线性插值，$nh$ 后停住。以下为研究证明，待复核。

## 端点替换

取有界 Lipschitz 函数 $F(t,W)$，定义在有限时长和停止连续路径上，用 $|t-t'|+\|W-W'\|_\infty$，假定 $|W(t)|_\infty>K$ 时为零。写 $F_R(\gamma)=F(nh,W(\gamma))$。有
$$
 \boxed{\quad
      h\sum_{n\ge1}\sum_{|\gamma|=n}
       \left[w(\gamma)-\alpha^2 I_n(\gamma)\right]F_R(\gamma)
                                  \longrightarrow0 .
 \quad}                                                               \tag{1}
$$
对同一类 $F$，将 $w-\alpha^2 I_n$ 换成 $Q_n-\alpha I_n$ 也成立。(1) 可以读取一整段的最大值。对 $F$ 的一致有界、共同 Lipschitz 常数和共同 $K$，收敛一致。

还有不平滑步子的版本，在 $r_n=Q_n/I_n$ 下
$$
 \boxed{\quad
     h\sum_{n\ge1}\sum_{\substack{|\gamma|=n\\ |x_n|_\infty\le K R}}
        \big|w(\gamma)-
              I_n(\gamma)r_n(\gamma)r_n(\gamma^\leftarrow)\big|
                                      \longrightarrow0 .
 \quad}                                                               \tag{2}
$$
这里绝对值内两项一般依赖端点附近的微观环境，不能直接把两因子换成 $\alpha$ 后仍在绝对值内求和。

## 两端各自平移

在 $\Pi$ 上以 $\mathcal T$ 表示前进一步再移根。由[路径遍历定理](../../phase-diagram/orbit.md#一路径换尾)，$\mathcal T$ 遍历。说明 $N=2$ 的使用范围。其换尾论证只用零场周期图可作有限加边改接、无色图混合和存在无穷多条不同无限路径。前两项分别由[两种极限一致](finite.md#闭环的误判)及[局部收缩](../../phase-diagram/infinite.md#一加场再撤场)配合纯性成立。最后一项可由 $I_n\le Cw$ 求和直接得到。每对点上同一无限路径的访问乘积之和的期望，非同次访问按沿路径的先后取向，由 $\sum_n I_n$ 控制，同次访问另加 $d$。故 $Q_L$ 内每条无限路径访问数的平方再对路径求和，期望为 $O(L^5)$。沿二进尺度最大单条路径的比例几乎必然趋零，而全部无限路径的密度为 $d>0$。这里 $Q_L$ 表示空间盒。因而所引不染色的遍历结论对全部 $N\ge2$ 相同。

固定 $A>0$ 和 $M<\infty$。记 $u_n=\min(M,r_n)$，$u=\min(M,r_\infty)$，$a_M=\Pi u$，写 $\check u$ 为根处朝相反方向读 $u$。若 $\gamma_n$ 是 $\Pi$ 的前 $n$ 步，则
$$
  \lim_R h\sum_{1\le n\le A/h}
  \mathbb E_\Pi\!\left[\big(u_n(\gamma_n)u_n(\gamma_n^\leftarrow)
                              -a_M^2\big)F_R(\gamma_n)\right]=0.      \tag{3}
$$
先由[鞅极限 (2)](ray.md#结论)及沿根平稳、反向对称，把两因子换成 $u,\check u\circ\mathcal T^n$。总误差趋零，因逐项误差在 $n\to\infty$ 时趋零且一致有界。

记 $\gamma_{i,j}$ 为从第 $i$ 到第 $j$ 次访问的格路，起点移至零。将 $u,\check u\circ\mathcal T^n$ 分别换成 $u\circ\mathcal T^i,\check u\circ\mathcal T^{n+j}$，$0\le i,j<L$ 固定。把测试同时换为 $F_R(\gamma_{i,n+j})$，略去 $n\le 2L$。因格路每步长一，这样换测试的误差至多 $C L/R$，即使有短时往返远游也成立。由平稳性，改变求和变量为 $n+j-i$，只余两头 $O(L)$ 项的差。因此可以对 $i,j$ 独立取平均，仍用原测试。两个平均因子各在二阶均值趋于 $a_M$，第二个的误差与 $n$ 无关。先令 $R\to\infty$ 再令 $L\to\infty$ 得到 (3)。只用第一因子给相应的单端式。

## 总质量取等

给紧支光滑非负标量 $\phi$，用 $G(\phi)=\int\phi(z)/(4\pi|z|)\,dz$。由[横向标记求和](../../phase-diagram/return.md)和[横向自由场](../../continuity/transverse.md)，
$$
             \lim_R h\sum_{n\ge1}\sum_{\gamma}
                           w(\gamma)\phi(x_n/R)=A_T G(\phi),
              \qquad A_T=m^2/\rho .                                 \tag{4}
$$
求和中 $\gamma$ 长度为 $n$。固定起点的版本可把两窗极限的起点窗收窄到零，用平移不变性把平移误差全放在终点测试上。因 $K(0,y)\le C/(1+|y|)$，每个紧支集上缩放总质量一致有界。零步项为 $O(h)$。另一方面按[不截时间的访问 (3)](infinite.md#独立指数时刻)，
$$
             \lim_R h\sum_{n\ge1}\sum_\gamma I_n(\gamma)\phi(x_n/R)
                        =\frac{2d}D G(\phi),\qquad
                       \frac{2d}D\alpha^2=A_T.                       \tag{5}
$$

在 (3) 先取 $F_R(\gamma)=\phi(x_n/R)$。固定 $M$ 可去掉时间上限，因 $I_n\le Cw$ 和[步数尾 (1)](../arm/visit.md#结论)将所删质量控制在 $C_{\phi,M}/\sqrt A$。于是按 $h\phi$ 求和后，
$$
      I_n u_n(\gamma) u_n(\gamma^\leftarrow)
      \quad\text{的总质量趋于}\quad \frac{2d}D a_M^2 G(\phi).
$$
由 (2) 所用的[逐路不等式](ray.md#结论)，此非负权逐项至多为 $I_n r_n r_n^\leftarrow$，后者至多为 $w$。而 $a_M\uparrow\alpha$。由 (4)–(5)，在 $R\to\infty$ 后再送 $M\to\infty$，被截去的质量以及 $w$ 相对未截权的剩余质量都趋零。取 $\phi$ 在 $Q_K$ 上至少为一，得到 (2)。

对一般 $F$，仍用这个 $\phi$ 控制差，固定 $M$ 去时间上限后由 (3) 得 (1)。单端式直接用 $r_n$ 在 $L^1$ 收敛做截断，长时间尾另用 $Q_n\le6\beta w$。所有误差都只读测试上界、Lipschitz 常数和终点窗。注意 (2) 中的剩余质量包括那些无穷远连接权消失的路。在假设固定温度有序之后，这一步不再需要逐条路径的连接概率下界。
