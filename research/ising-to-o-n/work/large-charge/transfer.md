# 双重滑动折叠把有限盒的低读数传给全格

三维最近邻零场铁磁 XY，固定 $\beta=\beta_\chi$，有限盒和全格均取自由边界或其穷竭极限。记 $Q_R=[-R,R]^3\cap\mathbb Z^3$，点积二点函数分别为 $G_D(a,b)$ 和 $G_\infty(x)=G_{\mathbb Z^3}(0,x)$。沿用[双重滑动折叠](slide.md)的单层和
$$
 Y_R(D)=\sum_{y\in Q_R,\ y_1=0}G_D(0,y),\qquad
 Y_R^\infty=Y_R(\mathbb Z^3).
$$

## 结论

有固定正整数 $C_0$ 及常数 $C$，对所有 $R\ge1$，置 $D=Q_{C_0R}$，$Y=Y_R(D)$，$X=\sum_{y\in Q_R}G_D(0,y)$，有
$$
 \boxed{\displaystyle
 0\le G_\infty(y)-G_D(0,y)\le C\min\left\{\frac{XY}{R^3},\frac{Y^2}{R^2}\right\}
 \qquad(y\in Q_R).}                                                       \tag{1}
$$
进而对 $1\le r\le R$ 和任意整数 $k\ge R$，
$$
 \boxed{\displaystyle
 Y_r^\infty\le Y+C r^2\frac{Y\min(X,RY)}{R^3},\qquad
 G_\infty(k e_1)\le \frac{C Y}{R k}\min\{\sqrt Y,\sqrt{X/R}\}.}                              \tag{2}
$$
常数与 $R$ 一致。对比直接用全部越界边的 Simon 不等式，折叠的优势是将决定误差的切口权重上界从单层读数降到该读数平方除以半径。以下记 $P=\min(X/R^3,Y/R^2)$。

## 内部终点的软截断

令 $T_x\in[0,1]$ 有有限支撑，$F_T(a,b)$ 为将边强度换成 $\beta\sqrt{T_uT_v}$ 的零场点积乘 $\sqrt{T_aT_b}$。对任意 $y$ 有
$$
 G_\infty(y)
 \le (1-T_0)G_\infty(y)+F_T(0,y)
   +\frac{\beta}{2}\sum_{u\sim v}
            F_T(0,u)(1-T_v)G_\infty(v-y).                               \tag{3}
$$
和遍历有向相邻对。此式只比[软 Simon 递推 (6)](../sector/fold.md)多保留了全程存活项。先在有限自由图，对从 $0$ 到 $y$ 的每条开放游走在每次到访 $x$ 时以概率 $T_x$ 独立通过一次检验，包括最后停止的一次。在第一次失败处截住，按该文 (7) 之前后段分解，首次就在原点失败给第一项，此后失败给最后一项。全部通过时，乘在一条游走上的因子是每次到访的 $T_x$ 的乘积，这恰好提供削弱后的所有键因子和两端的两个平方根。其余配分比随各键强度下降而增大，故这部分至多为 $F_T(0,y)$。取自由极限即得 (3)，也允许 $T_0=0$ 或 $T_y=0$。

## 两端点之一在内区

取 $N=32R$，$n,L$ 分别在 $[N,2N]$ 和 $[4N,8N]$ 的整数中独立均匀抽取。对正第一坐标面 $x_1=n$，在对称盒
$$
 D_{n,L}=[n-L,n+L]\times[-8N,8N]^2
$$
上用[镜面参数 (2)](../sector/fold.md)。另五面各自旋转或反射上述设置。条件于 $n,L$，每面抽两份独立参数，取十二份的逐点乘积 $T$，支撑落在 $Q_{n-1}$。选 $C_0$ 足够大，使 $D$ 包含全部辅助盒和下文固定次数有限反射所需的扩大盒。零场增边给 $F_T(0,y)\le G_D(0,y)$。

固定一面，省去旋转记号，写 $G=G_{D_{n,L}}$，$\vartheta$ 为该面反射。由同面两份独立参数各供一个因子，见[镜面折叠 (9)](../sector/fold.md)，有
$$
 \mathbb E[ F_T(0,u)(1-T_v)\mid n,L]
 \le 2\sum_{\text{六面}}
 [G(0,u)-G(0,\vartheta u)]G(v,\vartheta v)
 \quad(u\in Q_{n-1},\ v\sim u).                                          \tag{4}
