# 触面迹的局部时间与镜面矩

沿用[单份流的镜面折叠](../fold.md)的有限图、过格点镜面 $S$、左内区、反射 $\vartheta$ 和两套方向 $\eta,\alpha$。以下在无场的铁磁 XY 自由态上工作。令 $z_x=e^{i\theta_x}$、$G_{xy}=\langle z_x\bar z_y\rangle$、$F_{ac;bd}=\langle z_a z_c\bar z_b\bar z_d\rangle$。点 $a,c$ 在左内区，可重合。定义

$$
U=G_{a,\vartheta a},\qquad V=G_{c,\vartheta c},\qquad
g=G_{ac},\qquad r=G_{a,\vartheta c}.
$$

折叠后 $\alpha$ 在镜面不要求平衡，也不在镜面配对。每条完全位于内部的分支为闭迹，另一类分支是两端在镜面、内部不遇镜面的有向迹，称触面迹。两端可在同一镜面点。记所有触面迹的集合为 $\mathcal P$。

## 共同实现

条件于真空折叠的有向边与内部各点 $\alpha$ 配对。若点 $x$ 有 $r_x$ 个配对段，则给它们和一个额外空位分配独立于其余点的 $\operatorname{Dirichlet}(1,\ldots,1)$ 权，即 $r_x+1$ 个非负数和为一的单纯形上的均匀概率律。$r_x=0$ 时空位权为一。写 $L_p(x)$ 为触面迹 $p$ 在 $x$ 处所有配对段的权和，置

$$
\Lambda_x=\sum_{p\in\mathcal P} L_p(x),\qquad t_x=1-\Lambda_x.
$$

这正是[折叠参数](../fold.md)的共同实现。若已披露的触面迹在 $x$ 处占 $h$ 段，未披露闭迹占 $l$ 段，则 $t_x$ 条件律为 $\operatorname{Beta}(l+1,h)$，$h=0$ 时为常数一。此即该文式 (4) 乘上相应配对阶乘后得到的分布。特别地，$\mathbb E\Lambda_x=G_{x,\vartheta x}$。

### 标号插入

在 $x$ 添 $m$ 对带标签的外端，每对一正一负，$\eta,\alpha$ 的符号均按红层 $z_x\bar z_x$ 给出。这不改变任何原边权或角积分。先把每对视作一条有标记的自环，在 $r_x+m$ 个口上均匀配对，再缩去所有标记。所得原点配对仍是均匀的。给定缩去后的配对，若标签分配到各段及空位的数目为 $(n_1,\ldots,n_{r_x},n_0)$，则这一特定标签分配的补全数为 $\prod_{j=0}^{r_x}n_j!$。因为每一段中的标签可自由排列，空位标签组成任意置换，代表只含标记的游离圈。故分配的概率为

$$
\frac{r_x!}{(r_x+m)!}\prod_{j=0}^{r_x}n_j!,
$$

即先抽上述 Dirichlet 权、再独立抽各标签所落段的混合律。这个证明与[局部自环](../local.md)的整数拆分相容，这里无需取大强度极限。

## 任意阶镜面读数

任取带标签的左内点 $x_1,\ldots,x_k$，允许重合。则

$$
\boxed{
\mathbb E\sum_{\substack{p_1,\ldots,p_k\in\mathcal P\\p_i\text{ 两两不同}}}
\prod_{i=1}^k L_{p_i}(x_i)
=\left\langle\prod_{i=1}^k z_{x_i}\bar z_{\vartheta x_i}\right\rangle .}
\tag{1}
$$

证明在各点按上文插入红标记。切开全部标记后，所有 $2k$ 个外端均直接通到镜面的充要条件是这些标记位于两两不同的触面迹上。若有两个位于同一触面迹，相邻两标记之间必留下一个内部直连段。若有标记落于闭迹或游离圈也必有内部直连。连续标记之间的零长直连亦计入。

