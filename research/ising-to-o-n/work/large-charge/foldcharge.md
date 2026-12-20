# 反射中第一次停止与荷二的临界指数

取三维零场最近邻铁磁 XY 模型，先在自由盒取热力学极限。固定 $\beta=\beta_\chi$，用 $z_x=e^{i\theta_x}$，记
$$
 G(x)=\langle z_0\bar z_x\rangle,\quad
 g(r)=G(re_1),\quad k(r)=\langle z_0^2\bar z_{re_1}^2\rangle,\quad
 X_R=\sum_{x\in Q_R}G(x),\quad Q_R=[-R,R]^3\cap\mathbb Z^3 .
$$
二点函数用点积归一。以下有一个二分结论。
$$
 \boxed{\quad p_+=\limsup_{R\to\infty}\frac{\log X_R}{\log R}=\frac32
      \quad\Longrightarrow\quad
      k(r)=r^{-3+o(1)}\quad(r\to\infty).\quad}                     \tag{1}
$$
在较强假设 $X_R\le C R^{3/2}$ 下，结论加强为 $k(r)\asymp r^{-3}$。由[反射尺度估计](../os/reflection.md)的 (7)，无条件已有 $p_+\ge3/2$。所以只要在任意无界的整数列上证明 $k(r)\le C r^{-3-\epsilon}$，其中 $\epsilon>0$ 固定，即能推出 $p_+>3/2$，从而得到一列二点平方和受控且小尺度平方质量消失的非退化尺度。这里尚未排除 (1) 的临界情形，也未证明四点到单泡图的比较。

## 有限尺度式

写 $A=\max_{1\le j\le R} X_j/j^{3/2}$。对整数 $R\ge 16$，$1\le l\le R/8$，有
$$
 \boxed{\quad
 g(3R)\le C A^3 R^{-3/2}\sqrt{l/R}
              + C A^2 \sqrt{R/l}\,\sqrt{k(l)} .
 \quad}                                                               \tag{2}
$$
常数不依赖 $R,l$。第一个误差来自距停止面近的部分和沿源轴的细条。其余部分可以保留一个严格的三点读数。置 $b=3Re_1$，$h(y)=\max(|y_2|,|y_3|)$，$H(y)=\langle z_0 z_b\bar z_y^2\rangle$。面 $P$ 遍历六个平面 $y_i=\pm R$，$d_P(y)$ 是到该面的距离。可将 (2) 的第二项换为
$$
 4\sum_P \sum_{\substack{y\in Q_R\\ d_P(y)>l,\ h(y)>l}}
                 g(2d_P(y)) H(y).                                     \tag{3}
$$

### 普通有向流与停止点

先固定 $R,l$。以下三种有限图实验相互独立地取样。普通开迹在含 $Q_{3R}$ 的大自由盒 $D$ 上从 $0$ 到 $b$。每个面 $P$ 另取两个互相独立、关于 $P$ 对称的大自由盒中的[反射折叠参数](../sector/fold.md)，不同面的样本独立。最后每个大盒各自自由穷竭，所有观测点先固定。

普通开迹用边副本权 $(\beta/2)^m/m!$ 作有向流展开，接上 $0,b$ 两个外端，在每个点均匀配对出入半边，除以无源配分函数。记其测度为 $\mu_D$，总质量为 $G_D(0,b)$。它就是[折叠估计](../sector/fold.md)式 (7) 的路径测度。确实，固定开迹依次经过的顶点 $x_0=0,\ldots,x_n=b$。在点 $v$ 使用 $k_v$ 次配对，包含端点，若余图有 $m_v$ 次配对，则按顺序选出副本消去边阶乘，余配对求和给出
$$
 \frac{m_v!}{(m_v+k_v)!}
 =\int_{[0,1]^{k_v}}\prod_{j=1}^{k_v}s_{v,j}^{m_v+k_v-j}\,ds_{v,j}.
$$
将每个变量的 $m_v$ 次幂吸收到余图边权，正得该式 (7)。路径允许重访。

由[普通单流访问](../switch/visit/ordinary.md)，
$$
 \mu_D(y\text{ 在开迹上})=H_D(y)
     :=\langle z_0 z_b\bar z_y^2\rangle_D
     \le G_D(0,y)G_D(b,y).                                             \tag{4}
$$
第一式是在 $y$ 拆开配对，把 $b$ 通向 $y$ 的段反向。第二式亦可由[双副本定向恒等式](../switch/identity.md) (1) 直接核对。逐重图有 $N_{0+b-2y}\le N_{0-b}$，这里 $0$ 作为荷表示原点。仅在 $y$ 外配对时，两正外端必各自到 $y$，反转从 $b$ 来的段即嵌入异号的计数。在定向数乘积中把 $N_{0+b-2y}^2$ 换成 $N_{0+b-2y}N_{0-b}$ 即得上界。

