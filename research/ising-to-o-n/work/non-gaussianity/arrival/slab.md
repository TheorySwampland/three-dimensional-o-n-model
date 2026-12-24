# 零和磁窗的带内算子与盒缝外的一次转移

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定有限 $N\ge2$，取[偶周期磁化率端点](../../continuity/endpoint.md#定理)的平移不变极限态，先取热力学极限。采用[盒缝的记号](weight.md#结论) $A(P,Q),B,d\omega,L_h$。下面改进该页的加权版，使反射中出现的三枚同号普通腿都能用测试窗本身支配。需要把位于错误一侧的普通腿向内移，关键是每个带内质量为零的磁窗都有一致算子界。

## 零和磁窗的算子界

令 $R$ 充分大。沿任一坐标方向取由两张整面截出的带，厚度是 $R$ 的固定倍数，宽度方向无限。取实权 $u$，支于带内部直径至多 $C R$ 的区域，满足
$$
        \sum_i u_i=0,\qquad \|u\|_\infty\le C R^{-5/2}.
$$
用[整层 Markov 性](../../ising-ii/plane.md#整层-markov-性)，在同一整层的 $L^2$ 中记 $T_u$ 为通过一条带并在带内插入 $z_u$ 的条件传递。即对两端整层函数 $f,g$，矩阵元是相应的 $\langle\bar g z_u f\rangle$。有
$$
                       \boxed{\quad\|T_u\|\le C'.\quad}             \tag{1}
$$
$C'$ 只依赖几何常数和模型。带内插入 $\bar z_u$ 同理。

为证，先把这个权写成一个支持在带内边上的流的散度，流的二范数平方至多常数。取支撑外接格盒，横向可适当放大，三个边长均不超过 $C_1R$。逐坐标把权换成沿该坐标的平均。每次的差是沿线段取部分和所得边流的散度，该流每条边模至多 $C_2 R^{-3/2}$。最后的全盒平均为零，流的总能量有界。镜射、平移后结论相同。

对任意有界 $f$，$\langle f,(T_u^*T_u)^k f\rangle$ 是 $2k$ 条邻接带的插入，依次交替本来的窗和镜射共轭窗。两端 $f$ 取绝对值后至多 $\|f\|_\infty^2$。对每条带以 $X,Y$ 记头两个实分量，利用
$$
                  |z_u|\le
                  \sum_{\epsilon,\epsilon'=\pm1}
                        e^{\epsilon X_u+\epsilon' Y_u}.
$$
对各带独立选符号，总的向量场是各带之和。因为每个流的支撑都在所在带内部，总流能量至多 $Ck$。按[格点高斯支配 (2)](../../continuity/ergodic.md#一任何平移不变态的高斯支配)，每项期望至多 $e^{C'k}$。确实有限支撑散度与不变投影配对为零，且 $\langle u,L^{-1}u\rangle$ 由任一实现它的流的能量控制，只需对测试函数分部和 Cauchy。故
$$
        \langle f,(T_u^*T_u)^k f\rangle
                          \le \|f\|_\infty^2 C_3^{2k}.
$$
由谱定理先在各有界 $f$ 的谱测度上送 $k\to\infty$，再用稠密性得 (1)。固定 $R$ 时算子原本由插入的上确界给出有限范数。此证明不要求对单个**非零和**磁窗也有 (1)。

## 让三枚正腿共用一张窗

内盒与邻点支在 $|x|\le R/1000$，$P,Q$ 是盒内格点概率，$P$ 任意，$\|Q\|_\infty\le C R^{-3}$。令 $R$ 是充分大的二进半径。以六个带号坐标单位向量 $n$ 取两组小盒
$$
      C_{n,1}=\{|x-Rn|_\infty\le R/32\},\qquad
      C_{n,0}=\{|x-(R/4)n|_\infty\le R/32\}.
$$
置
$$
 \begin{aligned}
       v&=R^{-2}\sum_{n,i}\mathbf1_{C_{n,i}},\\
       J&=R^{-2}\mathbf1_{\{R/3\le |x|\le 3R\}},\\
       M&=B(v,v),\qquad K=R^{-1}B(v,v,v;J).
 \end{aligned}
$$
取 $D=v_s-v_r$ 为[单桥比较](../reconnect/prefix.md#结论)的两枚**径向**壳之差，$s\ge r=2^{10}R$ 二进。这里 $v$ 与 $v_s,v_r$ 的形状不同。则
$$
          \boxed{\quad
                \int A(P,Q)\,\frac{B(v,D)^2}{M+K}\,d\omega
                               \lesssim\mathcal E(r,s) .
                 \quad}                                             \tag{2}
$$
而且 $\int A(P,Q)(M+K)\,d\omega\lesssim1$。积分在[同一热力学极限](weight.md#测度及热力学极限)中理解。

对任一实有界筛选 $h$，置 $Y=L_h z_P z_Q$。考察每一带号方向 $n$，关于 $n\cdot x=R/2$ 的镜射加复共轭记作 $\Theta$。若 $w$ 是 $v$ 中的任一小盒窗，除了 $C_{n,1}$ 那一枚，则
$$
 \begin{aligned}
             R^2\|Y\|_\Theta^2
                         &\lesssim\int h^2 A(P,Q) M\,d\omega,\\
             R\|Y\bar z_w\|_\Theta^2
                         &\lesssim\int h^2 A(P,Q) K\,d\omega .
 \end{aligned}                                                       \tag{3}
$$
事实上采用[镜像的真点平滑](weight.md#镜像的真点可平滑)，把整个读数以高度 $O(R^{-3})$ 的概率独立平移，平移半径取 $R/1000$。由[平移引理](../plateau/spread.md#整体平移)可任意缩小平移半径的固定比例。将镜侧筛选丢掉后，镜侧的 $P$ 经平移平均、$Q$ 逐项都由 $Cv/R$ 支配，因为镜像窗的支撑全在 $C_{n,1}$ 内。第二式多出的镜侧 $w$ 由 $C J$ 支配。未反射的 $w$ 本身受 $v$ 支配。逐份盒缝用非负性得 (3)。

现在记 $w_1,w_0$ 为 $C_{n,1},C_{n,0}$ 的两枚小盒窗。二者总质量完全相同。关于距原点 $4R$ 的同向整面反射 $\Theta'$，按 (1) 得
$$
          \|Y\bar z_{w_1-w_0}\|_{\Theta'}
                \lesssim\sqrt R\,\|Y\|_{\Theta_{R/8}} .
$$
这里 $\Theta_{R/8}$ 是 $n\cdot x=R/8$ 的反射，把 $Y$ 先投影到这张整面，再通过含 $(w_1-w_0)/\sqrt R$ 的带。第一式 (3) 对 $\Theta_{R/8}$ 也成立，镜像 $P,Q$ 落在 $C_{n,0}$ 内。其余各窗的反射范数按正转移从 $\Theta$ 传到 $\Theta'$ 不增。于是
$$
               R\|Y\bar z_v\|_{\Theta'}^2
                         \lesssim\int h^2 A(P,Q)(M+K)\,d\omega .
$$
这对六个方向均成立。用[反射到球壳通量的比较 (6)](weight.md#读出盒缝的局部函数)，支撑半径和六张面距均可按固定比例放宽，再对 $h$ 取对偶即得 (2)。总质量界只需[逐对抽取](../reconnect/exchange.md#结论)及红外二点，因两种体积窗高度均为 $R^{-2}$，且 $V(P,v),V(P,J)\lesssim1$。

## 额外一对与根交错

写 $C(x,y,z)=R^{-1}B(x,y,z;J)$。任取非负窗 $W$，有
$$
        \boxed{\qquad
           B(W,W)\,K\le 3 M C(v,W,W).
                \qquad}                                             \tag{4}
$$
在有限图的每份固定净二荷记录上，在外侧额外引入反端源 $q$ 和正端源 $aJ$。按[逐缝的平面稳定性](../plateau/seamfield.md#每张缝的二荷锥)，写成 $-\mathrm i q,-\mathrm i a$ 的变量后配分有稳定逼近。关于 $a$ 在零点的常数项和一次项依荷平衡正比于 $B(q,q)$ 和 $-R C(q,q,q)/3$，两者共用同一个非零常数。代入 $q=W+t v$，则对 $\operatorname{Im}t>0$，
$$
        \operatorname{Im}\frac{C(W+t v,W+t v,W+t v)}
                                 {B(W+t v,W+t v)}\ge0 .
$$
确实零点处沿上半平面变量的对数导数虚部非正，可在逼近中先给 $v$ 加严格正背景，再取极限。分母是实根二次式，$M>0$。故三次式的三个实根与二次式的两个实根交错，允许共根。具体地，约去共根后比值的全部极点是一阶、留数非正，且无穷处斜率 $K/M>0$，在每个实区间严格递增。各根都非正，由原多项式系数非负。记根相反数分别为 $c_1\ge c_2\ge c_3\ge0$ 及 $b_1\ge b_2\ge0$，便有 $c_1\ge b_1\ge c_2\ge b_2\ge c_3$。于是
$$
        \frac{3 C(v,W,W)}K
           =\sum_{i<j} c_i c_j \ge b_1 b_2
           =\frac{B(W,W)}M .
$$
(4) 是无分母的不等式，直接取热力学极限。

在 (2) 的尺度取 $W=v_s$ 或 $W=v_r$，均有
$\int A(P,Q) C(v,W,W)\,d\omega\lesssim1$。确实粘回原图后，三枚正腿为 $P,Q,J/R$，反端的 $v,W,W$ 与任一正腿配对都至多常数。令 $\mathcal E=\mathcal E(r,s)$。由逐缝二荷锥，
$B(D,D)_+\le B(v,D)^2/M$。在 $K\le T M$ 上使用 (2)，余下部分则用
$B(D,D)_+\le B(v_s,v_s)+B(v_r,v_r)$ 及 (4)。对 $T\ge1$ 得到
$$
      \int A(P,Q) B(D,D)_+\,d\omega
                         \lesssim (1+T)\mathcal E+T^{-1}.
$$
取 $T=\max(1,\mathcal E^{-1/2})$ 给出 $O(\sqrt{\mathcal E})$。这里真正有用的是 (2)、(4) 中分母与插入共用同一窗。单靠最后的截断还未得到 $O(\mathcal E)$。
