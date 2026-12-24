# 长段的负部只须比较一对固定比例的内外窗

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定有限 $N\ge2$，采用[偶周期磁化率端点](../../continuity/endpoint.md)的平移不变态。先取热力学极限。这里将两枚真根的整段传递化到一个**不涉及区间远端**的比较。尚未证明所需的内盒比较。推导所用的几何常数全部固定。

## 两个尺度与一个局部量

取[两级带权通量](../arrival/amplify.md#结论)的 $r=2^{18}R_0$，$s\ge r$，均为二进半径。内盒及邻点支在 $|x|\le R_0/1000$，$P$ 是其中任意格点概率，$Q$ 是其中高度不超过 $C_* r^{-3}$ 的格点概率，$C_*$ 固定且足够大。记 $U=v_r,W=v_s,D=W-U$，均采用[单桥壳](../reconnect/prefix.md#结论)的规范。沿用
$$
   \gamma=\mathcal E(r,s)+b_r+b_s+S_Q(W,W),
   \qquad S_P(f,g)=V(P,f)V(P,g)-\tfrac12\langle z_P^2\bar z_f\bar z_g\rangle .
$$
此处 $b_t$ 是所引两级通量一页中的可和费用，和二荷轴值无关。

在[盒缝的净二荷记录](../arrival/weight.md#结论)上记两侧积分为 $A,B$。给定固定常数 $K\ge1$，置
$$
        e(P,Q;r)=\int
           (A(P,P)-K A(P,Q))_+\, B(U,U)\,d\omega .                  \tag{1}
$$
则存在只依赖固定几何的 $\alpha>0$ 使
$$
        \boxed{\qquad
              S_P(D,D)\lesssim_K \gamma^{3/4}+ e(P,Q;r)^\alpha .
              \qquad}                                              \tag{2}
$$
所有窗系数在格点上取值。$P$ 可以是单个真点。特别若能在适当的中间尺度对 (1) 得到任意固定幂的改善，就不必追踪这个幂在长距离上如何变化。

## 跨向的两个非负端

先给出下列单独的比较。取盒缝上任意 $0\le h\le1$，记
$$
                   \epsilon=\int h A(P,P)B(U,U)\,d\omega .
$$
若 $s\ge C_0 r$，则
$$
     \boxed{\quad
          \int h A(P,P) B(U,W)\,d\omega\lesssim \epsilon^\alpha .
          \quad}                                                    \tag{3}
$$
只对这一式要求 $C_0$ 为足够大的固定常数。注意右侧恰用 $U,U$，没有把其中一根换成支在另一处的比较窗。

令 $Y=r L_h z_P^2$，其中 $L_h$ 为[局部表示](../arrival/weight.md#读出盒缝的局部函数)。关于六张距原点 $r/2$ 的坐标整面均有
$$
                      \|Y\|_\Theta^2\lesssim\epsilon .              \tag{4}
$$
确实用[无加性项的镜侧平滑 (1)](../arrival/exact.md#结论)，无额外普通腿。镜像根都在半径 $r$ 的轴点附近。把镜侧窗的固定邻域取到足够小，两个包络均可由 $C U/\sqrt r$ 逐项支配。将保留下的 $h^2$ 用 $h$ 上控即得 (4)。此处即使 $h$ 只对某个极稀少的事件非零，常数也不变。

把 $U$ 分成六片 $u$，每片在一根带号坐标 $n$ 上满足 $n\cdot x\ge0.54r$。因为 $0.95/\sqrt3>0.54$，只须按最大坐标分配。令
$$
                           T=Y\bar z_u/\sqrt r .
$$
关于 $n\cdot x=8r$ 的面，有
$$
                       \|T\|_\Theta\lesssim\epsilon^{1/4}.         \tag{5}
$$
在 $r/2$ 面将 $Y$ 投成向量 $a$，带内插入 $\bar z_u/\sqrt r$ 再传到 $8r$ 面的算子为 $L$。由[真层 Markov 性及带内反射](../arrival/front.md#中间一带)，
$$
             \|La\|\le \|a\|^{1/2}\langle a,(L^*L)^2 a\rangle^{1/4}.
$$
第一项用 (4)。第二项是一条带重复四次，两端各有一份 $Y$ 或共轭镜像。两处内盒缝互离，删去两份筛选可上控其模，因为固定所有横向分量后平面荷展开逐项非负。每个内根用 $\sqrt r P$，四枚普通窗用 $u/\sqrt r$。同侧的两枚真根同号，所有可能的异号二点均有常数上界，故由[逐对抽取](../reconnect/exchange.md#结论)此项有界。没有用算子在任意输入向量上的一致范数。

其它五张 $8r$ 面直接删去筛选、逐对抽取得常数上界。对 (5) 一侧用正转移收缩，因而可用[两次格点镜射 (1)](../reconnect/turn.md#一个方向的估计传到六个方向)取 $k=1$，在 $32r$ 的六个方向上全部得到 $C\epsilon^{1/32}$。这里 $T$ 的支撑在 $Q_{1.05r}$ 内。$T$ 的净荷为一。由[远面衰减](../../continuity/prediction.md#结论)，六张距原点 $s/4$ 的坐标面上的范数均不超过
$$
                        C\sqrt{r/s}\,\epsilon^{1/32}.
$$
将 $W$ 同样分成六片，每片在相应面以外，反射范数至多 $C\sqrt s$。反射 Cauchy 给
$$
       \langle L_h z_P^2\bar z_u\bar z_W\rangle
                          =r^{-1/2}\langle T\bar z_W\rangle
                          \lesssim \epsilon^{1/32}.
$$
按片相加得 (3)，可取 $\alpha=1/32$。

## 用正端比较控制负部

取 $h=(A(P,P)-K A(P,Q))_+/A(P,P)$，零除零取零。则 (3) 的 $\epsilon$ 为 (1)。当 $s\ge C_0 r$，
$$
 \begin{aligned}
      \int A(P,P) B(D,D)_-\,d\omega
       &\le K\int A(P,Q)|B(D,D)|\,d\omega
                 +2\int h A(P,P) B(U,W)\,d\omega\\
       &\lesssim K\gamma^{3/4}+e(P,Q;r)^{1/32}.
 \end{aligned}
$$
使用的是 $B(D,D)=B(W,W)+B(U,U)-2B(U,W)$ 的逐记录非负端展开，以及[一枚平滑根的绝对积分 (1)](../arrival/amplify.md#结论)。最后
$$
       S_P(D,D)\le V(P,D)^2+\tfrac12\int A(P,P) B(D,D)_-\,d\omega ,
$$
第一项由[单腿通量](../reconnect/flux.md#证明)至多 $C\mathcal E(r,s)$。当 $\gamma>1$ 直接用常数上界。这就对所用的 $s$ 证明了 (2)。

对 $r\le s<C_0r$，在 $\gamma$ 的几何常数中允许固定放宽。用[同层壳比较](random.md#相邻增量和短段)及[相邻两层](../arrival/side.md#覆盖整个环带)相加，$S_P(D,D)\lesssim_{C_0} b_r$，已足够。这里 $b_r$ 的几何权在所用固定多层都有固定正下界。