将每份面参数 $t^i$ 在该面及背面置零，$i$ 标记面和副本，写 $T=\prod_i t^i$，在 $Q_R$ 外置零。故 $T$ 支撑在 $Q_{R-1}$。沿开迹每次到达 $y$，按固定顺序独立作成功概率为 $t_y^i$ 的试验，首次失败即停，记失败的编号为 $i$。试验在给定面参数后进行，重访时使用新的随机数。最迟到达 $\partial Q_R$ 就会停止。将各个停止原因对参数及路径积分，所得总质量恰为 $G_D(0,b)$。

### 浅层用差分

固定致停编号 $i$ 及其面 $P$，先计 $d=d_P(y)\le l$。此时 $y\ne0$。固定全部参数，按入步 $x\to y$ 切开，要求以前各次成功，在 $y$ 只保留第 $i$ 项失败。按[折叠估计](../sector/fold.md)式 (6) 的切路证明，这一项的质量至多
$$
 \frac\beta2 F_T(0,x)(1-t_y^i) G_D(y,b),\qquad
 F_T(0,x)=\sqrt{T_0T_x}\,G_{\sqrt T J\sqrt T}(0,x).
$$
具体地，前段每次经过 $v$ 乘 $T_v$，代入路径展开后弱化前段边耦合并保留两个端点因子即可放大前段质量，因为对固定 $0\le d_e'\le1$，$Z(d'J)/Z(J)$ 随 $J$ 逐边递减。后段只带前段造成的弱化，求和后用 Ginibre 放大至 $G_D(y,b)$。若 $T_0=0$ 则正长度生存前段质量为零。

以 $i'$ 表示同一面的另一份参数。由单调性，$F_T\le F_{t^{i'}}$，后者可取在其整个反射盒内。两份参数独立，故[折叠估计](../sector/fold.md)式 (2) 使上述项在自由穷竭后的上极限至多为
$$
 \frac\beta2 [G(x)-G(\vartheta_P x)]g(2d)G(y-b),
$$
其中 $\vartheta_P$ 是关于 $P$ 的反射，$d=0$ 时取 $g(0)=1$。最近邻性给 $d_P(x)\le d+1$，由轴向凸性及横向反射正性，
$$
 0\le G(x)-G(\vartheta_P x)
 \le C(d+1)g(\lfloor R/4\rfloor)/R.
$$
事实上第 $j$ 和第 $j+1$ 层的二点核之差在横向为半正定，故每一项绝对值至多为对角项 $g(j)-g(j+1)$。这里可由两类反射正性推得每个横向测试的层读数非负、有界、对数凸，从而递减。对 $j\ge R/2$ 用凸性把该差控制到 $C g(\lfloor R/4\rfloor)/R$，再累加至反射层。

由[自由态位置比较](../infrared/scale.md)和 $A\ge1$，
$$
 G(x)\le g(|x|_\infty),\qquad
 g(j)\le C A (1+j)^{-3/2}\quad(0\le j\le 4R).                         \tag{5}
$$
当 $j>R$ 用单调性。每层至多 $C R^2$ 个 $y$，每个 $y$ 至多六个入步，且 $G(y-b)\le g(2R)$。故浅层总量至多
$$
 C R g(\lfloor R/4\rfloor)g(2R)
             \sum_{d=0}^l(d+1)g(2d)
 \le C A^3 R^{-3/2}\sqrt{l/R}.
$$

### 深层用荷二

若因 $i$ 在 $d_P(y)>l$ 停止，则普通路径必须曾访问 $y$ 且 $t_y^i<1$。按[折叠局部时间](../sector/residue/fold-moment.md)式 (5)，每个有限反射盒中 $\Pr(t_y^i<1)\le 2G_{\rm box}(y,\vartheta_P y)$。这也能由该文式 (2) 看出，给定至少一条触面迹访问时 $1-t_y^i$ 的条件均值至少 $1/2$。此处只对访问事件计一次，避免了对同一点重访乘上路径长度。由独立性、(4) 及每面两份参数，深层总量在自由穷竭后至多
$$
 4\sum_P\sum_{y\in Q_R:\ d_P(y)>l} g(2d_P(y)) H(y).
$$
以上所有估计都先在有限图进行，右边至此只涉及有限多个固定自旋矩。

先剔除 $h(y)\le l$ 的细条。在 $|y|_\infty\le R/2$，有 $d_P(y)\ge R/2$，且
$$
 \sum_{y\in Q_R:\ h(y)\le l} G(y)
 \le C A\left(l^{3/2}+l^2\sum_{j>l}j^{-3/2}\right)
 \le C A l^{3/2}.
$$
故这部分由 (4)、(5) 控制在 $C A^3 R^{-3}l^{3/2}$。其余细条上 $H(y)\le C A^2 R^{-3}$，有至多 $C R l^2$ 个点，且 $g(2d_P(y))\le C A l^{-3/2}$。合并给出不超过 (2) 第一项的代价，余下即为 (3)。

