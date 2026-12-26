# 高斯列上两条重配开迹的实际次序相同

**条件定理，研究推导待复核。** [用反向次序的正上界](opposite.md)可去掉下述普通历史条件，其余假设不变。 取[开迹四标式](openword.md)末节的条件及联合聚点。在三维自由 $\beta_\chi$ 上要求磁二点无接触、四点 Wick，且选定的原格半径有[普通历史 (2)](openword.md#时间高矩)，任意指数 $p>0$ 即可。无须磁二点的局部平方可积或另选一串小胞，也不要求尺度协变。

两层在 $V$ 内的占据已相同，为 $L$。写 $m=L(V)$，以 $\eta_\ell(dx\,dt)$ 表第 $\ell$ 层带时间的占据，时间自起点起仅计 $V$ 内，故时间边缘是 $[0,m]$ 上的 $dt$。则存在互逆到零测集的可测映射 $\tau,\omega$，使几乎处处
$$
      \boxed{\quad
       \eta_1=\eta_2=(\mathrm{id},\tau)_*L
                    =(\omega,\mathrm{id})_*(dt|_{[0,m]}).
                \quad}                                             \tag{1}
$$
这里起终点顺序已固定。没有断言 $\omega$ 是连续路径，盒外时间也未读出。证明采用[真空圈访问次序](../current/order.md)的双层标记思路。开迹有端点，补出两层读数所需的是一条开链的占据估计。

## 任意胞宽的占据下尾

记 $c$ 也为 $V$ 内卷积算子，$F=cf,\ J=cg$。以 $\mu$ 表两端含权的未归一测度。[开迹衰减式](../separated/stability.md#三维无接触的-wick-子列)给出
$$
     \int e^{-L(w)}\,d\mu
         =\langle f,(I+cw/2)^{-1}c g\rangle .
$$
可取有界非负连续 $w$，或有限个格胞的非负简单函数，后者由有界逼近、一次占据均值及算子的强收敛即得。对 $k$ 枚标记求导给出密度
$$
 \int\prod_{i=1}^k L(dx_i)\,d\mu
   =2^{-k}\sum_\pi
       F(x_{\pi(1)})\prod_{j=1}^{k-1}c(x_{\pi(j)}-x_{\pi(j+1)})
         J(x_{\pi(k)})\prod_i dx_i .                               \tag{2}
$$
和取所有置换。特别 $L$ 无原子且 $m$ 的各阶矩有限。这里也可直接在零附近展开预解式，再用非负时间在正参数求导并单调送回零，故此段不用普通历史。

将整个 $V$ 等分为边长 $r$ 的二进胞。令
$$
     H(r)=\int_{[-r,r]^3}c(z)\,dz,\qquad
     M_r=|Q|^{-1}\int_{Q\times Q}c(x-y)\,dx\,dy
$$
其中 $Q$ 是任一这样的胞。[坐标压缩和滑动红外](../../infrared/scale.md)传极限，给出
$$
      \inf_{y\in Q}\int_Q c(x-y)\,dx\asymp M_r\asymp H(r)
                                                    \gtrsim r^2.
$$
事实上每个 $y$ 至少有一侧八分体宽 $r/2$，$H$ 固定倍率可比，且 $H(1)>0$。

对任意 $\epsilon>0$ 有
$$
           \int\sum_Q L(Q)\mathbf1_{\{L(Q)\le\epsilon M_r\}}\,d\mu
                                                       \lesssim\epsilon .  \tag{3}
$$
置 $c_\lambda=(I+\lambda c\mathbf1_Q/2)^{-1}c$，开迹的正 Laplace 读数对所有非负端窗成立，故 $0\le c_\lambda f\le cf$，$g$ 同理。由
$c_\lambda f+(\lambda/2)c(\mathbf1_Q c_\lambda f)=cf$
在 $Q$ 上积分得
$$
  \int_Q c_\lambda f\,dx\lesssim \frac{|Q|}{\lambda M_r}.
$$
用 $\lambda=(\epsilon M_r)^{-1}$，对 Laplace 式求导，
$$
  \int L(Q)e^{-\lambda L(Q)}\,d\mu
              =\tfrac12\int_Q(c_\lambda f)(c_\lambda g)\,dx
              \lesssim\epsilon|Q|.
$$
求和即得 (3)。在 $m$ 有固定上界时，每档只保留 $O_\epsilon(r^{-2})$ 个胞，便能使期望损失至多 $O(\epsilon)$。

## 两个次序符号的平方

对相隔固定正距的二进盒 $B,C$，从 $B$ 和 $C$ 分别取胞 $Q,P$，带时标的次序差记为
$$
    D_\ell(Q,P)=\iint_{Q\times P}\operatorname{sgn}(t'-t)
                   \eta_\ell(dx\,dt)\eta_\ell(dy\,dt').
$$
则
$$
 \lim_{r\downarrow0} M_r^{-2}\sum_{Q,P}
    \int\big[L(Q)^2L(P)^2-D_1(Q,P)D_2(Q,P)\big]\,d\mu=0 .          \tag{4}
$$
每个方括号非负。以下在 $x,u\in Q,\ y,v\in P$ 上验算首项，置 $c_{xy}=c(x-y)$。由 (2)，四个位置中 $x,u$ 连续且 $y,v$ 连续的八个次序，合起来在 $u\to x,\ v\to y$ 时给出
$$
   \left\{\tfrac14[F(x)c_{xy}J(y)+F(y)c_{xy}J(x)]+o(1)\right\}
                 c_{xu}c_{yv}.                                    \tag{5}
$$
其余次序至少少一个胞内因子。

在[双层四标 (4)](openword.md#极限的两个有序差)先积掉两个端点，置 $A=\langle f,cg\rangle$。取两份 Wick 矩的乘积，保留含 $c_{xu}c_{yv}$ 的项，除去这两个因子后其系数的极限如下表，尚未乘 $st/16$。

| $(s,t)$ | 系数 |
| --- | --- |
| $(+,+)$ | $2 A c_{xy}^2+4 F(x)c_{xy}J(y)$ |
| $(-,-)$ | $2 A c_{xy}^2+4 F(y)c_{xy}J(x)$ |
| $(+,-),(-,+)$ | 各为 $2 A c_{xy}^2$ |

前两行的胞内对都在第二份中，第一份的端点互连或分别接一条磁腿。末行两对都在第一份中，两个端点只能互连。带符号相加恰为 (5)。这里 $F,J$ 连续有界，$c$ 在分离紧集上一致连续。每一对胞内点至多在一份 Wick 矩中异号，故不出现 $c_{xu}^2$ 或 $c_{yv}^2$。少一个胞内因子的积分求和后至多损失 $O(r^3/M_r)=o(1)$，从而证明 (4)。

令 $d_{\ell,r}(x,y)=D_\ell(Q,P)/(L(Q)L(P))$，零分母取零。它在 $d\mu\,L(dx)L(dy)$ 下几乎处处收敛到
$d_\ell=dD_\ell/d(L\otimes L)$，因为对每张表只是有界函数的二进条件期望。由 (3)，在 $m\le K$ 内任一个位置所在胞的质量小于 $\epsilon M_r$ 所花的两位置测度为 $O(K\epsilon)$。其余部分的
$1-d_{1,r}d_{2,r}$ 积分由 (4) 左侧求和式乘 $\epsilon^{-2}$ 上盖。先令 $r\downarrow0$，再令 $\epsilon\downarrow0,\ K\uparrow\infty$，得到
$$
              d_1(x,y)=d_2(x,y)\in\{-1,1\}
                                       \quad(L\otimes L\text{ 几乎处处}).
$$
已用可数个分离盒和无原子性恢复全部位置对。

给定位置对时，次序符号的均值模达到一，故两层各自的次序符号几乎处处就是 $d_1(x,y)$。对第二枚标记积分，两层都得
$$
              m-2t=\int d_1(x,y)\,L(dy)
                          \quad(\eta_\ell\text{ 几乎处处}).
$$
这证明同一位置决定同一时刻。

## 同一时刻的位置

还要排除时间边缘给定以后的位置分布有两处支撑。对相隔固定正距的盒 $B,C$，在一层开迹上取 $2k$ 个先后交替落入 $B,C$ 的标记，$k=2,3$。它们按时间排序后的空间联合密度有只依赖盒和 $k$ 的上界。

确实在互离小窗上，按[分段反向](openword.md#时间高矩)反转第 $1,2$ 枚之间直到第 $2k-1,2k$ 枚之间的各段。得物理荷
$$
       a-b+\sum_{j=1}^k(x_{2j}-x_{2j-1}),\qquad
                    \sum_{j=1}^k(x_{2j}-x_{2j-1}).
$$
端点互连或各自积分。其余配对必跨越 $B,C$。复 Wick 上界、端点行和与分离点值界给所述一致上界。若端点与标记同点可按标签区分，或先限定所有标签互离，最后由占据无原子恢复。以时间边缘无原子传排序，以非负性传上界。两侧内的空间间距不进入常数。

在 $\lambda\le m\le K$ 上把时间归一为 $[0,1]$，用 (3) 对 $r,s$ 两种宽度同时选胞。由此满足[四时交替控制时间跨度](../current/time.md#四时交替控制同一胞的时间跨度)与[六时交替](../current/time.md#六时交替的矛盾)的两个输入。即每侧可选至多 $C_\epsilon u^{-2}$ 个宽 $u$ 的胞，漏掉的时间期望任意小，同时交替四标的同侧各在一胞的积分期望至多 $C s^3 r^3$，交替六标对应上界为 $C r^{12}$。所引论证固定时间原点，只用线性先后，故直接适用于开迹。若时刻给定的位置分布在 $B,C$ 上有正的平均重叠，它给出某个固定大倍率 $s/r$ 下六标的下界 $c r^{10}$，矛盾。送 $\lambda\downarrow0,\ K\uparrow\infty$，得 (1)。
