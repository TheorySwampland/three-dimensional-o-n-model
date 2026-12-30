# 给定一块横向自旋后的有号双臂

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定有限 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md#定理)的平移不变态，先取热力学极限。不需要 W 或磁红外振幅的下界。使用实自旋的条件期望。与[盒缝上的正部](../summable/branch.md#结论)相比，这一次可给定外壳以内一块实空间区域上全部平面外分量，但还不能给定该区域内的平面角。

## 结论

写 $z=s^1+\mathrm i s^2$，使用[单臂通量](../reconnect/prefix.md#结论)的非负径向外壳 $U=v_r,W=v_s$ 及
$$
            D=W-U,\qquad H=W+U,\qquad m=\mathcal E(r,s).
$$
$t,r,s$ 为充分大的二进半径，$s\ge r\ge C t$，$C$ 可按几何固定得足够大。$P$ 是 $Q_{t/100}$ 内的任一格点概率，可为真点，$Q_a=[-a,a]^3\cap\mathbb Z^3$。取
$$
        B\subset Q_{2t}\cap\{x_1\ge t/2\},\qquad
                    \mathcal Y=\sigma((s_i^3,\ldots,s_i^N):i\in B).
$$
可同时换向、置换轴。置
$$
    K_F=\mathbb E[z_P\bar z_F\mid\mathcal Y],\qquad
    R_F=\mathbb E[z_P^2\bar z_F^2\mid\mathcal Y],\qquad
                     d\nu=R_H\,d\mathbb P .
$$
它们在实窗下为实值，$R_H\ge0$，$\|\nu\|\lesssim1$。对任意 $0<\epsilon<1$、非负 $\mathcal Y$ 可测 $a$，
$$
  \boxed{\qquad
        \mathbb E[a(R_D)_+]
                \lesssim_\epsilon m^{1-\epsilon}
                            \|a\|_{L^{2/\epsilon}(\nu)} .
       \qquad}                                                      \tag{1}
$$
若 $0\le a\le1$，还有
$$
    \mathbb E[a|R_D|]
           \lesssim_\epsilon m^{1-\epsilon}+ S_P(D,D),
           \qquad
      S_P(D,D)=V(P,D)^2-\tfrac12\langle z_P^2\bar z_D^2\rangle ,
                                                                    \tag{2}
$$
$V(f,g)=\langle z_f\bar z_g\rangle$。事实上 $|x|=2x_+-x$，先换 $a=1$ 即得 (2)。

下文给出带权的平方估计。存在 $\mathcal Y$ 可测的 $M\ge1$，同时有
$$
   \boxed{\quad
      \mathbb E[K_D^2/M]\lesssim m,\qquad
      \mathbb E[(1+R_H)M^j]\lesssim_j1\qquad(j=1,2,\ldots).
      \quad}                                                       \tag{3}
$$
特别 $\|K_D\|_{L^{2-\epsilon}(\mathbb P)}\lesssim_\epsilon \sqrt m$。给定 $\mathcal Y$ 后保留[平面稳定性](../../continuity/cone-source.md#两个独立荷源及定向作用)，所以
$$
                    R_D\le 2 K_D^2,\qquad |R_D|\le R_H .
$$
第一式用[固定正根的实根估计](../reconnect/trace.md#只用非负的固定正荷源)中的对数二阶导数符号。第二式只用角展开非负。于是 $\mathbb E[(R_D)_+/M]\lesssim m$。对 (1) 的左端用 Hölder，得上界
$$
       (C m)^{1-\epsilon}
       \left(\int a^{1/\epsilon}M^{(1-\epsilon)/\epsilon}\,d\nu\right)^\epsilon .
$$
再用 Cauchy 及 (3) 即证 (1)。

## 平衡标签下的单窗下界

先给有限图上的一个反向比较。允许模型中有实横向场、半负的横向二次势，以及在一批点给定横向坐标。设 $Z$ 为 $k$ 枚正腿和 $k$ 枚反腿的乘积，每枚都是非负窗下的平面标签。取非负窗 $f$，则
$$
      \boxed{\quad
         \left\langle Z |z_f|^2\right\rangle
              \ge \frac1{(k+1)(k+1)!}\,
                  \langle Z\rangle \left\langle |z_f|^2\right\rangle .
           \quad}                                                  \tag{4}
$$
不要求任何边的单调性。

用[任意平衡标签的交错 (3)](../replica/mirror.md#只有有限个根可以例外)。令 $u=\langle |z_f|^2\rangle$，取平面指数 $\exp[v(z_f+\bar z_f)]$ 的多项式逼近，记无标签时的根参数为 $\lambda_1\ge\lambda_2\ge\cdots\ge0$，与 $v^2$ 配对。插入 $Z$ 后除以空项，$v^2$ 的系数至少为 $\sum_{j>k}\lambda_j$。以 $e_j$ 表初等对称函数，有
$$
       e_{k+1}(\lambda)
        \le e_k(\lambda)\sum_{j>k}\lambda_j
        \le \frac1{k!}\left(\sum_j\lambda_j\right)^k
                                         \sum_{j>k}\lambda_j .
$$
左侧极限是 $\langle |z_f|^{2k+2}\rangle/((k+1)!)^2\ge u^{k+1}/((k+1)!)^2$，而根参数总和趋于 $u$。因此直接得常数 $k!/((k+1)!)^2=1/((k+1)(k+1)!)$。下文只需正的固定常数。

有限图给定部分横向坐标的情形，可先加入
$-L\sum_{i\in B}|(s_i^3,\ldots,s_i^N)-y_i|^2$
再令 $L\to\infty$，各点条件核在内点连续，空项为零或有零窗时按连续性处理。也可直接把给定点的平面自旋换成相应半径的圆周先验，在锥管逼近中使用二维单点式。固定有限 $B$ 和所有窗以后，有限偶周期盒中的条件期望在 $B$ 上横坐标取值的紧区间内一致收敛到相应的极限版本。确实由 DLR 先给定 $B$ 外自旋，固定 $B$ 内横坐标后对各平面角积分。未除条件分母的系数及条件分母都是有界连续的局部函数，在横坐标的紧区间等度连续，分母有固定正下界，积分所用横坐标的单点先验是单位球内均匀分布。取极限再相除即可。故 (4)、上述 $R_D$ 的符号及其非负端上界均可用于本页。

## 小尺度的有号根

取 $k=32$。对二进数 $l\ge1$ 令 $p_l$ 是 $Q_l$ 上的均匀概率，但 $p_1=\delta_0$。星号表示卷积。令
$$
           A_l=\delta_0-(\delta_0-p_l)^{*(k+1)}
$$
并取最大二进数 $l_0\le t/[1000(k+1)]$。有恒等式
$$
 \begin{aligned}
       P&=P*A_{l_0}+\sum_{1\le l<l_0}P*(A_l-A_{2l}),\\
       A_l-A_{2l}
         &=(p_l-p_{2l})*
              \sum_{j=0}^k(\delta_0-p_l)^{*j}
                       *(\delta_0-p_{2l})^{*(k-j)} .
 \end{aligned}                                                       \tag{5}
$$
所有求和的 $l$ 均为二进数。记 $b_{l_0}=P*A_{l_0}$，其它 $b_l=P*(A_l-A_{2l})$，$f_l=|b_l|$。则 $f_l$ 支在 $Q_{t/50}$，总质量至多常数，高度 $\lesssim l^{-3}$。

以下 $a$ 为任意实有界 $\mathcal Y$ 读数，取
$$
         U_l=a z_{b_l},\qquad
         W_l=t\,\mathbb E[|z_{f_l}|^2\mid\mathcal Y] .
$$
反射面为距原点 $8t$ 的六张坐标整面。对任一这样的 $\Theta$，由反射 Cauchy 或条件期望收缩，
$$
                \|U_l\|_\Theta^2
                   \le\mathbb E |U_l|^2
                   \le t^{-1}\mathbb E[a^2 W_l] .                  \tag{6}
$$
末步用给定 $\mathcal Y$ 后平面二点逐项非负。

对 $l<l_0$，在面 $x_1=-8t$ 上可以加强为
$$
           \boxed{\qquad
              \|U_l\|_{\Theta_-}
                       \lesssim_k l^{-1/2}(l/t)^k\|a\|_2 .
                   \qquad}                                         \tag{7}
$$
给出 (7) 所用的两个尺度。把第一轴当时间。从支有 $a$ 的一侧到该面，先将 $a$ 投到 $t/4$ 的整面，范数至多 $\|a\|_2$。由整层 Markov 性，余下只须估计穿过 $z_{b_l}$ 的带内算子。按 (5) 先固定 $P$ 的一枚起点。将 $p_l-p_{2l}$ 放在它周围的一条厚 $8l$ 的小带内。因为总质量零、高度 $O(l^{-3})$，[零和磁窗算子 (1)](../arrival/slab.md#零和磁窗的带内算子与盒缝外的一次转移)给该小带算子 $A$ 的范数 $\lesssim l^{-1/2}$。有界的小 $l$ 用自旋有界即可。其余 $k$ 份因子都表示整条小带与其一次平移的差再取平均，每次位移的最大范数至多 $2l$。所有这些平移均在大带中间，左右仍有 $c t$ 的空带。

具体地，记整层转移为 $T$，横向平移为 $\tau_y$。将小带整体移时 $u$、横移 $y$ 后，其在大带中的算子形如
$$
       T^{a_0+u}\tau_y\, A\,\tau_{-y}T^{a_1-u},
                        \qquad a_0\pm u,\ a_1\pm u\ge c t .
$$
时间正负由所选方向确定。按[联合谱锥](../../ward/flux/cone.md#联合谱的下界)，单侧的 $n$ 次格步差分在所留空带内的算子范数为 $O_n(t^{-n})$。确实时间差分乘子为 $1-e^{-E}$，横移差分乘子模至多 $C E$，乘上 $e^{-ct E}$ 取上确界即可，反步差分先把基点移到时间较短处。用格点乘积法则给左右分配差分，整个算子的 $k$ 次格步差分至多 $C_k l^{-1/2} t^{-k}$。每次长位移差沿坐标格步望远镜，至多多付 $6l$。依次取平均再对起点求和即得 (7)。

## 把一张面的节省分给其余面

令
$$
       N_l^2=\mathbb E[a^2(1+W_l)] .
$$
按 (6)，六面范数皆至多 $t^{-1/2} N_l$。按 (7)，负第一轴面另有上界 $C_k t^{-1/2}(l/t)^{k-1/2}N_l$，对 $l=l_0$ 亦成立，只须放大固定常数。用正转移收缩将这些界传到同向更远的面，再按[两次格点镜射 (1)](../reconnect/turn.md#一个方向的估计传到六个方向)取一级，在距原点 $32t$ 的六面上得到
$$
              \|U_l\|_{\Theta}\lesssim
                      t^{-1/2}(l/t)^3 N_l .
$$
这里 $(k-1/2)/8>3$。因为 $a$ 不带平面荷，$U_l$ 为净一荷。先在六个方向对 (5) 求和，再用[局部通量 (6)](../arrival/weight.md#读出盒缝的局部函数)及[远面传播 (1)](../../continuity/prediction.md#结论)，有
$$
 \begin{aligned}
       |\mathbb E[a K_D]|^2
          &\lesssim m\left(\sum_l(l/t)^3 N_l\right)^2\\
          &\lesssim m\,\mathbb E[a^2 M],\qquad
                         M=1+\sum_l(l/t)^2 W_l .
 \end{aligned}
$$
在局部通量前可取 $r$ 为 $t$ 的充分大固定倍数以上。用 $a=K_D/M$ 或其有界截断，得到 (3) 第一式。

## 加权以后的高矩

对每个固定正整数 $j$，迭代 (4)，在每步的背景中再加入上一对 $z_{f_l}\bar z_{f_l}$，得
$$
 \begin{aligned}
     \int W_l^j\,d\nu
       &\lesssim_j t^j
           \left\langle z_P^2\bar z_H^2 |z_{f_l}|^{2j}\right\rangle
                                            \lesssim_j (t/l)^j .
 \end{aligned}                                                       \tag{8}
$$
最后一步用[逐对抽取](../reconnect/exchange.md#结论)。每枚反端 $H$ 与 $P$ 或 $f_l$ 的二点均为 $O(1)$，每枚反端 $f_l$ 与这两者的二点至多 $C/l$，因为 $G(x)\lesssim(1+|x|)^{-1}$ 且 $f_l$ 有上述总量及高度界。两枚 $P$ 之间、两枚 $H$ 之间都无需支付二点。无权时同理，亦可直接用条件 Jensen。故按 $L^j$ 的三角不等式，(3) 余下的上界只需对 $l/t$ 作几何求和。由此完成证明。

若把盒内的测量改成这份 $\mathcal Y$ 的任意子资料，包括只读一根横轴，(1) 同样可用。只需对每份子资料用条件 Jensen，或将其非负函数直接当作 $\mathcal Y$ 上的测试。证明 (7) 需要有一张面能让根整个位于观测和该面之间。这是目前给 $B$ 加半空间间隔的原因。
