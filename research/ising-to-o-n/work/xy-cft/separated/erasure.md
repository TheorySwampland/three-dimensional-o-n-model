# 双副本的时间衰减与背景电荷的随机构造

**有限图推导，待复核。** 取有限连通铁磁 XY 图，所有实际边强度 $J_e>0$。$Z_p(Q)$ 表示把边强改为 $p_i p_j J_{ij}$ 后、插入整数荷 $Q$ 的未归一配分，$0<p_i\le1$。给任意中性整数背景 $P$，置
$$
       R_A=R_A(p,P)=\frac{Z_p(P+A)}{Z_p(P)},\qquad
       K_{ab}=p_a p_b R_{a-b}.
$$
$a,b$ 既表示顶点又可表示单位荷。$K$ 是有向核，未假定对称。取[带背景双副本](../../switch/background.md)的物理荷 $P+a-b,-P$，两份总权除以 $Z_p(P)^2$，端点另乘 $p_ap_b$。合并箭头后在和方向 $\alpha$ 配对，差方向 $\eta$ 也记录在边上。唯一开迹 $\gamma:a\to b$ 的正测度记为 $\mu_{ab}^{p,P}$，总质量 $K_{ab}$。即使 $a=b$ 也有两枚端头，允许从它们直接相配得到零步的根闭迹。

逐点在全部 $\alpha$ 配对以及一个空位间分配参数全一的 Dirichlet 份额，再乘 $p_i^2$。开迹在位置 $i$ 用掉的配对份额之和记作 $T_i$，外腿参与的配对也计入。以下给出[普通桥删圈](../../non-gaussianity/interior/damping.md)的两份流版本。除各点半径外还要跟踪整张背景荷。

## 删圈与改变初始荷

给定速率 $v_i\ge0$。在现态 $(p,P)$，以强度 $v_i\, d\mu_{ii}^{p,P}(\sigma)$ 从 $i$ 开一条根闭迹。记 $D_\eta(\sigma)$ 为其内部边的 $\eta$ 散度，所有分量均为偶数。执行跳跃
$$
    p_j^2\longmapsto p_j^2-T_j(\sigma),\qquad
                P\longmapsto P-\tfrac12 D_\eta(\sigma) .
                                                                    \tag{1}
$$
总速率为 $\sum_i v_i p_i^2$，每跳后半径仍严格正，故有限时刻前只有有限跳。写 $E$ 为过程从给定初态的期望，下标 $t$ 表示在时刻 $t$ 的状态读取，$R_A(0)$ 等表示初值。

有下列两个恒等式。$B$ 为任意有界非负的开迹步列、所选边的 $\eta$ 方向及其绝对时间读数。对任意中性整数荷 $A$，$\mathbb P^{P+A}$ 在同一跳跃记录空间上改变初始背景，不改变初始半径。
$$
 \begin{aligned}
       E\int B\,d\mu_{ab}^{p_t,P_t}
             &=\int B e^{-t\sum_i v_i T_i}\,d\mu_{ab}^{p,P},\\
       \frac{d\mathbb P^{P+A}}{d\mathbb P^P}
                   \bigg|_{\text{截至 }t\text{ 的记录}}
             &=R_A(t)^2/R_A(0)^2 .
 \end{aligned}                                                       \tag{2}
$$
尤其 $E R_A(t)^2=R_A(0)^2$。第二式对同一条记录的左侧过程用 $P_t+A$，右侧用 $P_t$。记录中保留每一跳的时间、根、步列、所选副本上的另一种箭头及用掉的绝对时间，不记录原图中其余箭头。

为证 (2)，对任意一次跳跃先只读 $\alpha$ 的根闭迹，保留所用的 $\eta$ 方向。底边上的副本编号按选出的有序步列移去后，余边恢复自己的阶乘。设在某点已用 $k$ 次配对，剩 $m$ 次。配对分母连同该点所有半边的振幅和两枚根外腿的振幅，给局部因子
$$
  \frac{(p_j^2)^{m+k}}{(m+k)!}
    =\int_{t_1,\ldots,t_k\ge0,\ \sum t_i<p_j^2}
               \frac{(p_j^2-\sum t_i)^m}{m!}\,dt_1\cdots dt_k .
$$
这正是已选配对的绝对时间密度。移去根闭迹后 $\alpha$ 背景仍为零，$\eta$ 荷为 $2P-D_\eta$，故一步强度除显式路径、方向计数及时间因子外只有
$$
                  Z_{p'}(P')^2/Z_p(P)^2,
$$
其中撇号表示 (1) 后的状态。跳跃等待因子不读 $P$，逐次乘积相消，得到 (2) 第二式。

