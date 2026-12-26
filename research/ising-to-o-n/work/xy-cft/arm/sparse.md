# 已指定切口时的停后小集与短偶极

**研究推导，待复核。** 三维自由 XY，$\beta_\chi$，最大范数。外半径 $R$ 只要求[普通历史 (1)](../axis/cell.md)，即对固定 $0<\alpha<1$ 有
$$
       X_l/X_R\lesssim(l/R)^{1+\alpha},\qquad
                      1\le l\le R,\qquad g_l=X_l/l^3.
$$
写 $b_R=\sqrt{C(2\cdot0-2Re_1)}$，$\Gamma_R=R^3 b_R$。取三点 $x,a,b$，有
$c_0 R\le|a-x|,|b-x|\le C_0 R$，两端可重合。记
$$
 V=x+Q_{\lfloor c_0R/8\rfloor},\qquad
 \mathcal P(F)=\frac1{g_R b_R}\int\!\!\int_{\{x_v=x\}}
                                      F\,dv\,d\mu_{ab}.
$$
这里普通桥总质量为 $G(a,b)$，标记 $v$ 记录桥在 $x$ 的一枚真实时间。$\mathcal P(1)\lesssim1$，由[一访上界](../../embedding/association/residence-power.md)及二荷合格性。

从 $a$ 读到某次到达时停止，记 $u$ 为到达点，$\mathcal S$ 为所读记录，$q$ 为此时的剩余平方振幅。规则可知道 $x,a,b$ 的位置，使用独立随机数，但不读真实终端标签、切口 $v$ 及到达点当次停留。只保留停止在 $V$ 中、且从 $a$ 起已经访问 $V$ 的样本。到达本身可以是首次访问。设 $E\subset V$ 由 $\mathcal S$ 决定，记
$$
                 Y(E)=\Gamma_R^{-1}
                              \int_{\text{停止后至 }v}\mathbf1_{x_t\in E}\,dt ,
$$
未停或停止晚于 $v$ 时令 $E=\varnothing,Y=0$。存在 $\theta>0$ 使
$$
   \boxed{\qquad
           \mathcal P Y(E)
             \lesssim\left(R^{-1}+\mathcal P[|E|/R^3]\right)^\theta .
   \qquad}                                                         \tag{1}
$$
为说明下文使用的加强，先在 $0<d\ll1,\ dR\ge K$ 时取一个短偶极尺度 $s=s(d)$，$K$ 是充分大的常数。令 $W_s(y)=y+s e_1+Q_{\lfloor s/8\rfloor}$。还有
$$
 \boxed{\qquad
       \mathcal P Y(L_d)\lesssim d^\theta,\qquad
       L_d=\left\{y\in V:\ \operatorname{av}_{w\in W_s(y)}G_q(y,w)
                                                 <c_1 g_s\right\}.
 \qquad}                                                           \tag{2}
$$
$G_q$ 含端点振幅，$c_1>0$ 固定充分小。$L_d$ 允许与已知路径重叠。

## 整桥留下的读数