在全部外端通到镜面的情形下，反转每个负外端到镜面的 $\alpha$ 方向，$\eta$ 不变，保留各点配对。此时全部 $\alpha$ 外端同号，因而反向构造中它们必各自通镜面。变换可逆且不改变权。每对原红腿变为红正腿与蓝负腿，正给出 (1)。这里没有假定各 $p$ 之间独立。

### 同点的全部阶

固定 $x$，在折叠真空中先不在 $x$ 配对。其余配对给出的段中，从 $x$ 去镜面的段数与从镜面到 $x$ 的段数相同，记共同数目为 $H_x$。另有 $l$ 条从 $x$ 返回 $x$ 的段。条件于这一披露，$H_x=h$ 时，

$$
\Lambda_x\sim\operatorname{Beta}(h,1),\qquad
\mathbb E\big[\Lambda_x^k\mid H_x=h\big]=\frac h{h+k}
\quad(k\ge1).
\tag{2}
$$

$h=0$ 时第一式解释为恒等于零的随机变量。若 $h>0$，则 $h$ 个触面入口各自开始一条经 $x$ 的触面迹，给这 $h$ 条迹各一个坐标，再给其余部分一个坐标。条件于上述披露，这 $h+1$ 个总权联合服从 $\operatorname{Dirichlet}(1,\ldots,1)$。确实，$l$ 条返回段在 $h$ 条迹和纯返回圈之间均匀作整数拆分。固定拆分后的补全数是 $h!l!$，由镜面出口的双射、各迹内部顺序与游离返回圈的置换给出。若拆分为 $(l_1,\dots,l_h,l_0)$，则各坐标的 Dirichlet 参数分别是 $1+l_j$，含空位的剩余坐标也如此。对所有等概率拆分求和，联合密度由多项式定理变为常数。

因此以 $(h)_{\underline k}$、$(h+1)_{\overline k}$ 分别表示下降、上升连乘，由 (1) 得

$$
\boxed{
\langle z_x^k\bar z_{\vartheta x}^{\,k}\rangle
=\mathbb E\frac{(H_x)_{\underline k}}{(H_x+1)_{\overline k}} .}
\tag{3}
$$

特别有

$$
3\mathbb E\Lambda_x^2
=2G_{x,\vartheta x}+F_{xx;\vartheta x\,\vartheta x}.
\tag{4}
$$

由 $0\le F_{xx;\vartheta x\,\vartheta x}\le G_{x,\vartheta x}^2$，
$2G_{x,\vartheta x}/3\le\mathbb E\Lambda_x^2\le (2G_{x,\vartheta x}+G_{x,\vartheta x}^2)/3$。此外 $\Pr(H_x\ge2)\le6G_{x,\vartheta x}^2$，因为 (3) 中 $k=2$ 的因子在整数 $h\ge2$ 上至少为 $1/6$。于是

$$
0\le 2G_{x,\vartheta x}-\Pr(\Lambda_x>0)\le6 G_{x,\vartheta x}^2.
\tag{5}
$$

## 二点的精确式

令

$$
S_1=F_{ac;\vartheta a\,\vartheta c},\quad
S_2=F_{a\,\vartheta c;c\,\vartheta a},\quad
S_3=F_{a\,\vartheta a;c\,\vartheta c}.
$$

沿用[折叠披露](../fold.md)的正测度 $\rho$，其中 $K$ 是删弱后的内部耦合，$q$ 为披露引起的整数荷。记

$$
Z_0=Z_K(q),\quad X=Z_K(q+a-c),\quad Y=Z_K(q-a+c),\quad p=\sqrt{t_a t_c}.
$$

所有这些配分函数非负。下式不除以 $Z_0$，在 $Z_0=0$ 的披露也有意义。则

$$
\boxed{
2\mathbb E\Lambda_a\Lambda_c=S_1+S_2-\int p^2 XY\,d\rho .}
\tag{6}
$$

