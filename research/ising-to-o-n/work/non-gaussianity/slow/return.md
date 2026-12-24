# 从两端磁插入回到当前图，直至首入一条带

**研究推导，待复核。** 三维最近邻球面模型，固定有限 $N\ge3$，在[周期磁化率端点](../../continuity/endpoint.md)及 W 下使用[整带算子](kernel.md)。对一条无筛选的远端普通桥，若内磁窗的普通二点向外足够快衰减，在首次进入较宽的一条带以前的**全部真实前缀**上，内磁窗在当前图的矩按原方差单位恢复。内窗可以远小于外窗，镜面到内窗的倍率可以慢于任意幂次发散。

## 有限图的一次反向估计

先在任意零场有限铁磁球面图上取 $N\ge2$，允许当前平方半径表任意。实轴 $X=\sqrt2s^1$ 和复色 $z=s^1+\mathrm i s^2$ 均含实际半径。$V(g,h)=\langle z_g\bar z_h\rangle$。给定非负窗 $u,v,f$，$W_0=V(u,v)>0$ 可任意小，记
$$
       \sigma=V(f,f),\qquad
       \rho=\frac{V(u,f)V(v,f)}{W_0},\qquad
       A_k=\frac{\langle X_u X_v X_f^{2k}\rangle}{W_0}.
$$
对固定 $k\ge1$，
$$
 \boxed{\begin{aligned}
      |A_k-\langle X_f^{2k}\rangle|
                    &\le C_k\left(\sqrt\rho\,\sigma^{k-1/2}
                                        +\rho\,\sigma^{k-1}\right),\\
      |\sqrt{A_1}-\sqrt\sigma|&\le C\sqrt\rho .
 \end{aligned}}                                                      \tag{1}
$$
更具体地，若 $a=V(u,f)/W_0$，则
$$
          \sigma\le C(A_1+a^2 V(v,v)),\qquad
                      \rho\le a\sqrt{\sigma V(v,v)}.                \tag{2}
$$
这些式子可先在一张给定的历史余图上使用，不需把 $\rho$ 的分子替换成同图两条桥。

写 $M_k=\langle z_u\bar z_v |z_f|^{2k}\rangle$，$H_k=\langle z_u z_v z_f^{k-1}\bar z_f^{k+1}\rangle$，$B_k=\langle|z_f|^{2k}\rangle$。同一平面的色平衡给
$$
   W_0 A_k=2^{-k}\left\{\binom{2k}k M_k+\binom{2k}{k-1}H_k\right\},
          \qquad \langle X_f^{2k}\rangle=2^{-k}\binom{2k}k B_k .
