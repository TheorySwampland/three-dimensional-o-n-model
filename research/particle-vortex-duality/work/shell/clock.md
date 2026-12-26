# 一根空轴足够的带场整路重采样

**有限图推导，待复核。** 考虑铁磁 XY 图的正纵场。把[带场随机分区](../../../phase-diagram/work/contraction/background.md)和[沿实际路径打钟](../../../phase-diagram/work/contraction/clock.md)用于两分量。原分区证明在场方向以外取两根空轴，这里用[指定横向两腿的有号检验](../../../ising-to-o-n/work/xy-cft/arm/pairing.md#一次有号的横场检验)代替这一步。只给分区和整路耦合，原来关于一块二维剩余振幅的结论没有在 XY 中引入额外分量。

## 记号和结论

有限无自环图，$s_i=(X_i,Y_i)=\sqrt{q_i}(\cos\theta_i,\sin\theta_i)$，$0\le q_i\le1$，作用为 $\sum J_{ij}s_i\cdot s_j+\sum b_i X_i$，$J,b\ge0$。写 $Q=(q,J)$，$K_Q(i,j)=\langle Y_iY_j\rangle_{Q,b}$。按[实色路径](../../../ising-to-o-n/work/xy-cft/arm/vacuum.md#记号与抽路)将全部场腿、普通边副本配对。用 $\gamma$ 遍历实际两场腿间的路径，记其端点为 $x_\gamma,y_\gamma$。可先给各场腿保留来源。任意非负 $g,h$ 和 $f=g-h$，存在随机图 $Q_*\le Q_0$、分区 $D,D^c$ 及整路耦合，使

* 末图跨区边的有效耦合为零。$K_*(i,f)$ 在 $D$ 上非负，在 $D^c$ 上非正。纵场系数 $b$ 不随过程改变。
* $\mathbb E K_*(f,f)\ge K_0(f,f)$。任意个规定端点和配对的带场实色桥的共同测度，在末图求平均后逐事件不超过初图测度。
* 末图给定图参数与分区后仍按该图真实配对律抽样，其场腿路径和闭圈是初图中实际那些路径和闭圈的子集，保留完整步列和停留时间。

从而对于每个顶点表 $\phi$ 及 $1\le p\le3$，
$$
 \boxed{\quad
    \mathbb E\inf_v\sum_\gamma
       \max_{x=x_\gamma,y_\gamma}\max_{i\in\gamma}|\phi_x-v_i|^p
       \le C_p\,\mathbb E\sum_\gamma
                      |\phi_{x_\gamma}-\phi_{y_\gamma}|^p .
        \quad}                                                         \tag{1}
$$
这里一张 $v$ 同时用于全部路径，可依赖路径图。$p=2$ 时右端去掉 $C_2$ 恰为边界场按速度 $\phi$ 旋转的真实角曲率。

## 单根空轴的生成元

采用[绝对时间](../../../phase-diagram/work/contraction/partition.md#连续降边和整条桥的跳跃)。点 $i$ 上有 $n$ 对半边时，给 $n$ 次访问及未用部分分配总时间 $q_i$，比例为 $\operatorname{Dirichlet}(1,\ldots,1,1)$。一份普通横向桥 $\mu_{ab}$ 取实色规范，质量 $K_Q(a,b)$。两份同时指定的桥以 $W(ab\mid cd)$ 表示总质量，含两路共同使用余图的限制。各端允许按表线性求和。

选非负 $\psi$ 支在一点或一条正边的两端。连续将边强按 $\dot J_{ij}=-2\psi_i\psi_j$ 降低，且按下列强度跳跃，每次扣去所列整组在各点的实际时间。

* 一条普通桥，强度 $2d\mu_{\psi\psi}$。
* 两条分别到纵场的指定桥，强度 $d\Pi_{\psi b\mid\psi b}$，其中 $\Pi$ 用同一实色规范，质量 $W(\psi b\mid\psi b)$。

总跳率是 $\langle |s_\psi|^2\rangle_{Q,b}$。因为 $\langle X_\psi^2\rangle$ 里两枚外腿直接互配给 $K_Q(\psi,\psi)$，分别接场给 $W(\psi b\mid\psi b)$。因此对于其他已指定的桥组，若其第 $i$ 点总停留为 $T_i$、沿边 $ij$ 的步数为 $n_{ij}$，则当前密度的生成元恰为原密度乘
$$
               -\sum_i\psi_i^2 T_i
                 -2\sum_{i<j}\psi_i\psi_j n_{ij}/J_{ij}.                \tag{2}
$$
理由是交换先取跳桥还是指定桥的次序。跳部中的配分增益为余图总跳率减原图总跳率，正好抵消连续降边在配分比上的项，只余所用时间和步数。此步与[带场桥组](../../../phase-diagram/work/contraction/background.md#两种跳跃)相同，复横核的每桥因子二已在上面换算。

特别对单桥和任意实表 $f$，
$$
       \boxed{\quad
         \mathcal L_\psi K_Q(f,f)
               =-2W(\psi f\mid\psi f)
               \ge -2K_Q(\psi,f)^2 .
       \quad}                                                          \tag{3}
$$
为核对等号，记 $P=W(\psi\psi\mid ff)$，$B=W(\psi f\mid\psi f)$，$C$ 为 $f,f$ 直接互配、两枚 $\psi$ 另接两枚场腿的实色权。连续项的负协方差和跳率负项合起来是 $-\langle |s_\psi|^2Y_f^2\rangle=-(2P+2B+C)$，跳跃的余图增项为 $2P+C$。得到等号。不等号正是[有号检验 (1)](../../../ising-to-o-n/work/xy-cft/arm/pairing.md#一次有号的横场检验)取两个非负端同为 $\psi$，不要求全部横向四阶累积量具有固定符号。

## 耦合与分区

(2) 可按原图实际路径逐条实现。每步在边 $ij$ 的钟率为 $2\psi_i\psi_j/J_{ij}$，每点每单位时间的钟率为 $\psi_i^2$。打中普通步或访问，抽去命中的整条闭圈或场腿路径。打中未用部分，扣掉该处未用量乘独立 $[0,1]$ 均匀数。给定已揭开的过程，未揭开的图仍为当前参数下的真实配对律。确实无跳时各步的生存权给新旧边强之比，时间钟的生存权只看总 $q$。切开命中的步或停留时，圈给一条普通桥，两场腿路径给两条到场的桥，未用部分补上零步桥。[切开系数表](../../../phase-diagram/work/contraction/clock.md#闭圈和场腿开路的条件律)在 $N=2$ 仍逐项适用，圈有二色，场腿路径只有纵色，未出现两根空轴的需求。

在有限次这种演化可达的律的弱闭包上，最大化
$$
              \mathbb E\left[K_Q(f,f)-\epsilon\sum_i q_i\right] .
$$
若有效点的响应 $K_Q(i,f)$ 为零，或正边两端响应异号，就能选非负 $\psi$ 使 $K_Q(\psi,f)=0$ 且总扣量率严格正。由 (3) 有局部严格改进，矛盾。具体可先在一个邻域用固定 $\psi$ 和固定短时间，只在该邻域内按连续概率启用，以避免对极值律依赖的集合边界。有限图上的连续性、取弱极限时保留整条路径的子集耦合，见[有限步的紧闭包](../../../phase-diagram/work/contraction/partition.md#取极值时只用有限步的闭包)和[沿实际路径打钟](../../../phase-diagram/work/contraction/clock.md#闭圈和场腿开路的条件律)。在正场情形只多出有限强度场腿的指数级数，可按总边数及场腿数截断。取响应正负分区并令 $\epsilon\downarrow0$，保留分区变量一起取极限。举证中每个比较均是有限图上的陈述。

## 路径费用

取非负表 $u,w$，令 $g_i=b_i u_i,\ h_i=b_i w_i$。在实际场腿路径上置 $A_\gamma=u_xu_y,\ B_\gamma=w_xw_y,\ C_\gamma=u_xw_y+u_yw_x$。三者的总和均值分别为 $K_0(g,g)/2,K_0(h,h)/2,K_0(g,h)$。由分区的有号型比较和整路包含，删除的 $A+B$ 费用均值至多为删除的 $C$ 费用均值。保留下来的路径都在各自一侧。由末图响应符号，$D^c$ 上留下的 $A$ 均值至多为同侧保留 $C$ 均值的一半，$D$ 上的 $B$ 同理。因此
$$
       \mathbb E\sum_\gamma\left[
          A_\gamma\mathbf1_{\{\gamma\not\subset D\}}+
          B_\gamma\mathbf1_{\{\gamma\not\subset D^c\}}\right]
                    \le\mathbb E\sum_\gamma C_\gamma .                  \tag{4}
$$
两类取不交零一表时，若按是否共访一个顶点连接两类纯路径，所得二分图的最小顶点覆盖数均值至多为混合路径条数均值。再取 $u=(\phi-t)_+^a,\ w=(t-\phi)_+^a,\ 0\le a\le1$，对每张图在有限个分区上选 (4) 左端和的最小者，按[逐层积分](../../../phase-diagram/work/contraction/clock.md#积成一张实表)得 (1)，$p=1+2a$。允许同点多枚端子，只需在 $\phi,u,w$ 中保留场腿的来源，$g,h$ 在同点相加。特别二值的混合路径条数均值就是 $T(g,h)$。