$$
右端各项均非负，并且
$\mathbb E(1-T_0)\le C P$。事实上，有限反射比较允许把一对距离至少 $N/8$ 的端点变成从原点到 $Q_R$ 内任意点的读数，同时把图增大至 $D$，将右侧分别对三维盒和单层求平均，故这样的二点值至多为 $C P$。同样的论证表明在 $u_1\le n/2$ 时，正第一面对应的 $G(v,\vartheta v)\le C P$。

为求和，先记录对 $y\in Q_R$ 一致的估计
$$
 \sum_{u\in Q_{2N}}\frac{G_{Q_{12N}}(0,u)}{1+|u-y|_\infty}\le C Y.         \tag{5}
$$
具体地，设 $a(j)=G_{Q_{C_1N}}(0,j e_1)$，$C_1$ 取固定充分大，且 $C_0R$ 更大。按[有限反射比较](slide.md)在扩大图内压缩坐标，$G_{Q_{12N}}(0,u)\le a(|u|_\infty)$，并且
$$
 \sum_{j\le2N}(1+j)a(j)\le C Y,\qquad a(j)\le C Y/(1+j)^2 .
$$
前者把轴点移动到平面内 $\ell^1$ 长度为 $j$ 的各点，再将两横坐标以固定倍率压缩到 $Q_R$ 内，每个终点原像数有统一上界。后者用平面内 $\ell^1$ 长度不超过 $j$ 的所有点做同一比较。这些移动只需固定次数，$a(0)=1$ 可单独保留。对 $|u-y|_\infty\ge |u|_\infty/2$ 的部分，按 $|u|_\infty$ 分层并用第一个和界。在其余部分 $|u|_\infty$ 与 $|y|_\infty$ 可比，故用第二个界，再对 $|u-y|_\infty\le C|y|_\infty$ 求倒数和，即得 (5)。

因此在 (4) 的正第一面项中，对 $u_1\le n/2$ 部分乘 $G_\infty(v-y)$ 再求和，结果至多 $C P Y$。这里用了全格红外上界和 $v\sim u$，也用 $D_{n,L}\subset Q_{12N}$。其余各面的内区同理。

## 近镜面的部分

对 $u_1>n/2$，有 $G_\infty(v-y)\le C/R$。剩余的乘积正是[双重滑动 (4)–(5)](slide.md)控制的量。为说明尺度，按 $k=n-u_1\ge1$ 分层。把 $u$ 的横坐标范围放大至 $[-2N,2N]^2$，$G(v,\vartheta v)$ 在 $k=1$ 时至多为一，其余时至多为 $a(k)$。对每一横坐标 $z$ 和 $1\le k\le N/2$，上述滑动估计为
$$
 \mathbb E_{n,L}\big[G(0,(n-k,z))-G(0,(n+k,z))\big]
 \le C\frac{k}{N}P.                                         \tag{6}
$$
这里仅需 $k\le N/2$ 时使用 (6)，把条件 $k<n/2$ 去掉是因为差非负。证明将 $(n,L)$ 变为 $(n-2k,L+2k)$，新盒包含旧盒，且新镜点等于旧近点。当移位参数仍在原矩形时，由单调性向上比较后求和消去。剩余比例至多 $Ck/N$，近点离原点至少 $N/2$，故其读数至多 $C P$。若 $N/2<k<n/2$，则直接用 $u_1>n/2\ge N/2$ 及 $1\le 2k/N$ 给出带这个限制的同一上界。

乘每层点数、邻点个数和 $G_\infty(v-y)$ 的上界，用上面的 $a(k)$ 求和估计，得到
$$
 C\,\frac{N^2}{R}\frac{P}{N}
      \left(1+\sum_{k\le N} k a(k)\right)
 \le C\,P Y.
$$
六面相加，且由 $Y\ge1$ 可吸收 (3) 中的原点失败项。这就证明 (1)。此处将 $n$ 允许增至 $2N$，故只对 $k\le N/2$ 使用移动消去，较深的层直接估计。

## 传至更远尺度

(2) 第一式为 (1) 求和。由 $1\le Y\le C R$ 及 $X\ge cR$（后者由[自由盒下界](slide.md)保证）可选
$r=\min\{R,\max\{1,\lfloor P^{-1/2}\rfloor\}\}$，使 $r\asymp P^{-1/2}$ 且 $Y_r^\infty\le C Y$。全格逐坐标压缩给 $X_r\le(2r+1)Y_r^\infty$。由[滑动红外上界 (1)](../infrared/scale.md)，对 $k\ge R$，
$$
 G_\infty(k e_1)\le \frac{C X_r}{r^2 k}
           \le \frac{C Y}{r k}\le \frac{C Y\sqrt P}{k}.
$$
这证明 (2) 第二式。临界点用于全格红外控制及其滑动版本，有限反射与软截断仍在自由边界上进行。