若 $h=h(y)>l$，取达到 $h$ 的横向坐标，经反向后记为 $y_j=h$。对平面 $x_j=h-l/2$ 用反射正性，将 $\bar z_y^2$ 与 $z_0z_b$ 分开。前者反射范数平方为 $k(l)$，后者至多为 $2g(2h-l)^2$，由[同号荷配对上界](../sector/matching.md)及两源横坐标均为零而得。允许半整数面。于是
$$
 H(y)\le \sqrt{2k(l)}\,g(h).
$$
最后核对几何求和
$$
 \sum_{y\in Q_R:\ d_P(y)>l,\ h(y)>l}
                g(2d_P(y))g(h(y))\le C A^2\sqrt{R/l}.                   \tag{6}
$$
当面垂直于第一轴时，固定深度的横向和至多 $C A\sqrt R$，再用 $\sum_{d>l}^{2R}g(2d)\le C A /\sqrt l$。当面垂直于第二轴或第三轴时，可取 $y_2=R-d$。固定深度的 $g(h)$ 和至多 $C A R(1+|R-d|)^{-1/2}$，因为对另一个横坐标可用 $\sum_j(1+\max(|j|,a))^{-3/2}\le C(1+a)^{-1/2}$。对 $d\le R/2$ 这仍至多 $C A\sqrt R$。其余 $d$ 有 $g(2d)\le C A R^{-3/2}$，乘上前式对 $d$ 求和至多 $C A^2$。这证明 (6)，代回 (3) 即得 (2)。

## 指数二分与临界性的用途

[反射尺度估计](../os/reflection.md)式 (3) 给出
$$
 g(3R)\ge c R^{-3/2}/A .
$$
这里 $X_{3R}\lesssim X_R$，所以该文 $M_{3R}\le C A^2$。这是使用 $\beta_\chi$ 的关键，来自无限磁化率排除收缩的 Simon 判据。第一次停止的恒等分解本身不要求临界性。

若 $p_+=3/2$，则 $A=R^{o(1)}$。任取固定 $0<\epsilon<1$，取 $l=\lfloor R^{1-\epsilon}\rfloor$。当 $R$ 充分大时 (2) 第一项为 $o(g(3R))$，故
$$
 k(l)\ge c A^{-6} R^{-3}(l/R).
$$
$l$ 随正整数 $R$ 逐一经过所有充分大的整数，因此
$$
 \liminf_{r\to\infty}\frac{\log k(r)}{\log r}
       \ge -\frac{3+\epsilon}{1-\epsilon}.
$$
令 $\epsilon\downarrow0$，再用 (5) 和 $k(r)\le g(r)^2$ 得到 (1)。后者由 (4) 的同端版本或[二谐波上界](../ising-i/harmonic.md)给出。

若 $X_R\le C_0 R^{3/2}$ 一致成立，$A$ 一致有界，改取 $l=\lfloor\delta R\rfloor$，其中 $0<\delta<1/8$ 固定且充分小，使第一项至多 $g(3R)/2$。同样得到 $k(r)\asymp r^{-3}$。而 (3) 和 $g(2d)\lesssim_\delta R^{-3/2}$ 还给出
$$
 \sum_{y\in Q_R:\ h(y)>\delta R} H(y)\ge c_\delta>0.
$$
由 (4)，条件于普通单流的源 $0,b$，开迹在这个远离源轴的区域访问的不同格点数的期望至少为 $c_\delta R^{3/2}$。此陈述取固定 $R$ 后的自由体积极限，只使用有限个访问概率。

## 相对荷二衰减的定量推论

比绝对幂界更灵活的充分条件是对某个 $\epsilon>0$ 和一列趋于无穷的整数 $r$ 有
$$
 k(r)/g(r)^2\le C r^{-\epsilon}.
$$
这时必有
$$
 p_+\ge \frac32+\frac{\epsilon}{40+8\epsilon}.
$$
事实上，若不然，取 $p_+-3/2<\alpha<\epsilon/(40+8\epsilon)<1/8$。于是所有 $R$ 上 $A\le C_\alpha R^\alpha$。对每个大 $l$ 取 $R=\lceil D l^{1/(1-8\alpha)}\rceil$。只须把常数 $D$ 固定得足够大，(2) 第一项与 $g(3R)$ 之比至多 $C_\alpha R^{4\alpha}\sqrt{l/R}\le 1/2$。所以
$$
 k(l)\ge c_\alpha l R^{-4-6\alpha}
 \ge c'_\alpha l^{-(3+14\alpha)/(1-8\alpha)} .
$$
用尺度 $l$ 的 (5) 给 $g(l)$ 上界，得到
$$
 \frac{k(l)}{g(l)^2}
 \ge c''_\alpha l^{-(40\alpha-16\alpha^2)/(1-8\alpha)}.
$$
指数损失严格小于 $\epsilon$，矛盾。这一推论无需事先知道 $G$ 或 $k$ 有临界指数，亦不假设给定序列之外的尺度满足相对衰减。