对第一式，在最后再取一条 $a\to b$ 的开迹。删去该开迹时的背景更新为
$$
               P'\ =\ P+\tfrac12(a-b-D_\eta(\gamma)).
$$
用同样的阶乘积分，显式路权只需相应的时间和可用。除等待因子外，所有乘积可按任意次序读这些路。把 $\gamma$ 挪到最初，其余根闭迹用删去 $\gamma$ 后的图开出。在整个时间区间内，每点新平方半径都比原记录小 $T_i(\gamma)$，所以原等待因子等于新等待因子乘 $e^{-t\sum_i v_i T_i}$。把新过程按概率积分掉，即得 (2) 第一式。该证明也允许给有限张有编号外腿指定实际连接型，记录多条共同使用绝对时间的路径，并同时衰减这些路径的总时间。

## 有向二点核的微分

任意 $a,b,i$ 满足精确的份额一访
$$
                \int T_i\,d\mu_{ab}^{p,P}
                        =\tfrac12 K_{ai} K_{ib}.                   \tag{3}
$$
在 $i$ 处插入一对编号相反的外腿，合成一枚标记，要求在开迹上。原有 $d$ 次配对时，有过 $i$ 的每次访问都能作插入位置，新旧权比为 $p_i^2/(d+1)$，求和正是 $T_i$ 的条件期望。再反向标记到 $b$ 的 $\alpha$ 段及 $b$ 外腿，$\eta$ 不动。两份源成为 $P+a-i,-P+b-i$，保留两枚 $i$ 负腿中的指定一枚接到 $b$，占一半。端点重合时仍按标签区分，反向段允许零步，见[标记后的双臂](../kelvin/palm.md#从单条开迹切到双臂)。这就给 (3)。

因此若 $V=\operatorname{diag}v$，$F(t)=E K(t)$，则
$$
 \boxed{\qquad F'(t)=-\tfrac12 E[K(t)V K(t)],\qquad
             E K_{ab}(t)^2\le K_{ab}(0)^2 .\qquad}               \tag{4}
$$
第一式由 (2) 对 $t$ 求导并再用 (2)–(3)，第二式来自 (2) 及半径递减。还可把 (4) 放在任意时刻之后用，故
$$
                K(t)+\tfrac12\int_0^t K(s)V K(s)\,ds
$$
逐项为鞅。这里全程用的是**同一份**随机背景与电荷，不需要两份独立余图。

## 零背景下与确定预解式的差

初态取 $P=0,p=1$，$G=K(0)$。改变 $\eta$ 方向的正负不改变路径或绝对时间，把 $P_t$ 变为 $-P_t$。因此 $K(t)$ 与 $K(t)^\mathsf T$ 同律，$F$ 对称。令
$$
       S=\tfrac12(K+K^\mathsf T),\qquad
       D=\tfrac12(K-K^\mathsf T),\qquad
       B_t=(G^{-1}+tV/2)^{-1}.
$$
$G$ 是严格正定的二点矩阵。对 $0\le s\le t$ 置
$$
            u_s=(I+sVG/2)(I+tVG/2)^{-1}u .
$$
则有
$$
 \boxed{\begin{aligned}
    u^\mathsf T(F(t)-B_t)u
        &=\tfrac12\int_0^t E\left[
               \|\sqrt V D(s) u_s\|^2
                -\|\sqrt V (S(s)-B_s) u_s\|^2
                                \right]ds .
 \end{aligned}}                                                      \tag{5}
$$
事实上 $u'_s=V B_s u_s/2$，$B'_s=-B_s V B_s/2$。由 (4) 对
$u_s^\mathsf T(F(s)-B_s)u_s$ 微分，配方即得 (5)。所以时间衰减核超过确定预解式的部分，只须用随机有向核的反对称分量控制。不能对 $E[K V K]$ 直接用自伴核的 Jensen 不等式。

不加其它输入有逐点界
$$
     E D_{ij}(t)^2
        \le G_{ij}^2-F_{ij}(t)^2
        \le \min\{G_{ij}^2,\ t G_{ij}(G V G)_{ij}\} .              \tag{6}
$$
第一步用 $E(S_{ij}^2+D_{ij}^2)=E K_{ij}^2$ 及 (4)。第二步用 (2)–(3) 和 $1-e^{-u}\le u$。这里逐点误差在大窗求和时仍可能过大，未得全尺度的二次型比较。

## 同一行的二次变差由 Wick 缺损控制

以下结论对任一现态 $(p,P)$ 成立。记 $\mathcal A_x$ 为只有位置 $x$ 取单位速率系数时的生成元，定义
$$
 \Gamma^x_{i;jk}=\int (K'_{ij}-K_{ij})(K'_{ik}-K_{ik})
                                     \,d\mu_{xx}^{p,P}(\sigma).
$$
对固定 $i,x$，写
$$
       W^x_{i;jk}=R_{i-j}R_{x-k}+R_{i-k}R_{x-j}-R_{i+x-j-k}.
$$
则有
$$
 \boxed{\quad
    \Gamma^x_{i;jk}
      +\int T_i(\sigma)\frac{K'_{ij}K'_{ik}}{(p'_i)^2}
                                \,d\mu_{xx}^{p,P}(\sigma)
     =\frac12 p_i^2 p_j p_k p_x^2 R_{i-x}\,W^x_{i;jk}.
        \quad}                                                      \tag{7}
$$
因此 $W^x_{i;jk}$ 作为 $j,k$ 矩阵半正定。对任意有号实向量 $u$，单行 $K_{i\cdot}u$ 在这个位置的二次变差率不超过右侧对 $u_j u_k$ 的求和。初始无背景且半径一时，右边为
$$
 \tfrac12 G_{ix}\left(
          G_{ij}G_{xk}+G_{ik}G_{xj}
                 -\langle z_i z_x\bar z_j\bar z_k\rangle\right).
$$
四个位置均允许重合。

为证 (7)，把 $K_{ij}K_{ik}/p_i^2$ 读成两份源
$P+i-j,-P-i+k$ 的 $\alpha$ 开迹 $k\to j$，两端乘 $p_k p_j$，分母仍为 $Z_p(P)^2$。这是把背景改为 $P+i-k$ 后的 $K_{kj}$ 乘 $R_{i-k}^2$。由 (2) 的背景改变及 (3)，
$$
 \mathcal A_x(K_{ij}K_{ik}/p_i^2)
       =-\tfrac12 p_j p_k p_x^2 R_{i-x}R_{i+x-j-k}.
$$
事实上在 $x$ 的切口反向 $x\to j$ 后，物理源变成 $P+i-x,-P-i+k+j-x$，正好给出这两个因子。乘回 $p_i^2$ 时要减去 (7) 左侧积分，因为跳后外部因子为 $p_i^2-T_i(\sigma)$。再用
$$
  \mathcal A_x(K_{ij}K_{ik})=
    K_{ij}\mathcal A_x K_{ik}
      +K_{ik}\mathcal A_x K_{ij}+\Gamma^x_{i;jk},\qquad
  \mathcal A_x K_{ij}=-\tfrac12 K_{ix}K_{xj}
$$
即得 (7)。所有含 $R$ 的固定两因子可用 (2) 及 Cauchy 积分，生成元在固定现态也可按上述切口直接计算。

$W^x_{i;jk}$ 还逐项非负。取物理源 $P+i+x-j-k,-P$，按 $x$ 的正端接到 $j$ 或 $k$ 分两类，反向该条 $\alpha$ 臂。分别得到 $P+i-k,-P+x-j$ 及 $P+i-j,-P+x-k$，每类可沿编号恢复。放开指定连接型，恰给所需上界。这一逐项比较单独不能代替 (7) 的二次型。

## 同一个缺损的生存律

记
$$
     \mathcal W_{ix;jk}=p_i p_x p_j p_k\, W^x_{i;jk}.
$$
则 (7) 右侧为 $\frac12 K_{ix}\mathcal W_{ix;jk}$。这里的 $\mathcal W$ 本身是两条实际开迹、指定连接型的总质量，因而满足
$$
          \boxed{\qquad E\,\mathcal W_{ix;jk}(t)
                     \le \mathcal W_{ix;jk}(0).\qquad}             \tag{8}
$$
具体说，上一段放开的连接型之和就是缺损。取源 $P+i-j,-P-x+k$ 时，保留 $i\to x$ 和 $k\to j$；取源 $P+i-k,-P-x+j$ 时，保留 $i\to x$ 和 $j\to k$。其余型分别沿 $k\to x$ 或 $j\to x$ 反向，恰好穷尽源 $P+i+x-j-k,-P$。两项均以 $Z_p(P)^2$ 作分母，均带齐上述四个 $p$ 因子。

现在在最后状态开这两条路，连同全部删圈读数按 (2) 的证明把它们移至开头。两条路合计的 $\alpha$ 散度正是两份指定源之和。抽走后只剩一对相反的中性荷，故其后的删圈仍是 (1) 型概率核。于是 (8) 的左边恰为最初这两类路的质量乘自身总时间的 $e^{-t v\cdot T}$ 再积分。特别 $\mathcal W_{ix;jk}(t)$ 逐项为非负上鞅。这里用的是逐项非负及实际重接，未把 (8) 解释为有号二次型序。
