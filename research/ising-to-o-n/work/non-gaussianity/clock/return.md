# 快离必使定标时间读到原格点上的迟返

沿用[起点换窗](exit.md)的模型、半径、窗和出盒时刻。令 $\gamma^-$ 为到该时刻为止所有走过的点，包括没有被定标时间看见的部分。取 $\xi>0$，定义
$$
       V_\xi=\frac1{R^3b_R}
          \sum_{x/R\in D,\ \operatorname{dist}_\infty(x,\gamma^-)
                                         \le\xi R} T_x^{\rm after} .
$$
在该文取定的每个充分小的固定 $\delta$ 上，有
$$
 \boxed{\qquad
     \limsup_R\Pi_{f^\delta,g}
           \{T_D^-\le\epsilon m,\ V_\xi\le\epsilon m\}
               \le C\epsilon+\frac{C}{\epsilon\sqrt L}
                  \qquad (0<\epsilon<1).
       \qquad}                                                      \tag{1}
$$
常数不依赖 $\delta,\xi,\epsilon$。特别在 $\xi\downarrow0$ 后仍有同样的上界。若能控制带时间标记的一条腿的迟返，使每个固定 $\delta$ 都有
$$
                    \lim_{\xi\downarrow0}\limsup_R
                          \int V_\xi\,d\Pi_{f^\delta,g}=0,            \tag{2}
$$
就能使起点快离的质量随 $\delta\downarrow0$ 趋零。这里的上极限仍先取有限自由盒穷竭。在 W 无纯接触的普通上纪录，[停时体积 (2)](volume.md#结论)已给出这一点。第一项用的是近端至远端的未归一桥，(2) 不含任何随格距消失的因子。

## 未削弱的微小邻域

证明对某个与 $\delta,\xi$ 无关的 $c>0$，固定以上两个尺度以后
$$
 \limsup_R\Pi_{f^\delta,g}\Big\{\exists x/R\in D:
         \operatorname{dist}_\infty(x,\gamma^-)>\xi R,\
                                   A_x(k)<c\Big\}=0 .                \tag{3}
$$
这是[未走到的终点小盒](../speed/residence.md#未走到的终点小盒)中窗口二访的用法。这里保留近端的 $L=G(\delta)$，并容许比 $\delta$ 小得多的距离 $\xi$ 处没有记录性质。关键是只要 $x$ 周围存在一个固定比例的未改盒，就可在里面选一个更小的好半径。以下给出细节。

取 $s$ 满足[小倍率条件 (1)](exit.md#小窗及结论)，小到 $s<\min(\xi,\delta)/100$。可任意再减小。固定小常数 $\eta>0$ 并记
$$
       B_x=x+Q_{\lfloor\eta sR\rfloor},\qquad
       W=R^3 g_R\int_{[-\eta s,\eta s]^3}G(y)\,dy .
$$
有
$$
   \sum_{z\in B_x}F_{xz}\ge c_1 W,\qquad
   \sup_{z\in B_x}\sum_{v\in B_x}F_{zv}\le C_1 W .                   \tag{4}
$$
确实若 $x$ 如 (3) 且离前缀够远，$x+Q_{\lfloor sR\rfloor}$ 未削弱，故下界可只留此盒。由[普通链避面 (4)](../../embedding/association/probe-mirror.md#披露后的精确读数)的同一披露及[六面界](../mirror/window.md#穿过窗口与绕开窗口)，原点积减成这个盒的自由点积，每个 $z\in B_x$ 至多损失 $C g_R G(s)$。各反射距离与 $sR$ 可比，因选定的 $s$ 合格，常数与 $s$ 无关。与此相对，$G(\sqrt3\eta s)\ge G(s)/(\sqrt3\eta)$，由 Yukawa 表示。取 $\eta$ 足够小，逐行总损失至多为 $W/4$。全格行和由积分收敛给出，放大两倍只付常数，由轴向单调即可。以上先选 $s,\eta$，再取 $R$ 及自由盒足够大。

写 $A_z=F_{zk}/\sqrt{g_R}$。由 $k$ 的支撑和 [Yukawa 比较](exit.md#小窗及结论)，在全部这些小盒上 $A_z\le C_2$，而其未削弱版本至少 $2c_2>0$。对固定 $\delta,\xi$，以概率趋一，**所有**合格的 $x$ 同时有
$$
                       \sum_{z\in B_x} F_{xz} A_z\ge c_3 W .         \tag{5}
$$
为证此式，可先删去距 $x$ 不超过 $a R$ 的格点。固定一个可依赖 $s,\eta$ 的 $a>0$ 足够小，所删原行和由 $G$ 局部可积性至多付 $c_1 W/4$。其它位置 $F_{xz}\le C_a g_R$。让 $A_z$ 恢复成未削弱版本，误差统一受 $C_a g_R$ 乘近端大盒里全部 $A_z$ 的损失之和控制。由[外加探针损失](exit.md#例外点数)，该总和为 $o(R^3)$，依概率成立。这对每个固定 $s$ 足够。用 (4) 即得 (5)，$c_3$ 不依赖 $a,s$。

对每个终点 $b$ 用[窗口二访 (3)](../../switch/window.md)，核为当前图点积，内部权取 $\mathbf1_{B_x}$，乘回外端半径。小盒上 $p_z=1$。对 $b$ 用 $k_b$ 求和并用 Cauchy–Schwarz，得
$$
         \Big(\sum_{z\in B_x} F_{xz} A_z\Big)^2
             \le4 A_x\sum_{z,v\in B_x}F_{xz}F_{zv}A_v
             \le C A_x W^2 .
$$
用 (5) 得 (3)。

## 从削弱到迟返

由 (3)，除去质量趋零的样本，[换窗 (3)](exit.md#小窗及结论)中的 $\widehat T_{U_\sigma(c)}^+\le V_\xi$。于是 (1) 成立。这里用 $D$ 与盒外相隔固定距离，因此对 $V_\xi$ 中任一抽中的时间，反向往起点走，在与本位置相距 $o(R)$ 的两次经过之间至少有一次宏观远离。

[两段占据的条件独立性](../branch/palm.md)已经处理到以时间抽样的点，所需 (2) 却还包含原来的最近邻步列。即使先前在小邻域内的**定标时间为零**，那里也可能有过经过。因而单凭极限占据的奇异性或时间条件分布的唯一性，尚不能删去 $V_\xi$。
