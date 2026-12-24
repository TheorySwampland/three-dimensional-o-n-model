# 改权前的自适应删除保留高斯磁矩与真实二荷的恢复

**研究推导，待复核。** [任意自适应部分删除](adaptive.md)的磁矩比较是在 Feynman–Kac 改权后使用的。这里先用同一比较处理末图的真二荷，再撤去改权。当各点随同一确定剂量同时推进时，得到未改权过程的整套磁矩漂移。以下未对完整的微观删除历史断言条件独立。

## 取限与结论

取[磁极点](../arrival/puncture.md#两份多项式)的三维最近邻、偶周期磁化率端点 $\beta_*$、固定有限 $N\ge3$、W、可积二荷牛顿纪录、增边 $J'$、普通窗 $F$ 和张量窗 $H$。按同样的次序先取热力学及格距极限，再送极点余量 $\delta\downarrow0$。写 $\kappa=N/2,\ a=1+1/\kappa$。从平方半径 $\mathbf1$ 起，使用[自适应程序](flow.md#可依历史的程序)或其中的[零比例版本](flow.md#连续减小本点半径的版本)。记 $\mathbb E$ 为未改权过程的期望，用 $\mathbb E_*$ 表该页的路径改权。对当前半径 $q$，以 $\langle\cdot\rangle_q$ 表重抽原零场球面自旋 $s$ 的平均，置
$$
     z_i=s_i^1+\mathrm i s_i^2,\qquad
     M=z_F,\qquad B=\sum_i H_i z_i^2,\qquad
           G_k(q)=\frac{\langle |M|^{2k}\rangle_q}{2^k k!}
                          =\frac{\langle(s_F^1)^{2k}\rangle_q}{(2k-1)!!}.
$$
任意固定 $t>0$，只须总剂量为 $tH$，设终点时刻为 $T$。有
$$
 \boxed{\qquad
     \mathbb E_*\langle |B-M^2|^2\rangle_{q(T)}
       +\mathbb E\langle |B-M^2|^2\rangle_{q(T)}
                                            \longrightarrow0 .
            \qquad}                                                 \tag{1}
$$

再取确定速率 $v_i(s)=H_i$，删除比例仍可依已知历史选择。令 $b_k(s)$ 为 $G_k(q(s))$ 的可预测漂移率，即扣去 $\int_0^s b_k(l)\,dl$ 后为鞅。任意固定 $k\ge1,\ t>0$ 有
$$
 \boxed{\begin{aligned}
       \mathbb E\int_0^t|b_k(s)+k a G_{k+1}(q(s))|\,ds
                                                &\longrightarrow0,\\
       \sup_{0\le s\le t}
              |\mathbb E G_k(q(s))-(1+a s)^{-k}|&\longrightarrow0 .
 \end{aligned}}                                                     \tag{2}
$$
所以在每个固定时刻按当前半径重抽的 $s_F$，在未改权过程下趋于 $\mathcal N(0,(1+a s)^{-1}I_N)$，有所有固定阶矩收敛。所有极限对所列程序一致。

## 读数的非负路径展开

以下用[变换记号](erosion.md#变换所有读数)。若一个读数的乘子是有限个 $f^{\mathsf T}A g$ 的乘积，$f,g$ 均非负，$A=(\operatorname{diag}(m)-J')^{-1}$，则它在任意未改权程序下为非负上鞅。确实作 $K_i(u)$ 后，单个因子变为
$$
       f^{\mathsf T}A^{[i]}g+
           (1-u)(f^{\mathsf T}A g-f^{\mathsf T}A^{[i]}g).
$$
两项中各自的裸桥乘子都有非负级数，后一份桥须到过 $i$，故更新量逐项不超过原值。乘积也一样。对零比例以差商取限。这一比较包括所有平面正负荷平衡的无系数乘积矩，因为每个这样的读数在变换内按高斯正负配对展开，各项都是所列乘积。

同样，若在所有桥中指定若干条必须经过某个固定点 $l$，仍有上述上鞅结论。对一份乘子 $w_l=f^{\mathsf T}(A-A^{[l]})g$，由[部分与整点比较](erosion.md#和独立整点删除的比较)的非负乘子 (8)，$K_i(u)$ 给它的更新值不超过两端线性插值，完整删除 $i$ 后又是原来须经过 $l$ 的桥再要求避开 $i$。更新量本身有非负级数，因为在原路里把 $m_i^{-1}$ 换成 $(1-u)/(m_i-u b_i)$。这里 $b_i$ 是该页的回线和，和 (2) 的 $b_k(s)$ 由下标、参数区分。

## 改权后的真实二荷

由高斯列配对，$\langle |B|^2\rangle_q/8,\ \langle B\bar M^2\rangle_q/8,\ G_2(q)$ 的乘子分别为
$$
       V_1=\sum_{ij}H_i H_j A_{ij}^2,\qquad
       V_2=\sum_i H_i(AF)_i^2,\qquad V_3=(F^{\mathsf T}A F)^2 .
$$
沿用[全部整点删除](adaptive.md#有限图的界)的 $\mathcal U_h$。三项在程序改权后均由 $\mathcal U_{tH}$ 对应读数除以 $P_t=P(\operatorname{diag}(tH);\mathbf1)$ 上控。事实上对任意非负 $f,g$ 的乘子 $(f^{\mathsf T}A g)^2$，[一个点的部分删除差 (5)](adaptive.md#一个点的部分删除差)及其证明逐项成立。该证明只用到避开与到过的裸桥权非负，两个窗不需相同。对三项分别取 $(\delta_i,\delta_j),(\delta_i,F),(F,F)$ 并对系数求和。

为下界中间项，依[同点接触的有限图上界](adaptive.md#同点接触的有限图上界)的同一变换，原图两条 $\delta_i,F$ 桥同时经过 $l$ 的质量至多
$$
                 C_N\langle z_l^4\bar z_i^2\bar z_F^2\rangle_{J'}
                 \le C_N'\langle z_l^2\bar z_i^2\rangle_{J'}
                              \langle z_l^2\bar z_F^2\rangle_{J'} .
$$
确实两条桥都经过 $l$ 的乘子是 $A_{li}^2(AF)_l^2/A_{ll}^2$，在 $l$ 乘初始半径的平方再取一次这种因子，即乘 $r_l^2=1$，用 $4\partial_{m_l}^2$ 给出所需四荷。再从负标签 $i,i$ 用[同点双抽取](../reconnect/exchange.md#同点双抽取也只付多项式)。乘 $H_iH_l$ 求和趋零，因
$$
       \sup_{l:H_l>0}\sum_i H_i\langle z_l^2\bar z_i^2\rangle_{J'}
                        \longrightarrow0,\qquad
       \sum_l H_l\langle z_l^2\bar z_F^2\rangle_{J'}=O(1)
$$
由[一处平移平均](mark.md#两枚圈与同点四荷)和[磁极点二次型](../arrival/polemode.md#逼近磁极点)即得。因此由[自适应误差 (1)–(2)](adaptive.md#有限图的界)，改权后中间项与全删值之差趋零。

现在求全删值。由[全删程序的极限](adaptive.md#全删程序的极限)，$V_3$ 的值趋于 $(1+a t)^{-2}$。其余两项按[全删的原桥式 (4)](adaptive.md#在任意一组点上作完整删除)，在真空外抽一枚指定圈或一条指定桥，
$$
 \begin{array}{c|c}
   V_1 & \displaystyle\frac1\kappa
                 \sum_{\gamma\ {\rm 原真空}} x_\gamma^2\\[1mm]
   V_2 & \displaystyle x_\omega\,d\Pi_{1,\mathbf1}(\omega)
 \end{array}
 \qquad      x=H\cdot T^{\rm 路}/2 .
$$
每一项在抽出该圈或桥后，还须乘 $P_{q'}(tH\mathbf1_{U^c})/P_t$，$q'$ 扣去所抽出的路径时间，$U$ 是这条路径的足迹。确实 $V_1$ 的两根相反 $\delta_i,\delta_j$ 桥合成同圈的两次时间，因[同圈两时间](mark.md#二点的计算)给 $4\kappa A_{ij}^2$。$V_2$ 的两根 $\delta_i,F$ 桥合成一枚 $F,F$ 桥在 $i$ 的时间标记，乘子为 $2(AF)_i^2$。要求避开固定 $S$ 时只须将 $A$ 换为 $A^{[S]}$，故这两个合并也允许同时保留上述多项式。

如在[候选圈的足迹替换 (5)](birth.md#足迹的替换)和[一条开桥的替换](adaptive.md#全删程序的极限)中所证，乘 $e^{-tT_0}$ 后，剩下的多项式在这些积分内可换成 $e^{-at x}$ 乘余真空上的圈权之积，$T_0=\sum_i H_i/N$。这里先限 $x$ 远离零和无穷，再由平方长度和及开桥长度的一致可积性开截断。开桥长度的二阶矩在变换内是 $2 F^{\mathsf T}A\operatorname{diag}(H)A\operatorname{diag}(H)A F$，可用 $\langle |B|^2|M|^2\rangle$ 上控，因为其高斯列配对包含这条链，其余项非负。该矩由[极点联合矩](../arrival/polemode.md#逼近磁极点)有界。零步圈的平方长度和至多 $\sum H_i^2/4\to0$。最后未抽出的真空给出均值 $p(t)$，恰与分母的极限抵消。因而两项的极限都是
$$
          \frac1\kappa \int_0^\infty x^2 e^{-at x}\kappa e^{-x}\frac{dx}x
                    =\int_0^\infty x\, e^{-at x}e^{-x}\,dx
                    =(1+a t)^{-2}.
$$
这给出 (1) 的改权部分。

## 去掉路径改权

令
$$
   D(q)=H\cdot(\mathbf1-q)/N,\qquad
        Q_{ij}(q)=q_i q_j H_2^q(i,j)
$$
为已删总量和[剩余真空二荷](mark.md#给定标记的表)。$D(q(s))$ 不减，由[本点与远处半径 (5)](erosion.md#普通桥与点积)得其漂移率为
$$
                       N^{-2}\sum_{ij}v_i(s) H_j Q_{ij}(q(s-)).
$$
$Q_{ij}$ 的乘子为 $4\kappa(\kappa+1)A_{ij}^2$，故由正路径比较是未改权的非负上鞅。按每点累计剂量换元取停时，如[允许按历史调速](adaptive.md#允许按历史调速)，有
$$
            \mathbb E D(q(T))\le t\,H^{\mathsf T}Q(\mathbf1)H/N^2=O_t(1).
$$
右端用原图极点二荷矩。另一方面
$$
              0\le t T_0-R(T)\le t D(q(T)),\qquad
                        e^{-tT_0}P_t\le1 .
$$
因此在 $D(q(T))\le C$ 上，未改权律对改权律的密度至多 $e^{tC}$。由于各个固定高次的 $\langle |B|^{2k}\rangle_q,\ \langle|M|^{2k}\rangle_q$ 都是未改权的非负上鞅，且初值有界，余事件可由 Cauchy 与 $O_t(1/C)$ 的概率放开。这就证明全部 (1)。同一证明给出每个固定阶的未改权平均范数下均有 $B-M^2\to0$。

## 条件漂移

令 $k\ge1$，用 $g=F^{\mathsf T}A F$，
$$
              w_i=(AF)_i^2/A_{ii},\quad g_0=g-w_i .
$$
$g_0$ 在本节固定 $i$ 时使用，不读 $m_i$。对固定 $u$，$[G_k-K_i(u)G_k]/u$ 的变换乘子为
$$
          \sum_{l=1}^k \binom kl c_l(u)w_i^l g_0^{k-l},
                \qquad c_l(u)=\frac{1-(1-u)^l}u,\quad 1\le c_l(u)\le l .
$$
$u=0$ 时取右极限。乘当前 $q_i/N$ 给每个 $l$ 项再乘 $(\kappa+l)A_{ii}/\kappa$。对比
$$
                  k a (AF)_i^2 g^{k-1}
                     =k a A_{ii}w_i(g_0+w_i)^{k-1},
$$
一次项相同。更高次项的系数差取绝对值以后，整个误差在变换域逐项由 $C_{N,k}A_{ii}w_i^2 g^{k-2}$ 支付。其逆变换由 $C'_{N,k}q_i L_i(q)$ 上控，因为 $L_i$ 的乘子是 $w_i^2g^{k-2}$，再乘 $q_i$ 对各项至少多出 $2\kappa A_{ii}$。$k=1$ 时无误差。这些都是对每个 $q$ 及每个 $u$ 的逐点估计。

乘 $H_i$ 求和后，接触误差的平均绝对值一致趋零。确实 $q_i\le1$，$L_i$ 在未改权程序中为非负上鞅，初值的 $\sum_i H_i L_i(\mathbf1)$ 由[磁极点上的接触](adaptive.md#磁极点上的结论)趋零。另一方面，依高斯列配对，
$$
       \sum_i H_i (AF)_i^2 g^{k-1}
           \quad\text{是}\quad
             \frac{\langle B M^{k-1}\bar M^{k+1}\rangle_q}
                                  {2^{k+1}(k+1)!}
                      \quad\text{的变换乘子}.
$$
对每个固定时刻 $s$，程序至此已用完 $sH$，由 (1) 和高矩界，后一读数与 $G_{k+1}(q(s))$ 的一次平均差趋零。所有时刻的界一致可积，由控制收敛即得 (2) 第一行。具体也可在任意选定的极点对角列上，对固定剂量应用上述证明。所需输入只有原真空的圈长与磁极点读数极限、两处足迹的交叠和再增一次边的相同结论，这些均在与 $s$ 无关的同一列上成立。

最后取 $m_k(s)=\mathbb E G_k(q(s))$。在每个固定区间上，
$$
                m_k(s)=1-ka\int_0^s m_{k+1}(l)\,dl+o(1)
$$
误差一致，因为初值由高斯极限趋一。又 $0\le m_k(s)\le m_k(0)$。由积分式对所有固定 $k$ 同时取子列，极限连续并在 $[0,1]$ 中。对两个可能的解，若在某时刻各阶相等，在其后长 $d<1/a$ 的区间上，各阶差绝对值至多
$$
                          \frac{(k)_n}{n!}(a d)^n
$$
对任意正整数 $n$ 成立，直接将差的积分式迭代 $n$ 次即可。令 $n\to\infty$ 得局部唯一，再分段得到唯一解 $(1+a s)^{-k}$。这就证明 (2)。

将 (2) 第一行按物理实向量的长度读出，令 $x=|s_F|^2/2$。由旋转不变性 $\langle x^k\rangle_q=(\kappa)_k G_k(q)$，故对任意固定多项式 $p$，$\langle p(x)\rangle_{q(s)}$ 的条件漂移，在相同的时间积分一次平均误差内可写成
$$
             \left\langle a x
              \int_0^1 [p(bx)-p(x)]\,\kappa b^{\kappa-1}\,db
                      \right\rangle_{q(s)} .
$$
对 $p(x)=x^k$ 即用 $1-\kappa/(\kappa+k)=k/(\kappa+k)$。这只是一列条件均值的漂移，未构造以真实磁向量为状态的联合跳跃过程。
