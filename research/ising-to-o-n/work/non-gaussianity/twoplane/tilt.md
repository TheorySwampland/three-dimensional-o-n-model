# 同时容纳两外臂的单轴删圈

**有限图推导，待复核。** [筛选切口](cut.md#一段的精确余图实验)的两臂可以始终留在同一张带势的球面图上。只削弱第一臂，靠增加该臂所在实轴的负二次势，同时随机缩小半径。历史的随机余图核与终点、切口都无关。未加势的任意其它分量可以在耦合中逐点保留。

## 负二次势和两条路

给定 $N\ge2$ 和有限图，$J$ 为零对角对称铁磁耦合矩阵，边只计一次。半径平方表 $q>0$，自旋已含半径，记两正交实分量为 $X,Y$。在方向配分上附加权 $e^{-\sum_i v_i X_i^2}$，$v\ge0$，相应期望记为 $\langle\ \rangle_{q;v}$。置
$$
           B(q;v)=Z(q;v)\prod_i q_i^{N/2-1},
$$
其中方向参考测度归一为一。把 $B$ 零延拓至 $q$ 不全正之处。

用 $dR_{ij}(\gamma)$ 记从 $i$ 至 $j$ 的有限路径，每步乘 $J_{ab}/2$，每次停留配一个正 Lebesgue 时间，含最后一次。允许零步。$T_\gamma$ 为各点停留时间表，$vT_\gamma$ 为配对。取第一臂 $\alpha:w\to b$ 和第二臂 $\beta:w'\to b$，设
$$
 \begin{aligned}
 d\Gamma_b^{q;v}(\alpha,\beta)
    &= e^{-vT_\alpha}
          \frac{B(q-T_\alpha-T_\beta;v)}{B(q;v)}
                          \,dR_{wb}(\alpha)\,dR_{w'b}(\beta),\\
 \mu^{X,q;v}_{ij}(d\gamma)
    &= e^{-vT_\gamma}\frac{B(q-T_\gamma;v)}{B(q;v)}dR_{ij}(\gamma).
 \end{aligned}
$$
$\mu^{Y,q;v}$ 去掉显式的指数。总质量满足
$$
 \boxed{\quad
       \|\Gamma_b^{q;v}\|=4\langle X_w X_bY_bY_{w'}\rangle_{q;v},
       \qquad \|\mu^{X,q;v}_{ij}\|=2\langle X_i X_j\rangle_{q;v}.
       \quad}                                                       \tag{1}
$$
$Y$ 的单臂亦然。特别 $v=0$ 时 $\Gamma$ 是切口的联合测度，见[实际时间](../traceaxis/active.md#普通链的绝对时间)。$v>0$ 时分子分母的配分均要带势。

证明对 $q$ 作 Laplace 变换。参数表 $S$ 充分大，记 $A=\operatorname{diag}(S)-J/2$，$A_v=A+\operatorname{diag}(v)$。单臂裸测度推到 $T_\gamma$ 后乘 $e^{-vT_\gamma}$ 的变换就是 $(A_v^{-1})_{ij}$，按步数展开即可。对 $B$，实高斯积分给
$$
  \widehat B(S;v)=\Gamma(N/2)^{|V|}
                       (\det A_v)^{-1/2}(\det A)^{-(N-1)/2}.
$$
插入 $X_i X_j$ 给因子 $\tfrac12(A_v^{-1})_{ij}$，插入 $Y_i Y_j$ 给 $\tfrac12(A^{-1})_{ij}$，两轴独立。比较变换即得 (1)。同样适用于单轴 $N=1$ 的单臂。

上述变换唯一性先给出几乎处处的等式。以下也用到含任意有限个 $R$ 的级数。对 $q$ 限于紧长方体，固定路径表后各点时间积分在 $\sum t<q_i$ 的单纯形。若点 $i$ 有 $m_i$ 枚时间，积分 $(q_i-\sum t)^{N/2-1}$ 得
$$
           q_i^{N/2-1+m_i}\frac{\Gamma(N/2)}{\Gamma(N/2+m_i)} .
$$
其余方向配分及显式势在该区域一致有界。按总时间坐标数，路径、分段和根的选择至多指数增长，下节每枚势因子亦有界，以上分母的乘积给绝对一致收敛。各固定项作 $t\mapsto q_i t$ 缩放后连续，故在全部 $q>0$ 成立。这一理由包括 $N=1$。

## 历史的正核

加势 $u\ge0$。用 $R_{xx}(dL)$ 记根闭迹推到其时间表的测度。在非负正交象限以卷积定义
$$
 \begin{aligned}
    \mathcal L_{v;u}(dL)
       &=\frac12\sum_x u_x\int_0^1 e^{-(v+t u)L}\,dt\,R_{xx}(dL),\\
    \Phi_{v;u}&=\sum_{k\ge0}\frac{\mathcal L_{v;u}^{*k}}{k!}.
 \end{aligned}
$$
零次项是原点的单位质量。行列式的对数导数给
$$
      \widehat{\mathcal L}_{v;u}(S)
             =\tfrac12\log\frac{\det A_{v+u}}{\det A_v},
      \qquad B(\cdot;v)=\Phi_{v;u}* B(\cdot;v+u).
$$
所以
$$
         P^q_{v;u}(dL)=
                 \frac{\Phi_{v;u}(dL)B(q-L;v+u)}{B(q;v)}              \tag{2}
$$
是概率核。先加 $u$ 再加 $u'$ 并累积删量，等于一次加 $u+u'$，因为 $\Phi_{v;u}*\Phi_{v+u;u'}=\Phi_{v;u+u'}$。具体地，沿 $v+t u$ 在当前图以速率 $u_x\langle X_x^2\rangle$ 读根闭迹 $x\to x$，按当前 $\mu^X_{xx}$ 归一。无跳时势仍前进。这由 (2) 的一阶式得，有限时总速率不超过 $\sum u_x q_x$。

将概率核与两臂测度相乘，配分消去后有**逐路径恒等式**
$$
 \boxed{\quad
  P^q_{v;u}(dL)d\Gamma_b^{q-L;v+u}
      = e^{-uT_\alpha}\,d\Gamma_b^{q;v}
                       P^{q-T_\alpha-T_\beta}_{v;u}(dL).
       \quad}                                                       \tag{3}
$$
单臂时删去相应的路径项。若只读两条路径的某些前缀，先在 (3) 中保留余下两条后缀再积分。等价地，前缀自身使用配分比，路径停下时以扣除**已读时间**的表和原来两条未完臂重做 (3)。给定前缀及真实目标时还须乘未完臂的总质量。因此一个父胞的全部旧势 $v$ 可同时按 $P^q_{0;v}$ 抽取，再在同一物理余图上处理任意切口及新增势，
$$
     A_b^q(v+u,0)=
      \int P^q_{0;v}(dL)\int e^{-uT_\alpha}d\Gamma_b^{q-L;v}.
                                                                    \tag{4}
$$
这里 $A_b$ 沿用[切口定义](cut.md#一段的精确余图实验)，左边只有原图配分。以 $b$ 的质量再作条件化时，$L$ 的律还要按相应臂质量倾斜。

## 横向分量逐点不动

记 $\sigma_i^\perp$ 为除 $X$ 之外的全部自旋坐标，$a_i=q_i-|\sigma_i^\perp|^2$。给定横向坐标后 $X$ 只余 Ising 符号，半径平方为 $a_i$。在 (2) 的新图一侧附上新图的物理自旋律。其 $(L,\sigma^\perp)$ 联合分布等于先取旧图物理自旋，再给定 $\sigma^\perp$，按**一维**版本 $P^a_{v;u}$ 取 $L$。事实上横向坐标的非归一密度正比于
$$
        \exp\!\left(\sum_{i<j}J_{ij}\sigma_i^\perp\cdot\sigma_j^\perp\right)
                                  B_1(a;v)\prod_i d\sigma_i^\perp ,
$$
由球面投影或极坐标得到，比例常数与 $q,v$ 无关。$\Phi$ 也与分量数无关，故对 $B_1$ 使用 (2) 即证。因而新旧图可耦合为
$$
        (\sigma_i^\perp)'=\sigma_i^\perp,\qquad
                         (X_i')^2=X_i^2-L_i .                       \tag{5}
$$
两份 $X$ 的符号可按各自 Ising 条件律抽取。任意横向有界函数的物理期望因而沿加势为鞅。条件 Ising 的同轴偶单项式期望随各振幅递增，故这类 $X$ 单项式的物理期望为上鞅。后一比较也可由 (3) 的多路单色版本求和得到。

给定初始横向坐标，$F^a_{wb}=2\langle X_w X_b\rangle_{1,a}$，$F^{q-a}_{w'b}=2\langle Y_{w'}Y_b\rangle_{N-1,q-a}$。按 (5) 对剩余横向方向积分，(4) 在 $u=0$ 正好给
$$
        A_b^q(v,0)=
          \mathbb E\!\left[F^{a-L}_{wb}F^{q-a}_{w'b}\right].
$$
期望先取原始振幅分配，后按 $P^a_{0;v}$ 删圈。这也是[两块染色](../traceaxis/color.md#一份公共的底层测度)的单实轴情形。对比之下，(3) 同时保留了物理图上的两臂和每一段的完整时间。

## 同时给第一块加势

令 $1\le d<N$，把 $X$ 看作第一块内的一个分量，$Y$ 在另一块，把势改为 $-v_i\sum_{\alpha\le d}(s_i^\alpha)^2$，仍已含半径。此时 $\widehat B$ 的行列式指数改为 $-d/2,-(N-d)/2$，$\mathcal L$ 乘 $d$。于是 (1)–(4) 原样成立，显式路径势仍为 $-vT_\alpha$。给定另一块后，(5) 相应改为另一块不动、第一块的总平方振幅减 $L_i$，只需对 $B_d$ 作卷积。给定新图及第一块的振幅 $a'$ 后，该块的方向分布就是原零场 $O(d)$。两块维数均至多二时，给定新图的振幅密度仅在[原密度](../traceaxis/color.md#一份公共的底层测度)上乘 $e^{-v a'}$，故保持 FKG。沿势的跳率改为 $d u_i\langle X_i^2\rangle$。

## 无倾斜时的内区损失

由 (5) 及 (3) 的单臂版，
$$
        \mathbb E_{P^q_{v;u}}L_i
             =\tfrac12\int(1-e^{-uT})\,d\mu^{X,q;v}_{ii}.           \tag{6}
$$
特别在初始均匀周期图 $q=1,v=0$，若 $u$ 的支撑与 $i$ 相距至少 $d$，右边由六张镜面及[二阶球谐 (4)](../../continuity/real-wick.md#反射图和二阶球谐)界为 $C b_{\lfloor d/2\rfloor}$，在固定 $d$ 后取热力学极限。对每面取距离约 $d/2$ 的整点平面，配上其对面，必要时向外取整；反射像间距至少 $\lfloor d/2\rfloor$。对在内区的多个横向探针，原图的所有联合自旋矩在核下精确保留。

(6) 是未按两条外臂倾斜的估计。尚不能由此将 (4) 的归一化误差除以可能很小的 $A_b^q(v,0)$。所需的相对比较仍须保留另一臂或采用对该臂一致的估计。
