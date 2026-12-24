# 同点一访比匹配时的单远臂前缀换窗

**研究推导，待复核。** 取[普通桥与外侧真点](shield.md#尺度与前缀)的三维最近邻铁磁单位球面，$N=3,4$，偶周期磁化率端点 $\beta_*$，W，先送热力学极限。仍用该页的 $r\ll s\ll R$、$t\asymp s/(1+\log(R/r))^4\ge r$、$p,U,W$ 及普通前缀律 $\lambda$。$r,t,s$ 是可积二荷牛顿纪录，$R$ 只需宽二荷纪录。还假设
$$
         \frac{s g_s}{r g_r}\longrightarrow1,\qquad
         \frac{c_t}{c_s}\longrightarrow1,\qquad
         \frac{c_R}{c_s}\longrightarrow\theta\in[0,1] .
$$
前两项包含所引页的振幅要求，因为[逐点比较](../../continuity/prediction.md#逐点的尺度比较)给 $s g_s\lesssim t g_t\lesssim r g_r$。取 $U$ 的母窗径向，支在包围停止盒 $D$ 的球外。$p=[p_0]_r$ 的母窗为光滑概率密度，紧支于 $D$。令 $\lambda_W$ 为普通桥 $p\to W$ 读到首次实际出 $rD$ 的概率律，不读远终点。前缀包括真实格步及实际停留时间。本文没有要求
$R g_R/(s g_s)$ 有正下界，也不要求 $c_s$ 有正下界。

## 结论

对所有前缀事件 $H$ 一致有
$$
       \boxed{\qquad
          \lambda_W(H)\ \ge\ \lambda(H)
               -\sqrt{(1-\theta)\lambda(H)}-o(1).
            \qquad}                                                 \tag{1}
$$
特别是 $c_R/c_s\to1$ 时，
$$
              \boxed{\quad
                   \|\lambda_W-\lambda\|_{\rm TV}\to0 .
                       \quad}                                      \tag{2}
$$
这也适用于任一更早的停止。因此在 (2) 条件下，距内端固定倍 $r$ 的实际停止前缀在位置除以 $r$、时间除以 $r^3 b_r$ 后，和[普通桥的一致路径](../unmarked/path.md#一致曲线与次序)给出的布朗停止曲线有同一极限。用 $G*U$ 在停止球内为常数，普通桥的这份停止曲线就是从 $p_0$ 出发的布朗运动首次出 $D$ 的曲线，生成元 $\Delta/(4\pi\alpha)$，$\alpha=1/\sqrt2$。盒壁的外锥使停止映射几乎处处连续。此处没有读取首次出盒以后的全部往返。

以下取 $W$ 位于第一坐标严格正的半空间内。任意一个固定光滑远环带窗可用光滑单位分解成有限个带号坐标半空间中的窗，再用非负混合。新的 $U$ 和 $\lambda$ 不随所取方向改变。对 (1) 中每个 $H$，混合的权是相应的普通二点质量。

## 普通端的两项

取[外侧比较](shield.md)中的 $s$ 级磁窗 $F=[f]_s$。真点 $i$ 满足 $x=i/s$ 在 $x_1>4$ 的固定紧区内。记 $\beta=\sqrt{g_s/g_r}\sim\sqrt{r/s}$，$l=V_q(u,U)$，其中 $u$ 是前缀的活动点，$q$ 是当前平方半径。写
$$
   a_i=\frac{V_q(u,i)}{\beta l\sqrt{g_s}},\qquad
   Z_i(J)=\frac{B_i^q(u,J)}{\beta l b_s},\qquad
   v_i(J)=\frac{V_q(i,J)}{\sqrt{g_s}} .
$$
对上述真点一致，在 $\lambda$ 的一次范数中
$$
         a_i=G(x)+o(1),\qquad
         Z_i(F)=\alpha G(x)p_f(x)+o(1).
                                                                    \tag{3}
$$
此处及下文 $p_f=G*f$。

第一式说明一次通量的用法。任取 $|H|\le1$ 的前缀读数，
$m(y)=\langle U_H^X X_y\rangle$ 给出 $\mu_{p,y}(H)$，见[局部带荷读数](../reconnect/prefix.md#前缀是一枚局部带荷读数)。$X$ 是带 $\sqrt2$ 的实色。$U_H^X$ 在包围停止盒、距原点固定倍 $r$ 的六面有常数反射范数。按[近反射到远反射](../../continuity/prediction.md#结论)及跨带差分，沿进一步子列，
$$
        \frac{m(\lfloor r x\rfloor)}{\sqrt{g_r}}\to u_0(x),\qquad
        \frac{\sqrt{g_r}}{g_s}\,m(\lfloor s x\rfloor)\to c\,G(x).
$$
第一式在停止盒外，第二式在穿孔空间，均可在紧区一致取限。两式都是调和极限，因为每个相应尺度的磁 Laplace 窗在有正间隙的面的反射范数趋零，第二式中 $U_H^X$ 的反射范数为 $O(\sqrt{r/s})=O(\beta)$。两函数在各自球外均为 $O(1/|x|)$，可直接用 $|m(y)|\le V(p,y)$，第二式在穿孔全空间受 $G$ 控制。

设 $u_0$ 在球外的球面平均为 $c_0/|x|$。由 $V(p,U)=1$ 及 $U$ 径向，$c_0=\lim\int H\,d\lambda$。按[横向零动量的正矩阵](../reconnect/prefix.md#利用通量的正矩阵)应用于 $U_H^X$ 的法向偶部和 $X_0$，在 $K r$ 及 $s$ 取差，$K$ 固定充分大。第一对角在 $K r$ 至多 $C r$，因为所需的六面近反射范数为 $O(1)$。第二对角的差为 $o(rg_r)$，两值分别为 $(2\pi+o(1))r g_r$、$(2\pi+o(1))s g_s$。交叉项的差因此为 $o(r\sqrt{g_r})$。两处交叉项除以 $r\sqrt{g_r}$ 分别趋于 $2\pi c_0,2\pi c$，用[横向差分 (6)](../arrival/flux.md#横向零动量的差分)的积分计算。具体可将 $u_0$ 在大球内光滑延拓，再写成紧支源的牛顿势，源总量恰为 $c_0$。两张面都在源的同侧，内外两面之差对每个源点的横面积分只取源总量。横尾由该页的偶部二阶差及六面反射界控制。因此 $c=c_0$。由 $\int H a_i\,d\lambda=m(i)\sqrt{g_r}/g_s$，任意 $H$ 的上确界给第一式。

对第二式取两个正交实色 $X,Y$，均带 $\sqrt2$。有
$$
     \int H Z_i(F)\,d\lambda
               =\frac{\langle U_H^X Y_F X_iY_i\rangle}{\beta b_s}.
$$
在 $F$ 和 $i$ 之间取有正比例 $s$ 间隙的坐标面，左侧 $U_H^X Y_F$ 的反射范数至多 $C\beta$。事实上拼回两份前缀并去掉筛选后，$p$ 必须接到镜像 $p$，$F$ 接到镜像 $F$，由两块 FKG，反射平方至多 $V(p,p^\vartheta)V(F,F^\vartheta)\lesssim\beta^2$。

右侧的 $X_iY_i/b_s$ 在反射范数中可以换为 $\alpha X_{\eta_{\epsilon,x}}Y_{\eta_{\epsilon,x}}$，其中 $\eta_{\epsilon,x}$ 是在 $s$ 级的光滑近似单位。先取格距再送 $\epsilon\downarrow0$。如[真点谐波的二阶逼近](../paint/star.md#头两阶与任意阶的界)，这里按 $b_s$ 直接定标。真点与镜点的内积由 $K=G^2$，混合内积由[磁链 (2)](../tensor/apply.md#结论)，两边都平滑时由 W 给出，三者均趋于 $\alpha^2 G(x-x^\vartheta)^2$。因此无需除以 $c_s$ 的极限。换完先读 $p\to\eta_{\epsilon,x}$，余图上 $V_{q_*}(F,\eta_{\epsilon,x})$ 在其概率下趋于 $G(F,\eta_{\epsilon,x})$，由[一根弱腿的末图 (3)](../arrival/linear.md#结论)，把 $p$ 当任意弱腿，其质量为 $O_\epsilon(\beta)$。再对平滑端使用第一式即证 (3)。

## 一访的半负性

以 $B_i^q/b_s$ 为型，记
$$
       C_i=B_i^q(F,F)/b_s,\qquad
       E_i=B_i^q(W,F)/b_s,\qquad D_i=B_i^q(W,W)/b_s .
$$
以下在 $\lambda$ 和体积计数 $s^{-3}\sum_i$ 的乘积上使用误差。由[外侧比较 (1)–(2)](shield.md#结论)有
$$
 \begin{aligned}
      &v_i(F)\to p_f(x),\qquad v_i(W)\to1,\qquad
                     C_i\to\alpha p_f(x)^2,\\
      &\mathbb E_\lambda E_i=\alpha p_f(x)+o(1),\qquad
         \mathbb E_\lambda D_i=\alpha\theta+o(1),\qquad
                 E_i\text{ 一致可积}.
 \end{aligned}                                                       \tag{4}
$$
第一行只需依测度收敛。对 $C_i$，先按所引页 (4) 换成末图条件均值。测试任意前缀 $H$ 以后，用 $U_H^X X_U$ 减去均值，在有 $s$ 级间隙的面上其反射范数为 $O(\sqrt{r/s})$，另一侧 $z_i^2\bar z_F^2/b_s$ 的反射范数有界，故末图条件均值趋于原图真值。第二行的原图 $E_i$ 由[单远端 (1)](brown.md#结论)的一访，先对 $i$ 光滑平均再整表平移回真点，见[平移平均](../saturation/dust/metric.md#把平均的单弱腿结论传回一个确定位置)。$D_i$ 用该页 (1) 在外尺度上的磁链，允许更换固定光滑窗。

在 $v_i(F)>0$ 时令 $a=v_i(W)/v_i(F)$，$L=W-a F$，于是 $V_q(i,L)=0$。令
$$
              D'_i=-B_i^q(L,L)/b_s=2aE_i-a^2 C_i-D_i\ge0 .
$$
由[一访矩阵 (1)](../traceaxis/active.md#一访的矩阵)，在 $\ker V_q(i,\cdot)$ 上用 $-B_i^q$ 的 Cauchy，取 $L$ 和 $u/(\beta l)-a_iF/v_i(F)$，舍去非负的 $B_i^q(u,u)$，得到
$$
 \left|Z_i(W)-a Z_i(F)
             -\frac{a_i}{v_i(F)}(E_i-a C_i)\right|
 \le
 \sqrt{D'_i\left(2\frac{a_i}{v_i(F)}Z_i(F)
                    -\frac{a_i^2}{v_i(F)^2}C_i\right)} .            \tag{5}
$$

## 停在磁二点首次偏离的位置

要在 (5) 中把 $D'_i$ 的平均上界取得足够小，需要 $D_i$ 在坏集上的积分趋零。先说明 $D_i$ 在 $\lambda$ 与体积计数的乘积下也一致可积。

从零时起到出盒的前缀中，令 $\sigma$ 为任意停止规则，可在一次停留内停止，记当前平方半径为 $q_\sigma$。对
$$
      P(q)=v_i(W),\quad v_i(F),\quad E_i,\quad D_i
$$
中任一个，都有
$$
  \int\left|P(q_\sigma)
       -\mathbb E[P(q_*)\mid\mathcal H_\sigma]\right|\,d\lambda
                                          =o(1).                   \tag{6}
$$
误差对 $\sigma,i$ 一致。确实[反色 FKG 的比较 (3)–(4)](shield.md#先把当前读数换到末图)只用两种染色的条件期望和不带前缀筛选的原图上界。停留内已用的部分可先按实际时间拆开，未用的时间仍从同一活动点开始，条件剩余两块的密度仍是[两种染色 (4)](../traceaxis/color.md#有终点后验的前缀)。对 $v_i(F)$ 用 (4) 中的磁腿论证，把 $W$ 换成 $F$。可先在有限周期图用有限时间网格，加上到达步及出盒时刻，再用单点扣量和图矩的连续性放开网格。在固定盒内未出界的历史可先截断步数，尾由已耗时间的单纯形体积控制。对任一固定半径组，盒内改动耦合的局部配分比及固定测试矩在 $q\in[0,1]^{rD}$ 上有一致的热力学极限，由有限支撑上的连续性和紧性。故上述取上确界也可先在充分大的周期图完成。

对两种磁二点，末图读数在**出盒时**的条件均值按 (6) 及 (4) 趋于对应常数，使用一次范数。对 $v_i(F)$ 也可直接以 (6) 和原图反射分离得出，与 (4) 的 $C_i$ 同理。由条件期望收缩，较早停止的条件均值也按同一误差收敛。因此对每枚 $i$，停在 $v_i(W),v_i(F)$ 之中任一个首次离开各自目标值的 $[1/2,2]$ 倍区间，未离开则停于出盒。记真正触到边缘的事件为 $J_i$，有 $\sup_i\lambda(J_i)\to0$。开始时两项均在区间内部。在实际时间下，$q$ 在停留中连续，走步时不扣量，故该停止点满足
$$
                      v_i(W)/v_i(F)\le 4/p_f(x).
$$
在每张图上将 $W-a F$ 代入半负性，得 $D_i\le 2a E_i$。这在刚才的停止图上给出 $D_i\le C E_i$，也适用于出盒时未触边缘的情形。对 $J_i$ 应用 (6) 两次，在此停止和出盒停止各用一次，因 $J_i$ 已是前一时刻的资料，有
$$
        \int_{J_i} D_i(q)\,d\lambda
                       \le C\int_{J_i} E_i(q)\,d\lambda+o(1).
$$
这里 $q$ 已回到出盒时的取值。对余下样本直接用出盒时的上界。由 (4) 中的混合二荷一致可积即得所需结论。允许每枚点各有自己的首次偏离时刻，因为转换回共同的出盒前缀后才用[体积一致可积 (2)](shield.md#结论)。

## 先在固定窗上取一次时间

给任意非负光滑测试 $v$，紧支在 $x_1>4$。记 $[A]_v=s^{-3}\sum_i v(i/s)\mathbb E_\lambda A_i$。下文 $H$ 是前缀事件，也指其示性函数。在乘积测度下取好集，使 (3) 及 (4) 第一行在其上以趋零的确定误差成立，补集测度趋零。由 $D_i,E_i$ 的一致可积，
$$
        [\mathbf1_{\rm 好}D']_v
             =\alpha(1-\theta)\int v+o(1).
$$
确实好集上 $a\to1/p_f(x)$ 一致，代入 $2aE_i-a^2 C_i-D_i$ 并用 (4)。对 (5) 在好集上保留下界。左侧所比较的
$a Z_i(F)+a_i(E_i-a C_i)/v_i(F)$ 与 $G(x)E_i/p_f(x)$ 的差在一次范数中趋零，右边根号内 $D'_i$ 所乘的因子为 $\alpha G(x)^2+o(1)$。以 $vG$ 为权用 Cauchy，舍去坏集上非负的 $Z_i(W)$。得
$$
 \boxed{\quad
     [H Z(W)]_v
         \ge [H E]_{vG/p_f}
              -\alpha\sqrt{(1-\theta)\lambda(H)}\int vG-o(1).
       \quad}                                                       \tag{7}
$$
具体地，第一项在坏集的损失由 $E_i$ 的一致可积支付。根号项至多为
$$
        \sqrt{\alpha}\sqrt{[\mathbf1_{\rm 好}D']_{vG}\,[H]_{vG}}
                          +o(1).
$$
此处要保留 (5) 大括号内的第二项才能得到系数一。所有误差对 $H$ 一致。

## 用远壳平均消去两张表上的时间

取非负光滑紧支 $\psi$，支在 $1<x_1<2$，$\alpha\int\psi G=1$。设
$$
             d_j=4^{j+1},\qquad
            v^{(k)}(x)=k^{-1}\sum_{j=1}^k d_j^{-2}\psi(x/d_j).
$$
先对每个固定 $k$ 取格距极限，再送 $k\to\infty$。以 $\simeq$ 表这种次序下的误差消失。以下 $L_s(v)$ 读实际时间在 $v(i/s)$ 下的和，除以 $s^3 b_s$。由于全部标记均在出盒以后，
$$
           [H Z(W)]_{v^{(k)}}=
                  \frac1\beta\int H L_s(v^{(k)})\,d\mu_{pW}
                         \simeq \lambda_W(H).                       \tag{8}
$$
这里 $V(p,W)\sim\beta$。第二步用[单远端布朗占用](brown.md#结论)和[远壳的布朗均值与二矩](boost.md#取壳数极限时的指数)。在 $s$ 级，$p$ 的支撑缩到原点。可以先将终点平移到原点，再用小的固定光滑概率窗平均，最后缩回原点。平移 $o(s)$ 时，固定光滑时间窗的差由 $o(1)$ 乘放大窗上控，$W$ 的差同样。真点终止的固定阶时间上界可将其在 $s$ 球内平移，扩大外窗及时间窗后平均终点，用[弱腿时间矩](../twoplane/weak.md#结论)，见[两尺度的终点平移](nested.md#两尺度的零占时事件)。故远壳时间在此概率下趋于一，误差按一次绝对矩计，不需平移 $H$。

另一侧，对 $v=v^{(k)}$ 用[当前图到末图 (4)](shield.md#先把当前读数换到末图)，
$$
       [H E]_v=
           \int H\,d\mu_{pU}\int L_s(v)\,d\mu^{q_*}_{WF}+o(1).
$$
先固定 $k$。把两条桥的读取次序交换，在 $W\to F$ 走完的平方半径 $\widetilde q$ 上读 $p\to U$。有
$$
        \int V_{\widetilde q}(p,U)^2\,d\mu_{WF}\lesssim 1 .
$$
确实将第一条桥给平面外的块，按给定振幅的条件 Jensen，用平面内的 $p,U$ 普通二点的平方作上界。该平方随平面振幅递增，第一条桥的条件质量递减。由 FKG 及原图普通磁四点界即得。因而在共同测度下将 $L_s(v)$ 换成一的代价，至多为常数乘它在 $\mu_{WF}$ 下相对一的二阶范数，同样趋零。再回到先读 $p\to U$ 的次序，按[普通桥以后的磁响应 (5)](shield.md#两种尺度的普通磁窗)可将 $V_{q_*}(W,F)$ 换成 $V(W,F)\to1$。从而
$$
                          [H E]_{v^{(k)}}\simeq\lambda(H).
$$
由 $p_f(x)/G(x)=1+O(1/|x|)$ 和 (4) 的均值，在权中再乘 $G/p_f$ 至多增加 $O(1/k)$ 的上极限误差。代回 (7) 与 (8) 就得到 (1)。