$$
对 $M_k$ 与真空用[常数一根式交换](../reconnect/exchange.md#结论)，选 $u$ 腿，与 $v$ 相接给 $W_0 B_k$，其余 $k$ 个选择同权。反向对 $W_0,B_k$ 作同一交换，故
$$
       \left|\sqrt{M_k}-\sqrt{W_0 B_k}\right|
                \le k\sqrt{V(u,f)
                       \langle z_f^k\bar z_v\bar z_f^{k-1}\rangle}.
$$
再对真空反复作根式交换，右边大矩至多 $C_k V(v,f)\sigma^{k-1}$，同理 $H_k\le C_k V(u,f)V(v,f)\sigma^{k-1}$，$B_k\le C_k\sigma^k$。乘回两根号之和即得 (1) 首行。次行用 $B_1=\sigma$ 及 $\sqrt{a+b}\le\sqrt a+\sqrt b$。由 Cauchy 有 $\rho\le a\sqrt{\sigma V(v,v)}$，代回次行并吸收 $\sigma$ 得 (2)。

## 跨盒桥和单侧条件

令 $R\to\infty$ 为一列满足[宽二荷纪录](../twoplane/regular.md#结论)的二进外尺度，取非负光滑非零的外磁窗 $w,v$，按 $1/(R^3\sqrt{g_R})$ 的单位，分别支在 $x_1<-2R$ 和 $x_1>2R$，均在固定倍 $R$ 的盒中。故
$$
                  V(w,v)\gtrsim1,\qquad
                    V(w,w)+V(v,v)\lesssim1 .
$$
首式由[分离的普通二点极限](../tensor/apply.md#结论)及极限严格正，亦可先取一列共同极限。以 $\mathbb P$ 表 $w\to v$ 的无场普通桥的概率律，含实际时间。

在内尺度 $s\to\infty$ 取支于 $|x_1|\le s$ 内一个 $s$ 盒的非负磁窗 $f$，原方差一，在 W 下该窗有标准高斯极限。取 $s<L\le R$，要求
$$
       L/s\to\infty,\qquad
        \frac{s^3}{X_s^{\rm sum}}
                     \sum_{j\ge1}g_{j(L-s)}\longrightarrow0.         \tag{3}
$$
例如[前向条件](strip.md#向外的条件)的全部这类 $s$ 都可用，不要求 $s$ 本身是二荷纪录。$\tau$ 表任一到达步的停止规则，只读 $w$ 侧资料，不预读真实终点及当前停留。要求到该步为止都在 $x_1\le-L$，允许此次才到该面。如有未发生的情形，只在实际发生时计入。以 $u$ 表活动点，$q_\tau$ 表只扣除已用时间的当前图。则对固定 $k$，
$$
       \mathbb E_{\mathbb P}\left[
        \mathbf1_{\{\tau\text{ 发生}\}}
                \left|\frac{\langle X_u X_v X_f^{2k}\rangle_{q_\tau}}
                             {V_{q_\tau}(u,v)}-(2k-1)!!\right|\right]
                            \longrightarrow0                       \tag{4}
$$
对这些停止规则一致。这里三份端窗和点腿都用 $q_\tau$ 下的实际半径。

确实以[带未闭合端的前缀](../reconnect/prefix.md#前缀是一枚局部带荷读数)在 $u$ 处留一枚 $X$ 腿。乘任意模至多一且只读到 $\tau$ 的实测试 $b$，所得局部函数记为 $U_b$。已用位置与邻边支于 $x_1\le-L+1$。关于该面再向内移动一格的整面，$U_b$ 的反射平方至多 $V(w,\theta w)\lesssim1$，其中 $\theta$ 表该反射。这是[两份前缀的反射拼接](march.md#前缀和内积)，一根未闭合端时也可直接取单实轴。可先截断已读部分的范围，两个面只差常数格，必要时将 $L-s$ 换成其一半，(3) 仍成立。事实上首项按[轴值比较](../../continuity/prediction.md#逐点的尺度比较)用 $C s g_s/(L-s)$，以后的项至多按 (3) 重复固定次数。另一端取 $X_v$，其二阶范数一致有界。中间带插入 $D=X_f^{2k}-(2k-1)!!$，由[整带算子 (2)](kernel.md#结论)，
$$
           \left|\langle U_b X_v D\rangle\right|=o(1).
$$
未闭合端公式把此式除以 $V(w,v)$ 后读作 (4) 绝对值内差乘 $b$ 的平均。这里 $X_f$ 和桥端**同轴**，所有接合都须保留。对 $b$ 取上确界给出 (4)。

## 当前图的结论

在以上条件下，对每个固定正整数 $k$，
$$
 \boxed{\qquad
        \sup_{\tau}
          \left|\langle X_f^{2k}\rangle_{q_\tau}-(2k-1)!!\right|
                         \longrightarrow0
                         \quad\text{依概率} .
        \qquad}                                                    \tag{5}
$$
上确界可直接取到首次抵达 $x_1=-L$ 为止的每个入步，包括该次入步。也可纳入此前各次停留内部的前缀。对固定多个内窗，只要任意非负组合按原方差单位有相应的高斯逼近及相同位置条件，极化给全部同轴混合矩。每次只取一根实方向，方向可固定旋转。

两个所需的小量和紧性都用真实桥概率。第一，在 (2) 的当前图上
$$
          \mathbb E_{\mathbb P}[\mathbf1_\tau a]
                            \le V(w,f)/V(w,v)=o(1).               \tag{6}
$$
把实际前缀权中的 $V_{q_\tau}(u,v)$ 消去，接上到 $f$ 的桥，给第一步。停止规则不读真实终点，故至多是整条 $w\to f$ 桥的质量。如停止规则额外利用先验窗 $v$ 的确定资料，换端时仍按原规则计算。末步因为 $w$ 的总权至多 $C/\sqrt{g_R}$，$f$ 的总权至多 $C\sqrt{s^3/X_s^{\rm sum}}$，相距至少 $R$。于是 $V(w,f)\le C\sqrt{g_R s^3/X_s^{\rm sum}}$，由 (3) 得到。

第二，$V_{q_\tau}(v,v)$ 对全部停止规则一致紧。事实上在任一当前图中
$$
    \frac{\langle X_u X_v^3\rangle}{3 V(u,v)}
                         \ge c_N V(v,v),\qquad
                c_N=1-\sqrt{2/(N+2)}>0 .                           \tag{7}
$$
按[单腿交错](../traceaxis/tilt.md#与普通源相同的交错)，从 $V(v,v)$ 到左边至多损失首根倒数，后者至多为四阶亏损的平方根。由[单窗旋转界](../spur/single.md#证明)，此平方根至多 $\sqrt{2/(N+2)}V(v,v)$。而 (7) 左边恰为从当前步继续到 $v$ 后，完整末图的 $V_{q_*}(v,v)$ 的条件平均，因 $X_u$ 有三枚等权伙伴。末图此量的一阶矩由原图的 $\langle X_w X_v^3\rangle/(3 V(w,v))\le V(v,v)$ 控制，故紧性成立。

由 (4)、(6)、(7) 及 (2)，当前 $\sigma$ 一致紧，且 $\rho$ 依概率趋零。代入 (1) 即得任一这类停止规则的结论。若 (5) 失败，取首次偏差越过固定门槛的入步即与此矛盾。要用停留内的前缀，先在各次停留按固定时间网格检查，走到网格点而尚未结束本次停留时，只平移该次时间变量，仍在余图保留当前入点。前缀函数和停止步的唯一拼接相同，已用邻边最多多一层。网格逐次加密，有限图的磁矩随剩余半径连续，给出相同上界。可以如 (1) 的前缀公式先限在任意固定有限个步号及有限已读区域，再放开。

同一证明允许在 $\mathbb P$ 下继续施加任一保留比例有固定正下界的筛选。若先给一份单侧筛选 $a_0$，其后才选停止规则，则 (4) 的代价还可改为相应前缀的反射范数乘终点范数再除实际保留质量。此时 (6)、(7) 也须按同一份筛选控制。本页仍未在任意稀薄的单侧筛选下消去这些相对代价。[镜像筛选](march.md)在算子端处理了多数层的代价，但它的另一端有额外路径限制，不能径直当作本页 (1) 里的单一磁窗。