**证明。** 在 $a,c$ 各放一对红标记。两者共处触面迹的质量记为 $B=\mathbb E\sum_{p'\in\mathcal P} L_{p'}(a)L_{p'}(c)$。已知 $\mathbb E\Lambda_a\Lambda_c=S_1+B$。切开两个标记后，$B$ 的两种顺序各有一条规定的异点直连段和两条通面段。给定无向直连的两端标签以及规定的通面标签，改变 $\alpha$ 外端符号而保留 $\eta$ 时，只要直连两端仍异号，就可沿相应段反向。这是保权双射。交换每点的两个标签在 $\alpha$ 层的角色也不影响计数，因为 $\eta$ 的约束只用到每点符号之和。故每个给定的一条异点直连标签方案质量相同。

对 $S_2$，$\alpha$ 在 $a$ 的两个外端均为正，在 $c$ 的两个外端均为负，$\eta$ 仍在各点平衡。四条均通面给出 $S_1$。恰一条直连有四种标签组合，质量为 $2B$。两条直连时，披露所有触面迹后四个外端均在余图，余图两层各有 $q$，另插入相反的 $a-c$、$c-a$，四条外腿给出因子 $t_at_c$。这给出 $\int p^2XY\,d\rho$。三项相加即证 (6)。若 $a=c$，两点仍按有标签的两组端处理，此时也可直接用 (4) 核对。

## 保留误差的双访上界

写 $D=-\kappa_4(\Re z_a,\Re z_c,\Re z_{\vartheta a},\Re z_{\vartheta c})$。有

$$
\boxed{\begin{aligned}
\mathbb E\Lambda_a\Lambda_c
&=UV+2gr-4D\\
&\quad-\left\|\frac{p(X+Y)}2-(g-r)Z_0\right\|_{L^2(\rho)}^2
-\frac14\int (1-p^2)(X^2+Y^2)\,d\rho .
\end{aligned}}
\tag{7}
$$

确实，$S_3$ 的 $\eta$ 需要 $2a-2c$，$\alpha$ 不要求任何新外端，可照真空披露。因此 $\int X^2\,d\rho=\int Y^2\,d\rho=S_3$。又由折叠差分式有 $\int Z_0^2=1$、$\int p Z_0 (X+Y)/2=g-r$。展开平方得

$$
\int p^2 XY\,d\rho
=2(g-r)^2-S_3
+2\left\|\frac{p(X+Y)}2-(g-r)Z_0\right\|_2^2
+\frac12\int(1-p^2)(X^2+Y^2)\,d\rho.
$$

代回 (6)，用 $S_1+S_2+S_3=2(UV+g^2+r^2)-8D$ 即得 (7)。

所有误差项非负，且 $D\ge0$ 见[双副本定向数](../../switch/identity.md)。同一证明还给出

$$
S_1\ \le\ \mathbb E\Lambda_a\Lambda_c
\ \le\ \min\{UV+2gr-4D,(S_1+S_2)/2\}.
\tag{8}
$$

上式用于带局部时间的二阶矩。不同点在给定访问集合之后的权没有被当成相互独立。

## 镜面角差的正表示

实际自旋的整个余弦差场有如下耦合。在上面的 Dirichlet 分配中，用 $L_\lambda(x)$ 同样记录不触面的内部闭迹 $\lambda$ 在各点得到的权，$L_0(x)$ 表示额外空位权。给每条内部闭迹独立指派一个公正符号 $\varepsilon_\lambda$，给每个点独立取 $A_x$ 服从 $[-1,1]$ 上的反正弦律，即均匀角的余弦。这些新变量与路径和分配独立。则有联合分布恒等式

$$
\boxed{
\big(\cos(\theta_x-\theta_{\vartheta x})\big)_x
\ \overset{\rm law}=\
\left(\Lambda_x+\sum_{\lambda\text{ 内闭迹}}\varepsilon_\lambda L_\lambda(x)
+A_x L_0(x)\right)_x.}
\tag{9}
$$

### 实坐标证明

在左内点令 $\theta_x=\psi_x+\varphi_x$，$\theta_{\vartheta x}=\psi_x-\varphi_x$，用两个独立圆周 Haar 角。该满射群同态保持概率 Haar 测度。镜面上令 $\psi_x=\theta_x$、$\varphi_x=0$。折叠后的边指数为 $2J_{ij}\cos(\psi_i-\psi_j)\cos(\varphi_i-\varphi_j)$，面内边取原耦合一半。所求余弦为 $2\cos^2\varphi_x-1$。

逐边按次数展开指数，固定全部带标签的边副本。$\psi$ 的角积分非负，因为它等于在各点平衡的 $\eta$ 定向数除以 $2^{\#\text{边副本}}$。$\varphi$ 则用实坐标 $(X,Y)=(\cos\varphi,\sin\varphi)$。每条边的内积展开为两种颜色 $X$ 或 $Y$，触面边只能取 $X$。在一个内点，若两种颜色半边数各为 $2n_X,2n_Y$，写 $r=n_X+n_Y$，则

$$
\int X^{2n_X}Y^{2n_Y}\,d\varphi/(2\pi)
=\frac{(2n_X-1)!!(2n_Y-1)!!}{2^r r!}.
$$

若任一数为奇，即使再乘任意有界 $\cos^2\varphi$ 函数，积分也为零。上式分子正是同色无向配对数。故每个点采用无向配对并赋 $1/(2^r r!)$，每条内部闭迹可独立染为 $X,Y$，触面迹必须染为 $X$。

这一无向配对边缘与开头的 $\alpha$ 定向表示完全相同。对固定无向配对，内部闭迹和触面迹均有两种定向；设条数分别为 $n_{\rm cl},n_{\rm op}$，边副本总数为 $m$，则 $m=\sum_x r_x+n_{\rm op}$。定向表示给出的因子为 $2^{-m}2^{n_{\rm cl}+n_{\rm op}}/\prod_x r_x!$，这与实坐标配对因子乘 $2^{n_{\rm cl}}$ 相等。面内的单边触面迹也满足这一计数。

给定染色后，全体 $\cos^2\varphi_x$ 的读数是各点独立的 $\operatorname{Beta}(n_X+1/2,n_Y+1/2)$。这从保留有界单点测试函数的积分立即得到。另一方面，用 $B_x=(1+A_x)/2\sim\operatorname{Beta}(1/2,1/2)$ 把空位权分成 $B_xL_0(x)$ 与 $(1-B_x)L_0(x)$，相当于将 Dirichlet 分配中最后的参数 $1$ 拆成 $1/2,1/2$，可由独立 Gamma 变量归一化看出。前一半给 $X$、后一半给 $Y$。其余各段按迹色分到两边，总 $X$ 权恰具上述 Beta 律。把总 $X$ 权乘二减一，即证 (9)。

### 多点与有符号测试

记 $C_x=\cos(\theta_x-\theta_{\vartheta x})$。在 (9) 的实现里，$\Lambda$ 是 $C$ 给定未染色配对及 Dirichlet 权后的条件期望。于是对任意实测试 $h$ 和凸函数 $\Phi$，在期望有定义时有

$$
\mathbb E\Phi\Big(\sum_x h_x\Lambda_x\Big)
\le\mathbb E\Phi\Big(\sum_x h_x C_x\Big).
\tag{10}
$$

还有逐项非负的联合矩比较。对允许重复的任意点列，

$$
\left\langle\prod_i z_{x_i}\bar z_{\vartheta x_i}\right\rangle
\le\mathbb E\prod_i\Lambda_{x_i}
\le\mathbb E\prod_i C_{x_i}.
\tag{11}
$$

左边来自 (1)，右边由展开 (9) 后各独立符号及反正弦变量的奇矩为零、偶矩非负得到。

二阶时有更精确的正核分解，

$$
\begin{aligned}
\mathbb E C_a C_c-\mathbb E\Lambda_a\Lambda_c
&=\mathbb E\sum_{\lambda\text{ 内闭迹}}L_\lambda(a)L_\lambda(c)
+\tfrac12\mathbf1_{a=c}\mathbb E L_0(a)^2\\
&=\tfrac12\int p^2XY\,d\rho .
\end{aligned}
\tag{12}
$$

第一式由条件独立性，第二式由 $\mathbb E C_a C_c=(S_1+S_2)/2$ 与 (6)。两边的差核同时逐点非负和半正定。再令 $S_x'=\sin(\theta_x-\theta_{\vartheta x})$，由 $\mathbb E S_a'S_c'=\mathbb E C_aC_c-S_1$ 与 (1) 得

$$
\mathbb E S_a'S_c'
=\mathbb E\sum_{\lambda\text{ 全部迹}}L_\lambda(a)L_\lambda(c)
+\tfrac12\mathbf1_{a=c}\mathbb E L_0(a)^2.
\tag{13}
$$

此处全部迹指内部闭迹与触面迹之和。式 (13) 是二阶恒等式，未将余弦场的独立符号表示直接用于正弦场的高阶矩。

## 近面层的通量与访问

以下先取最近邻模型的平直点镜面。对每个左侧近面点 $y$，记其唯一法向邻接面点为 $s(y)$，边耦合均为 $\beta>0$，近面点集写 $\Sigma$。左内点 $x$ 可在任意深度。置

$$
B_y=\tfrac12\left[\sin(\theta_y-\theta_{s(y)})+\sin(\theta_{s(y)}-\theta_{\vartheta y})\right]
=\cos(\psi_y-\psi_{s(y)})\sin\varphi_y.
$$

对触面迹 $p$，以 $N_y(p)$ 计两端中经 $y,s(y)$ 这条边到达镜面的端数，可能为零、一、二。则

$$
\boxed{
2\beta\,\mathbb E[S_x' B_y]
=\mathbb E\sum_{p\in\mathcal P}L_p(x) N_y(p),
\qquad
\beta\sum_{y\in\Sigma}\mathbb E[S_x' B_y]=G_{x,\vartheta x}.}
\tag{14}
$$

对第一个等式，只把该接缝的 $\cos\varphi_y$ 改为 $\cos(\varphi_y-u)$，取插入 $e^{2i\varphi_x}$ 的未归一化期望在 $u=0$ 的导数，再除以原配分函数。直接求导得 $2i\beta\,\mathbb E[S_x' B_y]$。按 $\alpha$ 定向展开，$x$ 的两条同号外腿必通面。接缝上每条到面的指定段贡献 $e^{iu}$。其他触面迹的端点符号相反，整迹反向后导数相消。按 (1) 的单标记双射，余下的和就是右端乘 $i$。除去 $i$ 即证第一式。每条有 $L_p(x)>0$ 的触面迹有两个这样的边端，求和即得第二式。也可同时把全部左侧角平移 $u$、右侧角平移 $-u$，直接由变量代换得第二式。

有常数 $c_\beta=\min\{\beta,1/(2\beta)\}$，使

$$
0\le \mathbb E[S'_x S'_y]\le \frac4{c_\beta}\mathbb E[S'_x B_y],\qquad y\in\Sigma.
\tag{15}
$$

证明把 $S'_x/2=\cos\varphi_x\sin\varphi_x$ 保留在两边，相应将 $S'_y/2$ 改成 $B_y$。如同 (9) 的实坐标表示，逐边计数并给全部非目标边副本染色。目标边的 $n$ 个副本只允许 $X$ 色，其权与角因子为
$(2\beta)^n\cos^n(\psi_y-\psi_{s(y)})\cos^n\varphi_y/n!$。每一项角积分非负。

* 当 $n\ge1$ 时，取右侧 $n-1$ 个副本。由于 $B_y$ 的插入，$\psi$ 积分完全不变。$\varphi$ 的被积单项恰少两个 $\cos\varphi_y$ 因子，非零项仍是偶幂，故积分不减。系数比为 $n/(2\beta)$。
* 当 $n=0$ 时，取右侧一个副本。$\varphi$ 积分完全不变，$\psi$ 部分多乘 $\cos^2(\psi_y-\psi_{s(y)})$，积分至少为原来的 $1/2$，因为余弦平方的常数 Fourier 系数为 $1/2$，其余系数与其他边系数均非负。系数比为 $2\beta$。

每项的替代至少保留 $c_\beta$ 倍，每个右侧项至多被用两次，补回 $S'_y$ 的因子二便是 (15)。这个论证允许 $x=y$。

由 (13)–(15) 得

$$
\boxed{
\sum_{y\in\Sigma}\mathbb E\sum_{\lambda\text{ 全部迹}}L_\lambda(x)L_\lambda(y)
\le\frac4{\beta c_\beta} G_{x,\vartheta x}.}
\tag{16}
$$

特别地，按 $L_p(x)$ 偏置抽取一条触面迹及整个配对环境，归一化因子是 $G_{x,\vartheta x}$。在此律下 $\sum_{y\in\Sigma} L_p(y)$ 的均值不超过 $4/(\beta c_\beta)$。这只控制近面层的局部时间，未将其替换成全部未加权的访问点数。

### 未加权近面访问次数

若各点度数有界，边耦合有界，则 (16) 在第二个因子换成实际配对段数后仍然成立，只需更换常数。记 $k_\lambda(y)$ 为迹 $\lambda$ 在点 $y$ 的段数，则

$$
\boxed{\sum_{y\in\Sigma}\mathbb E\sum_{\lambda\text{ 全部迹}}L_\lambda(x) k_\lambda(y)
\le C G_{x,\vartheta x}.}
\tag{17}
$$

因此按 $L_p(x)$ 偏置抽取的触面迹在近面层的总访问次数，包括重复访问，均值有统一上界。

为证 (17)，先条件于未分配 Dirichlet 权的边及配对。若 $x\ne y$，$k_\lambda(y)=(r_y+1)\mathbb E[L_\lambda(y)\mid\text{配对}]$。若 $x=y$，用

$$
\mathbb E[L_\lambda(y)^2\mid\text{配对}]
=\frac{k_\lambda(y)(k_\lambda(y)+1)}{(r_y+1)(r_y+2)}.
$$

故 (17) 中每项至多为 (13) 右端加权 $r_y+2$ 的积分。要将该因子去掉，可按每个固定的无向边重数使用 (13)。确切地说，清除共同配分函数分母后，(13) 的推导逐边按次数成立。也可先让每条折叠边的耦合独立变化，取恒等式两边绝对收敛幂级数的同一次数系数。$r_y$ 是邻边总次数的一半。

在 $S'_x S'_y$ 的实坐标非负展开中，固定边 $e$ 各色副本数 $n_{e,X},n_{e,Y}$ 及其他所有边的颜色次数，写相应未归一化项为 $W(n)$。在一种颜色上 $n=n_{e,c}\ge2$ 时有

$$
n(n-1)W(n)\le (2J_e)^2 W(n-2).
\tag{18}
$$

这里右侧仅删去指定颜色的两个副本。$\varphi$ 积分在删去同色两份后不减，因为非零的单点单项均为偶幂，删去的两个坐标因子乘积在两端均在 $[0,1]$ 内。$\psi$ 积分多乘的因子为 $\cos^2(\psi_i-\psi_j)\le1$，但其余余弦积可能变号。故须用定向计数。去掉两份后，若原项的 $\psi$ 积分非零，各点度数仍为偶。记余图中平衡定向数为 $N_0$，带 $2i-2j$ 的定向数为 $N_2$。则 $N_2\le N_0$，因为暂在 $i,j$ 外各点配对，固定无向配对后，两点间的段采用中心二项选择获得平衡，偏一档的二项数不超过它。回返点段和闭圈的方向数相同，所有已配对点的阶乘因子亦相同。添回两份后 $\psi$ 积分与原余图积分的比为 $(2N_0+2N_2)/(4N_0)\le1$，若余图积分为零则原项也为零。再计入边系数和阶乘即得 (18)。

逐项移位并用 $n\le1+n(n-1)$，得到每个边色次数在该正展开中的加权均值至多 $1+4J_e^2$。若 $S'_xS'_y$ 的总读数为零则加权积分也为零。由度数和耦合上界，$r_y+2$ 的插入只付统一常数。结合 (16) 完成证明。
