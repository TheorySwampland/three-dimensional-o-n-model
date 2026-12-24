# 多层时间窗排除双臂弹道与任意固定条数的迟返

**研究推导，待复核。** 三维最近邻零场单位球面模型，固定 $3\le N<\infty$，取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态。使用[横向高斯窗](window.md)的 $B,P,T,G_{\rm lat}$，其中 $G_{\rm lat}(i,j)=\langle z_i\bar z_j\rangle$，$z=X+\mathrm i Z$ 为实际复色。保留 $G$ 给连续核。

## 结论

[多臂迟返的归约](drift.md#结论)中，只要固定整数 $m\ge1$，非负窗 $w_R$ 满足
$$
      G_{\rm lat}(o,w_R)=1,\qquad
      \sum_{Q_k}w_R\to0\ \ (\text{每个固定 }k),\qquad
      \liminf_R\frac{\langle z_o^m\bar z_{w_R}^m\rangle}{m!}>0 ,
$$
则归一的同根共图 $m$ 臂在每个固定点 $y$ 的迟返消失，即
$$
     \boxed{\qquad
       \lim_{n\to\infty}\limsup_R
                        \mathbb E_R[V_y-V_y(n)]=0 .
                \qquad}                                             \tag{1}
$$
$V_y$ 为所有臂在 $y$ 的总访问次数，$V_y(n)$ 只计各臂最初 $n$ 步。结论不要求预设 W。证明在迟返失败推出的牛顿情形中使用 W 的若干推论，特别需要[纯二荷余核消失](../plateau/selector.md)及[任意单弱端的切口](../arrival/clock.md)。在[同根多臂极限](return.md#结论)的应用中，任意 $C_m>0$ 时现在都得到全部固定位置的访问记录，不再要求 $C_{m+2}=0$。

## 被迫的牛顿情形

由[归约 (2)–(3)](drift.md#结论)，若 (1) 失败，必有
$$
       g_L=G_{\rm lat}(o,Le_1)\asymp L^{-1},\qquad
       b_L=\sqrt{\langle z_o^2\bar z_{Le_1}^2\rangle}\asymp L^{-1}.
                                                                    \tag{2}
$$
且终点同在环带 $A_R=Q_R\setminus Q_{\lfloor R/2\rfloor}$ 中某一格点 $x$、按 $B(x,x)$ 混合的双臂，其任一联合前缀极限都有正质量的非零速度。以下只假定 (2)，证明此速度必为零。

由 (2)，二进半径均满足[可积二荷纪录](../arrival/integral.md)的固定倍数版，也满足[普通增长 (1)](../twoplane/regular.md#结论)，$\sum_{Q_L}G_{\rm lat}\asymp L^2$。端点态平移遍历且无磁化，故[遍历态的红外涨落 (1)](../../continuity/ergodic.md#结论)给非退化高斯极限，特别 W 成立。按轴值定标的核为 $G(x)=1/|x|$，由光滑窗极限和[分离核极限](../tensor/apply.md#结论)即得。因而
$$
      K(x)=G(x)^2,\quad \alpha=1/\sqrt2,\quad m_L=L^3 b_L
                                                                    \tag{3}
$$
由[牛顿平台 (1)](../plateau/selector.md#牛顿平台上的二荷余核消失)。$K$ 是除以 $b_L^2$ 的二荷极限。以下 $R,L$ 可取[时间增长](../twoplane/budget.md#包络和磁化率)的 $p=1+\eta$ 纪录，$0<\eta<1/2$，由 (2) 这类纪录无界。

对固定光滑非负非零紧支窗 $f$，令
$$
      [f]_R(i)=R^{-3} f(i/R)/\sqrt{g_R},
      \qquad v_R(f)=[f]_R/G_{\rm lat}(o,[f]_R).
$$
由[磁链 (2)](../tensor/apply.md#结论)，在任一固定的两窗 $f,g$ 上
$$
     B(v_R(f),v_R(g))=\alpha b_R/g_R+o(1)\asymp1 .                  \tag{4}
$$
可先在分离点取限，再用 $B(a,b)\le G_{\rm lat}(o,a)G_{\rm lat}(o,b)$ 与红外界去掉近对角。后一不等式由同号 Rayleigh。任取固定 $f$ 支在离开原点的环带，写 $w=v_R(f)$。由[双臂移根](spine.md#远窗与结论)，$P_{ww}$ 的任一联合前缀极限 $\mathbb P$ 平稳于实际时间的双向平移，两侧外向速度相反，固定有限位置上的总实际时间也随前缀传递。我们先对这个 $\mathbb P$ 排除非零速度。

## 一根弱腿与一根普通腿

取固定非负光滑紧支非零 $l$，写 $u=v_L(l)$。先送 $R\to\infty$，再送 $L\to\infty$。在 $|i|\le A L$ 上 $G_{\rm lat}(i,u)\le C_A$，$G_{\rm lat}(i,w)\to1$，后一式只需在固定 $L$ 时平移远窗。$B(w,u)\ge\sqrt{B(w,w)B(u,u)}$ 由[横场判别式](window.md#比较式)在零场的情形成立，故[横向窗条件 (2)](window.md#多层环窗)成立。以下总可沿 $R$ 关于 $L$ 充分大的对角列作证，$R/L\to\infty$。

给固定非负光滑紧支势 $v$，本节记
$$
         T(v)=\frac1{m_L}\sum_i v(i/L)T_i,\qquad
         p_l=G l,\qquad p_l^v=G_v l ,
$$
其中 $G_v$ 为[弱端时钟 (1)](../arrival/clock.md#结论)中的预解核。则
$$
 \boxed{\begin{aligned}
       E_{wu}e^{-T(v)}
          &\longrightarrow
            \big(1-\alpha G_v v(0)\big)\,p_l^v(0)/p_l(0),\\
       E_{uu}e^{-T(v)}
          &\longrightarrow (p_l^v(0)/p_l(0))^2 .
       \end{aligned}}                                               \tag{5}
$$
式中 $G_v v(0)$ 指 $(G_v v)(0)$。

先把根从零改到 $i$，记相应未归一测度为 $B_i(a,b)P^i_{ab}$。将两种测度分别按 $\psi(i/L)$ 求和，$\psi$ 为非负光滑非零测试，支在原点一小邻域。除以各自总质量。由[实际时间切口](spine.md#双向移动实际时间原点)，这正是在 $w$ 至 $[l]_L$ 或 $[l]_L$ 至 $[l]_L$ 的桥上按实际时间插入 $\psi$，归一时公共倍数消去。两侧势均取 $v$。第二式由[零场切口 (2)](../saturation/zero.md#宽纪录)得平均根的极限
$$
                  \frac{\int\psi(x)p_l^v(x)^2\,dx}
                       {\int\psi(x)p_l(x)^2\,dx}.
$$

第一式取大开球 $D$ 包住全部测试，另取光滑窗 $F$ 在 $\overline D$ 严格正，用 $W=G_{\rm lat}(w,[F]_L)$ 作弱端分母。由[单弱端切口 (1)](../arrival/clock.md#结论)，平均根的极限为
$$
            \frac{\int\psi(x)p_l^v(x)\,\sigma_v(dx)}
                 {\int\psi(x)p_l(x)\,\sigma(dx)},\qquad
                  \sigma_v=\sigma-\alpha G_v(v\sigma).
$$
这里将该文的一访测度 $\lambda$ 改记为 $\sigma$。下面说明它在 $D$ 内是正常数乘 Lebesgue 测度。

同时平移一访窗与普通终点窗，格移 $a$ 可为 $O(L)$，平移前后支撑均在 $D$ 内。改回原点坐标后，唯一差别是把 $w$ 换成平移窗，分母 $W$ 保持不变。固定 $D$ 后，
$$
          \sup_{i/L\in D} G_{\rm lat}(i,|w(\cdot+a)-w|)
                                                       =O_D(L/R) .
$$
由光滑性及红外界即可。于是带一访的未归一积分按双臂上界，除以 $m_L W$ 后误差趋零。确实 $G_{\rm lat}(i,[l]_L)\lesssim\sqrt{g_L}$，$W\asymp1/\sqrt{g_L}$，$L^3 g_L/m_L\asymp1$。连续平移可取最近格移，普通窗误差同样趋零。故由[一访极限 (1)](../arrival/transfer.md#宽纪录上的结论)，$\int\psi(x)p_l(x)\,\sigma(dx)$ 对同时平移不变。给每一局部小平移，固定一枚在 $D$ 内可作该平移的 $l$，用 $p_l>0$ 除去此因子，得到 $\sigma$ 的局部平移不变性。球连通，故为常数乘体积。常数严格为正，因为 (4) 及判别式给 $B_o(w,u)\gtrsim1$，且 $|i|\le\delta L$ 时
$$
                 |B_i(w,u)-B_o(w,u)|\le C\delta+o(1).
$$
对平移后的两端逐一取绝对差并用双臂上界即可。此处 $G_{\rm lat}(o,[l]_L)\asymp\sqrt{g_L}$，故体积归一后仍有正下界。于是 $\sigma_v$ 在测试区域等于同一个常数乘 $(1-\alpha G_v v)\,dx$。

最后去掉根平均。将 $i$ 平移回 $o$，$|i|\le\delta L$ 时两端的替换代价至多 $O(\delta)+o(1)$，对取值 $[0,1]$ 的任何路径读数都成立。平移后的势夹在 $v$ 加减 $C_v\delta$ 乘固定光滑截断之间，负下界可用光滑非负小函数近似截正。具体可将 $v$ 换成 $\chi_\delta(v)$，其中 $0\le\chi_\delta(t)\le (t-C_v\delta)_+$，一致趋于 $t$。对平均根公式用此上下夹逼，再送 $\delta\downarrow0$，连续核作用于光滑窗后的值在此极限下连续。也可用下文布朗表示及单势一阶矩控制。得到 (5)。

## 从两侧的时间到速度

取非负非零光滑 $\phi$ 支在 $1<|x|<2$，$r_j=2^{-j}$，置
$$
       v_K(x)=\frac1K\sum_{j=1}^K r_j^{-2}\phi(x/r_j),\qquad
       \mu=\alpha\int G(x)\phi(x)\,dx>0 .
$$
$\lambda_i=v_K(i/L)/m_L$ 正是[多层环窗](window.md#多层环窗)取 $d_L=L^2/m_L\asymp1$。对每个固定 $s>0$，先依次送 $R,L$ 至无穷，再送 $K\to\infty$，有
$$
                   E_{wu}e^{-sT(v_K)},\quad E_{uu}e^{-sT(v_K)}
                                   \longrightarrow e^{-2\mu s} .     \tag{6}
$$

为核对此点，取从 $0$ 出发、生成元为 $\Delta/(4\pi\alpha)$ 的布朗运动。其 Green 核为 $\alpha G$。至无穷时的占用配 $v$，Laplace 读数为 $1-\alpha(G_v v)(0)$。至有限时 $\tau$ 的路径按 $l(B_\tau)\,d\tau/(\alpha p_l(0))$ 加权，读数为 $p_l^v(0)/p_l(0)$，均由 Green 核的杀死预解式得到。故 (5) 对应两份独立时间，各为上述之一。在单份中取
$$
                 A_j=\int r_j^{-2}\phi(B_t/r_j)\,dt .
$$
依次访问一个或两个位置时，每段给 $\alpha G$，最后位置再乘 $h(x)$，其中无穷臂 $h=1$，有限臂 $h=p_l/p_l(0)$。故 $E A_j=\mu+O(r_j)$，$E A_j^2\le C$。若 $k\ge j+2$，先访小环 $k$ 后访大环 $j$ 的中间核可将小环位置换成零，相对误差 $O(r_k/r_j)$，反次序的积分为 $O(r_k/r_j)$。从而
$$
          |\operatorname{Cov}(A_j,A_k)|\le C r_k/r_j .
$$
这里有限臂先访小环时比较所缺的 $h$ 与一之差也只有 $O(r_k)$。相邻层用二阶界。所以每份 $K^{-1}\sum A_j$ 在均方趋于 $\mu$，得 (6)。

把[横场比较 (1)](window.md#比较式)用于 $\lambda_i=v_K(i/L)/m_L$。由 (4) 与 $B(w,u)\le1$，三项质量之比有统一上界 $C$，与 $s$ 无关。固定 $K,L$ 先传到 $\mathbb P$，此时测试只用有限位置，允许按[无迟返 (2)](spine.md#远窗与结论)传实际时间。再由[横场余项 (3)](window.md#多层环窗)和 (6)，
$$
          \limsup_{K\to\infty}\limsup_{L\to\infty}
                  E_{\mathbb P}e^{-sT(v_K)}\le C e^{-2\mu s}.        \tag{7}
$$
在两向速度非零的事件上，双臂在 $Q_{2L}$ 的总时间逐路径为 $O_\omega(L)$。故每个固定 $K$ 都有 $T(v_K)\to0$。由 Fatou 和 (7)，该事件概率至多 $C e^{-2\mu s}$。让 $s\to\infty$，即排除非零速度。

## 同一个终点

余下须把两个光滑终端换成同一格点。这里只比较每次固定的有限前缀。写
$$
         c_R=\alpha b_R/g_R,\qquad y=x/R,\quad x\in A_R .
$$
取 $f_{y,\epsilon}$ 为中心在 $y$、半径 $\epsilon$ 的光滑非负概率窗，$M_{y,\epsilon}=\sum_i R^{-3} f_{y,\epsilon}(i/R)z_i$。令 $\vartheta$ 为垂直最大坐标、通过 $o,x$ 的中点的反射面。用其复反射内积作范数 $\|\cdot\|_\vartheta$，取共轭。则
$$
     \lim_{\epsilon\downarrow0}\limsup_{R\to\infty}
       \sup_{x\in A_R}
          \frac{\|z_x^2-c_R M_{y,\epsilon}^2\|_\vartheta}{g_R}=0 .    \tag{8}
$$
确实可取任一 $x/R\to y_0$ 且最大坐标固定的子列，再取 $c_R\to c$。两侧互离。将平方范数的三项除以 $g_R^2$，再送 $\epsilon\downarrow0$，有
$$
 \begin{aligned}
   \|z_x^2\|_\vartheta^2/g_R^2 &\to 2c^2 G(y_0-\vartheta y_0)^2,\\
   \langle z_x^2\,\overline{\vartheta M_{y,\epsilon}}^{\,2}\rangle/g_R^2
                      &\to 2c G(y_0-\vartheta y_0)^2,\\
   \|M_{y,\epsilon}^2\|_\vartheta^2/g_R^2
                      &\to 2G(y_0-\vartheta y_0)^2 .
 \end{aligned}
$$
中间一行 $\vartheta M$ 仅作空间反射。第一行用 (3)，第二行用磁链 (4)，末行用 W。反射平面在连续式中取相应极限面。对固定 $\epsilon$，移动光滑窗的误差由红外界和固定阶磁矩消去。由紧集上的子列判据得 (8)。

给定两臂前 $n$ 步的函数 $|F|\le1$，读到第 $n$ 步刚到处。对支撑离开 $Q_n$ 的端窗 $a$，其未归一读数有形式
$$
        B(a,a)E_{aa}F = \tfrac12\langle O_F\,\bar z_a^2\rangle,
                         \qquad \|O_F\|_\vartheta\le C_n g_R .       \tag{9}
$$
按[前缀时间密度](../traceaxis/active.md#普通链的绝对时间)，$O_F$ 是各步列及已读停留的积分，含 $F$、步因子、$\prod q_i^{N/2-1}$、有限边削弱权比及活动位置 $a_1,a_2$ 处的 $p_{a_1}z_{a_1}p_{a_2}z_{a_2}$，$p_i=\sqrt{q_i}$。端窗相同，两个终端交换等权，故系数为 $1/2$。反射范数平方展开成两组前缀，先取绝对值去掉 $F$，两侧的削弱只作用在有限个互离的邻域。未归一平面展开及其余实色展开为正，故可去掉削弱。剩下两正两负的四点，异号必跨反射面，每一对至多 $C/R$，用[四标签交换](../../large-charge/labelexchange.md#三角不等式)即得所需平方上界。前缀步数固定，步列数和时间体积均有固定上界。

由 (8)–(9) 的 Cauchy 不等式，$B(x,x)E_{xx}F$ 可换成端窗 $R^{-3}f_{y,\epsilon}(\cdot/R)$ 的未归一读数乘 $c_R$，误差除以 $g_R^2$ 后在上述次序趋零。对 $F=1$ 同样成立，且 $B(x,x)\gtrsim g_R^2$，由 (3) 在整个环带一致。故也能换归一概率。

最后，固定 $\epsilon$ 时新窗的归一前缀与 $P_{ww}$ 的前缀渐近相同。确实 $v=v_R(f_{y,\epsilon})-w$ 有 $G_{\rm lat}(o,v)=0$ 和 $B(v,v)=o(1)$，由 (4) 在同一尺度上取三对窗即可。固定位置上的两窗一荷有界，故[零方向传播 (2)](null.md#结论)应用于 (9) 的局部有界 $O_F$，用平方差分解得到所述比较。移动的中心仍可先取收敛子列并在固定 $\epsilon$ 下代换。因而同终点混合双臂与 $P_{ww}$ 的任一共同前缀子列有相同极限，(7) 已排除其弹道。这和[归约 (3)](drift.md#结论)冲突，证明 (1)。