真时间表记为 $T$，全程结束时的剩余平方振幅为 $q'=1-T$。在任意有限图有
$$
 \begin{aligned}
   0\le{}&2\int T_x[G(y,w)-G_{q'}(y,w)]\,d\mu_{ab}\\
      \le{}&\tfrac12\big[G(y,a)H_{bw}(x)+G(y,b)H_{aw}(x)
                    +G(w,a)H_{by}(x)+G(w,b)H_{ay}(x)\big],\\
       &\hspace{20mm} H_{ij}(x)=C(2x-i-j).
 \end{aligned}                                                     \tag{3}
$$
由余弦 Ginibre，$H_{ab}(x)G(y,w)$ 至多为
$C(2x-a-b+y-w),C(2x-a-b+w-y)$ 的均值。两项中 $y,w$ 直配均给
$2\int T_x G_{q'}(y,w)d\mu_{ab}$，见[同图保留配偶](../pressure/mass.md#在原测度保留一条配对)。第一项其余读数先抽 $y\to a$ 或 $y\to b$，在余图把两枚 $x$ 到其余负标签的读数按 Ginibre 放回原图。第二项同理，得到 (3)。

取 $s$ 为 $[1,c_2dR]$ 中最大化 $X_s/s^{\alpha/2}$ 的二进半径，$c_2>0$ 可任意小固定。由[短偶极的选取](../axis/cell.md#保留空隙的停后标记)，
$$
       c_3 d^2 R\le s\le c_2 dR,\qquad
       G(y,w)\ge 2c_1 g_s\ (w\in W_s(y)),\qquad g_s\gtrsim g_R/d .
$$
在 $|y-x|\ge d^{1/10} R$ 时，$w$ 亦满足该距离下界的一半。由[局部荷表 (3)](../axis/cell.md#不同距离的局部荷表)，(3) 右端至多为 $C d^{-1/2} b_R g_R^2$。确实对半径 $l$ 用 $g_l\lesssim g_R(R/l)^2$ 和二荷包络
$D_l=b_R(R/l)^\rho$，$3-\alpha<\rho<3$。$H_{bw}(x)$ 中一枚双荷和一枚普通腿只损失 $(R/l)^{\rho+1}$，$b$ 腿及 $G(y,a)$ 仍在原尺度。
在任何这样的停止以前或当时均有 $G_q\ge G_{q'}$。故由 (3)、小盒体积及 Markov，
$$
                        \mathcal P[|L_d|/R^3]\lesssim d^{3/10}.
                                                                    \tag{4}
$$
这里固定格点后按自由盒穷竭传递 (3)，有界步列先行，见[普通桥的紧性](../drift/image.md#不损失的方向)。也可把 $L_d$ 先定义成有限图上的严格不等式，取下极限。

## 固定标记与停后抽样

对 $0<\xi<3-\rho$ 和任意固定 $p\ge1$ 有
$$
      \mathcal P\left[
       \left(\sup_{y\in V,\ 1\le l\le cR}
          \frac{T(y+Q_l)}{\Gamma_R(l/R)^\xi}\right)^p
                  + (T(V)/\Gamma_R)^p\right]\lesssim_p1 .            \tag{5}
$$
这里 $c$ 是充分小的正常数。按[实际标记与全程时间 (3)](../axis/inner.md#以真实标记积分代替定长时钟)，在 $l$ 格内按时间再抽 $n$ 枚标记，$n$ 为充分大固定偶数。分离部分要求它们彼此及到 $x$ 都相隔至少 $c_n l$。连同 $x$ 按路径次序给交替二荷，两枚原端是普通腿。先假设 $|a-b|\gtrsim R$，由局部荷表，除回 $g_R b_R\Gamma_R^n$ 后，标记处在给定格内的贡献至多
$$
                      C_n(R/l)^\rho(l/R)^{n(3-\rho)}.
$$

若 $|a-b|\le c_0R/10$，用分开两端与所有标记的一个坐标中间面作反射 Cauchy。因 $n+1$ 为奇，两枚原端同号，反射范数至多 $C g_R$，由复 Wick。其余二荷及镜像均分离，局部荷表仍给 $C_n D_l^{n+1}$ 的范数上界。故相同公式覆盖这一情形。未分离部分按[小盒分格](../axis/cell.md#小盒的最高占据)由再小一固定大倍的子格承载固定比例时间，最低层用 $T_i\le1$。取 $n(3-\rho-\xi)>3+\rho$，吸收递推再求网格和即得 (5)。

设 $F\subset V\setminus L_d$ 在停止时给定，$|F|\le\nu R^3$，$d\le\nu\le1$。对每个 $0<\theta'<1-\rho/3$ 和充分大固定奇数 $n$ 有
$$
               \mathcal P[Y(F)^n]\lesssim_n d^{-C_*}\nu^{n\theta'},
                                                                    \tag{6}
$$
其中 $C_*$ 不随 $n$ 增加。取 $l=\lfloor c_4 R \nu^{1/3}\rfloor$，$c_4$ 小固定，再令 $c_2$ 充分小，使 $s\ll l$。若 $d^2R$ 足够小，或更一般有固定上界，则可去掉 $F\cap L_d=\varnothing$ 的限制。

按 $F$ 中从停止至 $v$ 的时间独立抽 $n$ 枚标记。若它们彼此及与 $x$ 相隔至少 $l$ 的条件概率不足一半，必有一只半径 $O(l)$ 的盒承载至少 $c_n$ 比例的这段时间，由 (5) 取 $3\theta'<\xi<3-\rho$ 即得所需的矩界。余下只须估计满足分离的部分。以下 $d$ 可以先依 $n$ 取得充分小。固定 $c_2$ 后仍有 $s/l\lesssim d^{2/3}$，故 (2) 的尺度不必随 $n$ 改变。$d$ 远离零时 (5) 已够。

令 $y_1,\ldots,y_n$ 为按时间排序的这些标记的位置，$C_q$ 表余图矩，每个标签乘所在点的剩余半径 $\sqrt q$。以 $d\omega$ 记从 $a$ 读至停止的[前缀传递权](../axis/erase.md#精确的步权)，包含停止条件。由[带标记的余图](../../non-gaussianity/clock/volume.md#有空隙时)，所需分离项乘 $g_R b_R\Gamma_R^n$ 后至多
$$
       C_n\int\sum_{y_1,\ldots,y_n\in F}^{*} C_q(P)\,d\omega,
       \qquad P=2\sum_{i=1}^n(-1)^{i+1}y_i-2x-u+b .                 \tag{7}
$$
星号要求上述分离。这里恰有 $n+1$ 个切口，因为 $x$ 是最后一枚。两枚普通端异号，且 $x$ 两枚腿均为负。这两个特征使得只需移走 $-u$，不必在 $x$ 另要短偶极下界。

设 $I=\{1,3,\ldots,n\},\ k=|I|$，对每个 $i\in I$ 独立取 $z_i$ 在 $W_s(y_i)$ 均匀，$Q=\sum_{i\in I}(y_i-z_i)$。有
$$
                       \operatorname{av}_z C_q(Q)\gtrsim_n g_s^k .
$$
确实每个本地偶极的平均读数至少 $c_1g_s$，跨中心二点至多 $C g_l\lesssim(s/l)g_s$，故[定向偶极的下界](../../large-charge/dipole.md#定向辅助关联的下界)的归纳原样适用。标签振幅可直接乘入每一步不等式。沿差方向从 $-u$ 作一次[开迹交换](../../large-charge/dipole.md#输入和交换)，有
$$
     C_q(P)C_q(Q)
        \le \sum_{\zeta\in\{b\}\cup\{y_i,z_i:i\in I\}}
               C_q(P+u-\zeta)C_q(Q+\zeta-u).
$$
同点按标签保留，输入与输出在每处的标签总数相同。两份输入、输出都对 $z$ 取上述平均。

## 第二份表只接回一条前缀

若 $\zeta=y_i$ 或 $z_i$，令 $j=\mathbf1_{\{\zeta=y_i\}}$。第一因子有 $n+1-j$ 枚二荷和两枚普通腿。至多一枚二荷距其余标签不足 $l/2$，该距离仍至少为 $s/2$。放大到全格用[不同距离的局部荷表](../axis/cell.md#不同距离的局部荷表)，得
$$
                C_q(P+u-\zeta)\lesssim_n g_s D_s D_l^{n-j}.
$$
第二因子有 $j$ 枚正二荷和 $k-j$ 枚正普通腿。按[保留通往活动端的路径](../../non-gaussianity/fourarm/pair.md#右输出的两条弱链)，取连到 $-u$ 的那一路。若它从二荷出发，再保留同处另一路。其余每枚正单腿连到一个辅助负端，费用至多 $C g_s$，正二荷连到两个辅助负端，费用至多 $C g_s D_s$。这是先读保留路，在余图中对要去掉的路逐组用 Ginibre 放大。

保留路涉及的至多两枚标记位置放大到整个 $V$，仍要求分离。其余标记各付 $\nu R^3$，其辅助变量的概率和为一。凡是保留的辅助点，仍用由对应标记位置决定的固定平均，不依赖前缀。故按[截止到任一前缀](../../non-gaussianity/clock/active.md#截止到任一前缀)，$d\omega$ 积回后 $-u$ 变成 $-a$。保留一条路时至多 $C g_s$，两条时至多 $C g_s D_s$。连同去掉的路，第二因子的费用合计至多 $C_n g_s^k D_s^j$，另计标记位置数。

若 $\zeta=b$，第一因子只有 $n+1$ 枚二荷，费用至多 $C_n D_l^{n+1}$。第二因子 $C_q(Q+b-u)$ 中只含普通腿。此时务必区分两种配对。

* 若 $b$ 与 $u$ 直接相配，保留该路，其余付 $C_n g_s^k$。积回前缀得到 $a\to b$ 的普通桥，**已在停止时进入 $V$**。由[小盒命中 (1)](../../non-gaussianity/transport/box.md)其质量至多 $C g_R$。可将 $V$ 用固定多个半径 $c_0R/40$ 的小盒覆盖。这一步适用于 $a=b$，此时若直接取整桥总质量会损失所需的磁二点单位。
* 其余配对中 $u$ 连向一枚 $y_i$，$b$ 连向一枚 $z_j$。这两路一起保留，至多两枚标记位置放大到 $V$，其余路付 $C_n g_s^{k-1}$。积回前缀仍要求 $a$ 连向 $y_i$、$b$ 连向 $z_j$。先抽前一路再在余图放大后一路，合计至多 $C g_R^2$。允许 $i=j$。

两种费用合并为 $C_n g_s^k g_R$。用 $g_s^k$ 消去偶极分母，三种输出在 (7) 中的共同上界除回 $g_R b_R\Gamma_R^n$ 后为
$$
      C_n\nu^{n-2}\frac{g_s}{g_R}
                \left(\frac{D_s}{b_R}\right)^2
                \left(\frac{D_l}{b_R}\right)^{n-1}
          \lesssim_n d^{-16}\nu^{n(1-\rho/3)-2}.
$$
用了 $s/R\gtrsim d^2$、$\rho<3$。因 $\nu\ge d$，得 (6)。

若 $d^2R$ 有界，在分离项中直接丢掉 $v$ 的位置限制并对 $x$ 处时间用 $T_x\le1$，余下 $n$ 枚在停后任意位置。对给定前缀按[最窄层的估计](../axis/cell.md#保留空隙的停后标记)，余图上未归一的时间 $n$ 次矩至多 $C_n\Gamma_R^n\nu^{n(1-\rho/3)-1}$，无需偶极。具体地，分离项另要求距 $u,b$ 至少 $l$，按[局部荷表](../axis/cell.md#不同距离的局部荷表)先付 $(\nu R^3 D_l)^n$ 和至多常数的两个普通端。不分离部分按该文小盒递推，在任意余图对固定半径 $l$ 的盒使用同一估计，求全部 $O((R/l)^3)$ 个盒的和至多再损失 $C\nu^{-1}$，可吸收到 $d^{-1}$ 中。前缀在最后入边割开有 $\int d\omega\lesssim R^3$，因为停点只在 $V$。用 $g_R\gtrsim R^{-2}$、$b_R\gtrsim R^{-\rho}$ 支付分母，合计只需 $C_* = 20$。此处无需 $F$ 的短偶极条件，完成 (6)。

## 从坏点比例取得任意小集

实际可将 (4) 改进到
$$
                         \mathcal P[|L_d|/R^3]\lesssim d .           \tag{8}
$$
对 (3) 右侧各项直接求和。例如 $G(y,a)\lesssim g_R$，对任意固定的位移 $w-y$，按[一访上界 (1)](../../embedding/association/residence-power.md#结论)，
$$
 \sum_{y\in V} H_{bw}(x)
       \lesssim g_R b_R\!\!
           \sum_{|w-x|\le C R}\left(\frac R{1+|w-x|}\right)^\rho
       \lesssim g_R b_R R^3 .
$$
其余三项相同。仍用 $g_R/g_s\lesssim d$，得 (8)。

任取 $0<\theta<\theta'<1-\rho/3$，选足够大的奇数 $n$ 使 $\theta'-C_*/n>\theta$。若在停止时选择 $F\subset V\setminus L_d$ 且 $\mathcal P[|F|/R^3]\lesssim d$，按 $|F|/R^3\le d$ 及 $2^{j-1}d<|F|/R^3\le2^j d$ 分档。各档概率质量至多 $C2^{-j}$，超过一的体积比例可用 (5) 直接处理。由 (6) 与 Hölder，
$$
              \mathcal P Y(F)
                    \lesssim_n d^{\theta'-C_*/n}
                  \sum_{j\ge0}2^{-j(1-1/n-\theta')}
                    \lesssim d^\theta .
$$
在 $d\asymp K/R$ 的末层可不要求 $F\cap L_d=\varnothing$。

从 $d_0=\max(K/R,\mathcal P[|E|/R^3])$ 开始，每次减半至末层。在每层取余集内不属于 $L_d$ 的点，末层取全部余集。第二层起，余集包含于 $L_{2d}$，由 (8) 符合分档要求。几何求和给 (1)。若 $d_0$ 不小，直接用 (5)。再以 $E=L_d$ 代入 (1)，由 (8) 得 (2)。因 $\rho$ 可任取于 $(3-\alpha,3)$，两式中均可用任意 $0<\theta<\alpha/3$。
